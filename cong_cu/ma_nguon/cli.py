"""Kho luật: nạp, tìm, đọc, kiểm trích dẫn và rà soát văn bản mới."""

import argparse
import datetime as dt
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

from . import articles, check, effects, kiem, report, store, sua_doi, tim
from .congbao import Client, norm_number
from .kho import Kho, gazette_files, label_from_gazette, read_all
from .scan import scan

REPO = Path(__file__).resolve().parents[2]
KB = REPO / "kho_luat"
CACHE = REPO / ".cache"
REPORTS = REPO / "ket_qua" / "_luat_moi"
FIRST_WINDOW_DAYS = 90


def gazette_docs():
    return list(store.load(CACHE / "cong_bao" / "catalog.json", {}).get("docs", {}).values())


def assess_all(kho, docs):
    config = store.load(kho.nhan / "danh_muc.json", {})
    found = effects.load_effects(docs, CACHE / "cong_bao" / "trich-doan")
    kb = check.read_kb(kho.labels())
    return config, found, [check.assess(e, docs, found, kb, config["tu_khoa_moi"]) for e in config["van_ban"]]


def database(kho):
    return tim.connect(kho, CACHE / "chi_muc.sqlite")


def cmd_ra_soat(args, kho):
    folder = CACHE / "cong_bao"
    catalog = store.load(folder / "catalog.json", {})
    client, errors, unread = Client(delay=0.15), {}, {}
    if not args.khong_quet:
        print("Quét danh sách Công báo...")
        _, errors = scan(client, catalog)
        store.save(folder / "catalog.json", catalog)
        print("Đọc toàn văn văn bản mới để tìm câu sửa đổi/thay thế...")
        ordered = sorted(catalog["docs"].values(), key=lambda d: d["ban_hanh"], reverse=True)
        with ThreadPoolExecutor(8) as pool:
            unread = effects.download_excerpts(client, ordered, folder / "trich-doan", pool)
    docs = gazette_docs()
    if not docs:
        print("Chưa có danh mục. Chạy ra-soat không kèm --khong-quet trước.", file=sys.stderr)
        return 1
    config, found, results = assess_all(kho, docs)
    sua_doi.build(kho, docs, found, folder / "trich-doan")
    watched = {norm_number(e["so_hieu"]) for e in config["van_ban"]}
    now = dt.datetime.now(dt.timezone.utc)
    last = catalog.get("last_report")
    if args.tu:
        label, is_new = "ban hành từ " + args.tu, lambda d: d["ban_hanh"] >= args.tu
    elif last:
        label, is_new = "thấy lần đầu sau " + last[:10], lambda d: d["first_seen"] > last
    else:
        start = (now - dt.timedelta(days=FIRST_WINDOW_DAYS)).date().isoformat()
        label, is_new = "lần đầu chạy, ban hành từ " + start, lambda d: d["ban_hanh"] >= start
    new_docs = []
    for doc in sorted(filter(is_new, docs), key=lambda d: d["ban_hanh"], reverse=True):
        hits = sorted({(x["so_hieu"], x["kieu"]) for x in found.get(doc["id"], []) if x["so_hieu"] in watched
                       and (check.rank(doc["so_hieu"]) <= check.rank(x["so_hieu"]) or doc["so_hieu"].endswith("NQ-CP"))})
        if hits or check.topical(doc, config["tu_khoa_moi"]):
            new_docs.append((doc, hits))
    text = report.render(results, new_docs, label, dt.date.today().isoformat(), errors, list(unread.values()))
    path = REPORTS / (dt.datetime.now().strftime("%Y-%m-%d_%H%M%S") + ".md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    if not errors and not args.khong_quet:  # quét thiếu thì lần sau vẫn phải báo lại các văn bản này
        catalog["last_report"] = now.isoformat(timespec="seconds")
        store.save(folder / "catalog.json", catalog)
    print(" | ".join("%s: %d" % kv for kv in report.counts(results).items()))
    print("Văn bản mới liên quan (%s): %d" % (label, len(new_docs)))
    print("Báo cáo: %s" % path)
    return 3 if errors else 0


def cmd_tai(args, kho):
    docs = gazette_docs()
    config, _, results = assess_all(kho, docs)
    wanted = {norm_number(n) for n in args.so_hieu or []}
    unknown = wanted - {norm_number(e["so_hieu"]) for e in config["van_ban"]}
    if unknown:
        print("Không có trong 3_nhan/danh_muc.json: " + ", ".join(sorted(unknown)), file=sys.stderr)
        return 1
    jobs = {}
    for r in results:
        number = norm_number(r["entry"]["so_hieu"])
        if wanted and number not in wanted:
            continue
        for doc in r["todo"]:
            role = "hợp nhất" if doc is r["merged"] else "gốc" if doc is r["base"] else "sửa đổi"
            old = jobs.get(doc["id"])
            if old and role == "sửa đổi":
                old[2].append(number)
            elif old:  # văn bản vừa là một mục trong danh mục, vừa sửa văn bản khác: ưu tiên nhãn của chính nó
                jobs[doc["id"]] = (doc, r["entry"], old[2] + [number], role)
            else:
                jobs[doc["id"]] = (doc, r["entry"], [number], role)
    for doc, entry, _, role in jobs.values():
        print("%s [%s] %s (%s) %s" % ("TẢI" if args.ghi else "sẽ tải", role, doc["so_hieu"], doc["ban_hanh"], entry["ten"][:80]))
    if not args.ghi:
        print("%d văn bản. Đây là chạy thử; thêm --ghi để tải vào kho." % len(jobs))
        return 0
    client, failed, today = Client(delay=0.3), 0, dt.date.today().isoformat()
    with ThreadPoolExecutor(4) as net, ProcessPoolExecutor(4) as cpu:
        def prepare(doc):
            files = gazette_files(client, doc)
            return files, cpu.submit(read_all, files).result()

        waiting = [(job, net.submit(prepare, job[0])) for job in jobs.values()]
        for (doc, entry, bases, role), future in waiting:
            try:
                files, parsed = future.result()
                kho.add(files, label_from_gazette(doc, entry, bases, role, today), parsed)
            except Exception as exc:  # một văn bản hỏng không được chặn các văn bản còn lại
                failed += 1
                print("  LỖI %s: %s" % (doc["so_hieu"], exc), file=sys.stderr)
    print("đã nạp %d/%d văn bản" % (len(jobs) - failed, len(jobs)))
    _refresh(kho)
    return 1 if failed else 0


def _refresh(kho):
    docs = gazette_docs()
    if docs:
        sua_doi.build(kho, docs, effects.load_effects(docs, CACHE / "cong_bao" / "trich-doan"), CACHE / "cong_bao" / "trich-doan")
    database(kho).close()


def cmd_nap(args, kho):
    """Nạp tay văn bản không có trên Công báo (nghị quyết, QCVN, bảng giá đất tỉnh...)."""
    label = {"so_hieu": norm_number(args.so_hieu), "ten": args.ten, "loai": args.loai, "co_quan": args.co_quan,
             "ngay_ban_hanh": args.ngay, "hieu_luc_cong_bao": args.hieu_luc or "", "vai_tro": "gốc", "van_ban_goc": [],
             "nhom": args.nhom, "agent": args.agent, "nguon": args.nguon, "ngay_nap": dt.date.today().isoformat()}
    try:
        for value in filter(None, (args.ngay, args.hieu_luc)):
            dt.date.fromisoformat(value)
        ma = kho.add([(p.suffix.lower().lstrip("."), p.read_bytes()) for p in args.file], label)
    except (ValueError, OSError) as exc:
        print("LỖI:", exc, file=sys.stderr)
        return 1
    _refresh(kho)
    print("đã nạp", ma)
    return 0


def cmd_tim(args, kho):
    rows = tim.search(kho, database(kho), args.cau_hoi, args.so_luong, args.nhom, args.phu_luc)
    if not rows:
        print("KHÔNG TÌM THẤY. Thử từ khác; nếu vẫn không có thì trả lời là kho chưa đủ căn cứ.")
        return 1
    for r in rows:
        direct, _ = tim.warnings(kho, r["ma"], r["dieu"], args.ngay)
        mark = "  ⚠ đã bị tác động bởi " + ", ".join(dict.fromkeys(w.split(" bởi ")[1].split()[0] for w in direct)) if direct else ""
        print("%s | %s | %s. %s%s" % (r["so_hieu"], kho.labels()[r["ma"]]["ten"][:60],
                                      "Điều " + r["dieu"] if r["dieu"][0].isdigit() else r["dieu"], r["tieu_de"][:140], mark))
    print("\nĐọc nguyên văn: python cong_cu/kho.py doc <số hiệu> <Điều>")
    return 0


def cmd_doc(args, kho):
    found, db, shown = tim.resolve(kho, args.so_hieu), database(kho), 0
    if not found:
        print("Văn bản không có trong kho: " + args.so_hieu, file=sys.stderr)
        return 1
    for ma in found:
        label = kho.labels()[ma]
        print("# %s | %s | %s, ban hành %s\nNguồn: %s\nBản gốc: %s" % (
            label["so_hieu"], label["ten"], label["vai_tro"], label["ngay_ban_hanh"], label["nguon"],
            ", ".join("kho_luat/1_ban_goc/" + n for n in label["goc"])))
        if not args.dieu:
            for dieu, title in db.execute("select dieu, tieu_de from dieu where ma=? order by id", (ma,)):
                print("  %s. %s" % (dieu, title[:130]))
            shown += 1
            continue
        for dieu in args.dieu:
            row = tim.get(db, ma, dieu)
            if not row:
                print("\n!! Không có Điều %s" % dieu)
                continue
            shown += 1
            direct, general = tim.warnings(kho, ma, row[0], args.ngay)
            print("\n" + "\n".join(["⚠ " + (w if w.startswith("CẢ VĂN BẢN") else "ĐIỀU NÀY ĐÃ " + w) for w in direct] + ["ℹ " + w for w in general]))
            body = row[3]
            if args.loc:
                found_parts = articles.instructions(body, args.loc)
                body = "\n\n[...]\n\n".join(found_parts) if found_parts else "(không có mục nào nhắc tới %s; bỏ --loc để đọc cả Điều)" % args.loc
            print("\n----- nguyên văn%s -----\n%s" % (", chỉ các mục nhắc tới " + args.loc if args.loc else "", body))
            if row[4]:
                print("\n----- chú thích của bản hợp nhất -----\n%s" % row[4])
    return 0 if shown else 1


def _read_project_file(name, page):
    path = (REPO / name).resolve()
    if not path.is_file() or (REPO / "ho_so_du_an").resolve() not in path.parents:
        return None
    run = subprocess.run([sys.executable, str(REPO / "cong_cu" / "doc_ho_so.py"), str(path), "--max-chars", "5000000"],
                         capture_output=True)
    if run.returncode:
        return None
    text = run.stdout.decode("utf-8", "replace")
    if not page:
        return text
    parts = text.split("--- trang %s ---" % page)
    return parts[1].split("--- trang ")[0] if len(parts) > 1 else None


def cmd_kiem(args, kho):
    text = sys.stdin.read() if str(args.file) == "-" else args.file.read_text(encoding="utf-8")
    errors, notes, good = kiem.check(kho, database(kho), text, args.ngay, _read_project_file)
    for e in errors:
        print("LỖI  " + e)
    for n in notes:
        print("CHÚ Ý " + n)
    print("Trích dẫn đạt: %d | lỗi: %d | chú ý: %d" % (good, len(errors), len(notes)))
    if not good and not errors:
        print("CHÚ Ý câu trả lời không có trích dẫn nào theo mẫu.")
    return 1 if errors else 0


def cmd_sinh_lai(args, kho):
    with ProcessPoolExecutor(4) as pool:
        problems = kho.rebuild(pool)
    for p in problems:
        print("LỖI  " + p)
    _refresh(kho)
    print("đã sinh lại bản đọc, %d vấn đề" % len(problems))
    return 1 if problems else 0


def cmd_ds(args, kho):
    changes, group = store.load(kho.nhan / "sua_doi.json", {}), None
    for ma, v in sorted(kho.labels().items(), key=lambda kv: (kv[1]["nhom"], kv[1]["ten"], kv[1]["ngay_ban_hanh"])):
        if v["nhom"] != group:
            group = v["nhom"]
            print("\n## " + group)
        later = {c["boi"] for b in ([v["so_hieu"]] if v["vai_tro"] != "hợp nhất" else v["van_ban_goc"]) for c in changes.get(b, [])
                 if c["ngay"] > v["ngay_ban_hanh"] and c["kieu"] != sua_doi.RELATED}
        print("- %s | %s | %s %s%s%s" % (v["so_hieu"], v["ten"][:110], v["vai_tro"], v["ngay_ban_hanh"],
              " | gốc: " + ", ".join(v["van_ban_goc"]) if v["van_ban_goc"] else "", " | bị sửa sau đó bởi: " + ", ".join(sorted(later)) if later else ""))
    return 0


def cmd_toan_ven(args, kho):
    problems = kho.problems()
    for p in problems:
        print("LỖI  " + p)
    print("%d văn bản, %d vấn đề" % (len(kho.labels()), len(problems)))
    return 1 if problems else 0


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")  # Windows console
    today = dt.date.today().isoformat()
    parser = argparse.ArgumentParser(prog="kho.py", description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    def command(name, run, text):
        item = sub.add_parser(name, help=text)
        item.set_defaults(run=run)
        return item

    p = command("tim", cmd_tim, "tìm Điều liên quan tới câu hỏi")
    p.add_argument("cau_hoi", nargs="+", help="đặt trong ngoặc kép; nhiều câu = nhiều cách diễn đạt của cùng câu hỏi")
    p.add_argument("--so-luong", type=int, default=10)
    p.add_argument("--nhom", help="chỉ tìm trong một nhóm, vd 'Đất đai'")
    p.add_argument("--phu-luc", action="store_true", help="tìm cả phụ lục, mẫu biểu, chú thích")
    p.add_argument("--ngay", default=today, help="xét hiệu lực tại ngày YYYY-MM-DD")
    p = command("doc", cmd_doc, "đọc nguyên văn Điều, kèm cảnh báo sửa đổi")
    p.add_argument("so_hieu")
    p.add_argument("dieu", nargs="*", help="bỏ trống để xem mục lục")
    p.add_argument("--loc", help="với Điều sửa đổi rất dài: chỉ hiện mục có câu lệnh nhắc tới, vd --loc 'Điều 50'")
    p.add_argument("--ngay", default=today)
    p = command("kiem", cmd_kiem, "kiểm trích dẫn trong câu trả lời (file .md, hoặc - để đọc stdin)")
    p.add_argument("file", type=Path)
    p.add_argument("--ngay", default=today)
    command("ds", cmd_ds, "liệt kê văn bản trong kho theo nhóm")
    command("toan-ven", cmd_toan_ven, "kiểm bản gốc và bản đọc không bị thay đổi")
    command("sinh-lai", cmd_sinh_lai, "sinh lại bản đọc từ bản gốc (sau khi sửa bộ đọc)")
    p = command("ra-soat", cmd_ra_soat, "quét Công báo, đối chiếu kho, ghi báo cáo")
    p.add_argument("--khong-quet", action="store_true", help="đối chiếu lại từ dữ liệu đã quét")
    p.add_argument("--tu", help="liệt kê văn bản ban hành từ ngày YYYY-MM-DD")
    p = command("tai", cmd_tai, "tải văn bản THIẾU/CŨ từ Công báo (mặc định chạy thử)")
    p.add_argument("--so-hieu", nargs="*")
    p.add_argument("--ghi", action="store_true", help="thật sự tải và nạp vào kho")
    p = command("nap", cmd_nap, "nạp tay một văn bản (.docx/.doc/.pdf có chữ)")
    p.add_argument("file", nargs="+", type=Path)
    for name in ("--so-hieu", "--ten", "--loai", "--co-quan", "--ngay", "--nhom", "--nguon"):
        p.add_argument(name, required=True)
    p.add_argument("--hieu-luc")
    p.add_argument("--agent", nargs="+", default=["legal-advisor"])
    args = parser.parse_args(argv)
    return args.run(args, Kho(KB))

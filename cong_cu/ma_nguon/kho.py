"""Ba lớp của kho: 1_ban_goc/ (bất biến), 2_ban_doc/ (sinh từ 1_ban_goc/), 3_nhan/ (nhãn, tách khỏi văn bản)."""

import hashlib
import re

from . import articles, store
from .congbao import download, norm_number
from .readers import articles_in, pdf_lines, reading_copy, unconfirmed
from .text import slug

PART_MARK = re.compile(r"^\((?:Xem tiếp|Tiếp theo) Công báo số[^)]*\)$", re.I)


def sha(blob):
    return hashlib.sha256(blob).hexdigest()


class Kho:
    def __init__(self, root):
        self.root = root
        self.goc, self.ban_doc, self.nhan = root / "1_ban_goc", root / "2_ban_doc", root / "3_nhan"

    def labels(self):
        return store.load(self.nhan / "van_ban.json", {})

    def text(self, ma):
        return (self.ban_doc / (ma + ".md")).read_text(encoding="utf-8")

    def add(self, files, label, parsed=None):
        """Nạp một văn bản mới: files = [(đuôi, bytes)]. Không bao giờ ghi đè bản gốc đã có."""
        ma = "%s_%s" % (slug(label["so_hieu"]), label["ngay_ban_hanh"])
        labels = self.labels()
        if ma in labels:
            raise ValueError("kho đã có " + ma)
        text, matched = parsed or read_all(files)
        problem = incomplete(text, matched)
        if problem:
            raise ValueError(problem)
        names, many = [], len([e for e, _ in files if e == files[0][0]]) > 1
        for ext, _ in files:
            part = 1 + sum(n.endswith("." + ext) for n in names)
            names.append(ma + (".phan%d" % part if many else "") + "." + ext)
        self.goc.mkdir(parents=True, exist_ok=True)
        for name, (_, blob) in zip(names, files):
            path = self.goc / name
            if path.exists() and sha(path.read_bytes()) != sha(blob):
                raise ValueError("đã có bản gốc khác nội dung: %s" % path)
        for name, (_, blob) in zip(names, files):
            path = self.goc / name
            if not path.exists():
                path.write_bytes(blob)
                path.chmod(0o444)
        labels[ma] = dict(label, goc={n: sha(b) for n, (_, b) in zip(names, files)})
        self._write_copy(labels, ma, text, matched)
        store.save(self.nhan / "van_ban.json", labels)
        return ma

    def _write_copy(self, labels, ma, text, matched):
        self.ban_doc.mkdir(parents=True, exist_ok=True)
        data = text.encode("utf-8")
        (self.ban_doc / (ma + ".md")).write_bytes(data)
        labels[ma].update(ban_doc_sha256=sha(data), doi_chieu_pdf=matched)

    def rebuild(self, pool):
        """Sinh lại toàn bộ bản đọc từ bản gốc (sau khi sửa bộ đọc). Trả về các vấn đề."""
        labels, problems, jobs = self.labels(), [], {}
        for ma, label in labels.items():
            files = [(n.rsplit(".", 1)[1], (self.goc / n).read_bytes()) for n in label["goc"]]
            if any(sha(b) != d for (_, b), d in zip(files, label["goc"].values())):
                problems.append("BẢN GỐC BỊ THAY ĐỔI, không sinh lại: " + ma)
                continue
            jobs[ma] = pool.submit(read_all, files)
        for ma, job in jobs.items():
            text, matched = job.result()
            problem = incomplete(text, matched)
            if problem:
                problems.append("%s: %s" % (ma, problem))
            else:
                self._write_copy(labels, ma, text, matched)
        store.save(self.nhan / "van_ban.json", labels)
        return problems

    def problems(self):
        """Kiểm toàn vẹn: bản gốc và bản đọc phải đúng mã băm đã ghi, không có file lạ."""
        out, known = [], set()
        for ma, label in self.labels().items():
            for name, digest in label["goc"].items():
                known.add(name)
                path = self.goc / name
                if not path.exists():
                    out.append("mất bản gốc " + name)
                elif sha(path.read_bytes()) != digest:
                    out.append("BẢN GỐC BỊ THAY ĐỔI " + name)
            path = self.ban_doc / (ma + ".md")
            if not path.exists() or sha(path.read_bytes()) != label["ban_doc_sha256"]:
                out.append("bản đọc thiếu hoặc bị sửa: %s.md" % ma)
        if self.goc.exists():
            out += ["file chưa có nhãn trong 1_ban_goc/: " + p.name for p in sorted(self.goc.iterdir())
                    if p.name not in known and not p.name.startswith(".")]
        return out


def read_all(files):
    """[(đuôi, bytes)] -> (bản đọc, đối chiếu PDF). Có Word thì đọc Word và dùng PDF để đối chiếu; nếu không thì đọc PDF."""
    words = [b for e, b in files if e != "pdf"]
    pdfs = [b for e, b in files if e == "pdf"]
    if not words:
        return join_parts([reading_copy(b)[0] for b in pdfs]), {}
    lines = [pdf_lines(b) for b in pdfs] if len(pdfs) == len(words) else [None] * len(words)
    parts = [reading_copy(w, l) for w, l in zip(words, lines)]
    text, checks = join_parts([t for t, _ in parts]), [c for _, c in parts]
    if not all(checks):
        return text, {}
    lines = [line for part in lines for line in part]
    main = [(a["dieu"], a["tieu_de"]) for a in articles.split(text) if a["dieu"][0].isdigit()]
    return text, {"so_khoi_phuc": sum(c["so_khoi_phuc"] for c in checks), "khop": min(c["khop"] for c in checks),
                  "dieu_chi_co_o_pdf": sorted(set(articles_in(lines)) - {n for n, _ in main}),
                  "dieu_chua_xac_nhan": unconfirmed(main, lines)}


def join_parts(parts):
    """Ghép các phần Công báo cắt ra. Phần sau bỏ trang bìa; chú thích cuối mỗi phần dồn về cuối văn bản."""
    body, notes = [], []
    for i, part in enumerate(parts):
        chunk = part.strip().split("\n\n")
        marks = [j for j, p in enumerate(chunk) if PART_MARK.match(p.strip())]
        begin = next((j + 1 for j in marks if j < 40 and "tiếp theo" in chunk[j].lower()), 0) if i else 0
        end = next((j for j in marks if j >= begin and "xem tiếp" in chunk[j].lower()), len(chunk))
        body += chunk[begin:end]
        notes += chunk[end + 1:]
    return "\n\n".join(body + notes) + "\n"


def incomplete(text, matched):
    """Lý do văn bản có vẻ chưa đủ hoặc đọc sai, hoặc ''."""
    if re.search(r"^\(Xem tiếp Công báo", text, re.M | re.I):
        return "còn phần đăng ở số Công báo khác"
    names = [a["dieu"] for a in articles.split(text) if a["dieu"][0].isdigit()]
    if len(text) < 1500 or not names:
        return "quá ngắn hoặc không tách được Điều nào"
    numbers = {int(re.match(r"\d+", n).group()) for n in names}
    missing = sorted(set(range(1, max(numbers) + 1)) - numbers)
    if missing:
        return "thiếu Điều %s" % ", ".join(map(str, missing))
    first = re.search(r"^Điều 1(?:\[\^\d+\])?\s*[.:]", text, re.M)
    sign = re.search(r"^(?:Nơi nhận|TM\. CHÍNH PHỦ)", text, re.M)
    if first and sign and sign.start() < first.start():
        return "Điều 1 chỉ thấy sau phần ký, có thể là mẫu trong phụ lục"
    if matched:
        if matched["dieu_chi_co_o_pdf"]:
            return "PDF có Điều mà bản đọc thiếu: " + ", ".join(matched["dieu_chi_co_o_pdf"])
        if len(matched["dieu_chua_xac_nhan"]) > 0.05 * len(names):
            return "không tìm thấy trong PDF đúng số và tên của Điều " + ", ".join(matched["dieu_chua_xac_nhan"])
        if matched["khop"] < 0.8:
            return "chỉ %.0f%% số đoạn khớp với PDF" % (100 * matched["khop"])
    return ""


def label_from_gazette(doc, entry, bases, role, today):
    title = entry["ten"] if role != "sửa đổi" else doc["trich_yeu"][:1].upper() + doc["trich_yeu"][1:]
    return {"so_hieu": doc["so_hieu"], "ten": title, "loai": doc["loai"], "co_quan": doc["co_quan"],
            "ngay_ban_hanh": doc["ban_hanh"], "hieu_luc_cong_bao": doc["hieu_luc"], "vai_tro": role,
            "van_ban_goc": [norm_number(b) for b in bases], "nhom": entry["nhom"], "agent": entry["agent"],
            "nguon": doc["url"], "ngay_nap": today}


def gazette_files(client, doc):
    ext, blobs, _ = download(client, doc, lambda blob: None)
    files = [(ext, b) for b in blobs]
    if ext != "pdf":
        files += [("pdf", client.get(url)) for url in doc["files"].get("pdf", [])]
    return files

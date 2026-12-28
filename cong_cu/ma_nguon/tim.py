"""Chỉ mục và tìm kiếm theo Điều (SQLite FTS5). File chỉ mục tạo lại được bất cứ lúc nào."""

import math
import re
import sqlite3

from . import articles, store
from .congbao import norm_number
from .effects import NUMBER, REPLACED
from .sua_doi import RELATED
from .text import fold

STOP = set("là và của có các được cho với trong về theo khi thì này đó một những như thế nào gì không ai bao nhiêu phải cần tôi "
           "chúng ta mình bên hay hoặc tại từ đến ra vào nếu mà để bị do".split())


def build(kho, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    if tmp.exists():
        tmp.unlink()
    db = sqlite3.connect(str(tmp))
    db.execute("create table dieu(id integer primary key, ma, so_hieu, dieu, tieu_de, chuong, noi_dung, chu_thich)")
    db.execute("create virtual table fts using fts5(tieu_de, noi_dung, ten, khong_dau, tokenize=\"unicode61 remove_diacritics 0\")")
    db.execute("create table meta(khoa primary key, gia_tri)")
    count = 0
    for ma, label in kho.labels().items():
        for item in articles.split(kho.text(ma)):
            count += 1
            db.execute("insert into dieu values(?,?,?,?,?,?,?,?)", (count, ma, label["so_hieu"], item["dieu"], item["tieu_de"],
                                                                     item["chuong"], item["noi_dung"], item["chu_thich"]))
            db.execute("insert into fts(rowid, tieu_de, noi_dung, ten, khong_dau) values(?,?,?,?,?)",
                       (count, item["tieu_de"], item["noi_dung"], label["ten"], fold(item["noi_dung"])))
    db.execute("insert into meta values('dau_van', ?)", (fingerprint(kho),))
    db.commit()
    db.close()
    tmp.replace(path)
    return count


def fingerprint(kho):
    return "|".join("%s:%s" % (ma, v["ban_doc_sha256"][:12]) for ma, v in sorted(kho.labels().items()))


def connect(kho, path):
    """Mở chỉ mục, tự tạo lại nếu kho đã đổi."""
    if path.exists():
        db = sqlite3.connect(str(path))
        try:
            row = db.execute("select gia_tri from meta where khoa='dau_van'").fetchone()
        except sqlite3.DatabaseError:
            row = None
        if row and row[0] == fingerprint(kho):
            return db
        db.close()
    build(kho, path)
    return sqlite3.connect(str(path))


def resolve(kho, number):
    """Số hiệu -> các mã văn bản: khớp trực tiếp, hoặc bản hợp nhất của số hiệu gốc đó."""
    number, labels = norm_number(number), kho.labels()
    direct = [m for m, v in labels.items() if v["so_hieu"] == number]
    return direct or [m for m, v in labels.items() if v["vai_tro"] == "hợp nhất" and number in v["van_ban_goc"]]


def warnings(kho, ma, dieu, day):
    """Cảnh báo cho một Điều: (chắc chắn liên quan, ở mức cả văn bản)."""
    label = kho.labels()[ma]
    changes = store.load(kho.nhan / "sua_doi.json", {})
    bases = label["van_ban_goc"] if label["vai_tro"] == "hợp nhất" else [label["so_hieu"]]
    direct, general = [], []
    if label["hieu_luc_cong_bao"] and label["hieu_luc_cong_bao"] > day:
        general.append("CHƯA CÓ HIỆU LỰC tại %s (Công báo ghi hiệu lực từ %s)" % (day, label["hieu_luc_cong_bao"]))
    if label["vai_tro"] == "hợp nhất":
        general.append("Đây là bản hợp nhất, có thể gộp cả điều khoản chưa tới ngày hiệu lực: đọc chú thích.")
    if label["vai_tro"] == "hợp nhất" and any(a["dieu"] == "chú thích" for a in articles.split(kho.text(ma))):
        general.append("Chú thích sửa đổi nằm dồn ở mục 'chú thích' cuối văn bản, không gắn được vào từng Điều.")
    for base in bases:
        for c in changes.get(base, []):
            if c["ngay"] <= label["ngay_ban_hanh"]:
                continue
            line = "%s bởi %s ngày %s%s: %s" % (c["kieu"].upper() if c["kieu"] != RELATED else c["kieu"], c["boi"], c["ngay"],
                                                " (hiệu lực %s)" % c["hieu_luc"] if c["hieu_luc"] else "", c["cau"][:300])
            if dieu in c["dieu"] and c["kieu"] == RELATED:
                general.append("Điều này " + line[0].lower() + line[1:])
            elif dieu in c["dieu"] or c["kieu"] == REPLACED:
                direct.append(("CẢ VĂN BẢN " if c["kieu"] == REPLACED else "") + line)
            elif not c["dieu"]:
                general.append("Chưa rõ Điều nào: " + line)
    return direct, general


def _concepts(kho, query):
    """[(trọng số, [các cách nói])]. Cụm 2-3 âm tiết đứng liền nhau mang nghĩa hơn từng âm tiết rời."""
    text, out = " ".join(re.findall(r"\w+", query.lower())), []
    for key, values in store.load(kho.nhan / "tu_dong_nghia.json", {}).items():
        if re.search(r"\b%s\b" % re.escape(fold(key)), fold(text)):  # thay hẳn cách nói thường bằng thuật ngữ luật
            out.append((1.5, [v.lower() for v in values]))
            text = re.sub(re.escape(key), "|", text)
    words = text.replace("|", " | ").split()
    keep = [w not in STOP and w != "|" for w in words]
    for i in range(len(words)):
        for n, weight in ((2, 1.0), (3, 0.6)):
            if i + n <= len(words) and all(keep[i:i + n]):
                out.append((weight, [" ".join(words[i:i + n])]))
    if not out:
        out = [(1.0, [w]) for w, k in zip(words, keep) if k]
    return out


def _search_one(kho, db, query, limit, nhom, annex):
    numbers = {m for n in NUMBER.findall(query) for m in resolve(kho, n)}
    concepts = _concepts(kho, NUMBER.sub(" ", query))
    accented = fold(query) != query.lower()
    clean = (lambda s: s.lower()) if accented else fold
    column, hits, scored = "{tieu_de noi_dung ten}" if accented else "khong_dau", set(), []
    total, mean = db.execute("select count(*), avg(length(noi_dung)) from dieu").fetchone()
    titles = [clean(r[0]) for r in db.execute("select tieu_de from dieu where dieu glob '[0-9]*'")]
    for weight, ways in concepts:
        ways, ids = [clean(w) for w in ways], set()
        for way in ways:
            ids |= {r[0] for r in db.execute("select rowid from fts where fts match ?", ('%s : "%s"' % (column, way),))}
        if ids:
            hits |= ids
            in_titles = sum(any(w in t for w in ways) for t in titles)
            scored.append((weight * math.log(1 + total / len(ids)), weight * math.log(1 + len(titles) / (1 + in_titles)), ways))
    full = sum(w for w, _, _ in scored)
    labels, out, ids = kho.labels(), [], sorted(hits)
    for start in range(0, len(ids), 500):
        part = ids[start:start + 500]
        for ma, so, dieu, title, body in db.execute(
                "select ma, so_hieu, dieu, tieu_de, noi_dung from dieu where id in (%s)" % ",".join("?" * len(part)), part):
            if numbers and ma not in numbers or nhom and labels[ma]["nhom"] != nhom or not annex and not dieu[0].isdigit():
                continue
            head, text, name = clean(title), clean(body), clean(labels[ma]["ten"])
            length, score, covered = 0.4 + 0.6 * len(text) / mean, 0, 0
            for weight, title_weight, ways in scored:
                n = max(text.count(w) for w in ways)
                score += title_weight * any(w in head for w in ways) + weight * 2.0 * n / (n + length)
                covered += weight * (n > 0 or any(w in name for w in ways))
            out.append({"ma": ma, "so_hieu": so, "dieu": dieu, "tieu_de": title, "noi_dung": body, "diem": score * (0.3 + covered / full)})
    out.sort(key=lambda r: (-r["diem"], r["ma"], r["dieu"]))
    return out[:limit]


def search(kho, db, queries, limit=10, nhom=None, annex=False):
    """Điều phù hợp nhất cho một câu hỏi, hoặc cho nhiều cách diễn đạt cùng câu hỏi (gộp theo thứ hạng).

    Số hiệu có trong câu hỏi thì chỉ tìm trong văn bản đó.
    """
    queries = [queries] if isinstance(queries, str) else queries
    fused = {}
    for query in queries:
        for rank, row in enumerate(_search_one(kho, db, query, 40, nhom, annex)):
            item = fused.setdefault((row["ma"], row["dieu"]), dict(row, diem=0))
            item["diem"] += 1 / (5 + rank)
    return sorted(fused.values(), key=lambda r: -r["diem"])[:limit]


def get(db, ma, dieu):
    return db.execute("select dieu, tieu_de, chuong, noi_dung, chu_thich from dieu where ma=? and lower(dieu)=lower(?)",
                      (ma, dieu)).fetchone()

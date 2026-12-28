"""Bản đồ sửa đổi theo từng Điều: 3_nhan/sua_doi.json."""

import re

from . import store
from .check import rank
from .congbao import norm_number
from .effects import ACTION, AMENDED, ENDS, NUMBER, PARTIAL, PARTLY, QUOTED, REPLACED, HISTORY, amended_articles

RELATED = "được nhắc tới"


def _kind(sentence, articles):
    core = HISTORY.sub(" ", QUOTED.sub(" ", sentence))
    if articles and not ACTION.search(core):
        return RELATED  # vd 151/2025 chuyển thẩm quyền nêu tại Điều đó cho cấp khác, không sửa câu chữ
    if not ENDS.search(core):
        return AMENDED
    return PARTLY if articles or PARTIAL.search(core) else REPLACED


def replaces_whole(sentence, target):
    """Chính văn bản target hết hiệu lực/bị thay thế, không phải một Điều, phụ lục hay cụm từ của nó."""
    core = re.sub(r"^(?:\d+\.|[a-zđ]{1,2}\)|-|Điều \d+\.)\s*", "", HISTORY.sub(" ", QUOTED.sub(" ", sentence)))
    first = NUMBER.search(sentence)
    for m in NUMBER.finditer(sentence):
        if norm_number(m.group(0)) == target:
            if re.search(r"được (?:sửa đổi|bổ sung)", sentence[first.end():m.start()] if m.start() > first.start() else ""):
                return False  # "Nghị định A đã được sửa đổi theo B hết hiệu lực": A hết, B thì không
            break
    start = 0
    for m in NUMBER.finditer(core):
        part = core[start:m.start()]
        if re.search(r"\b(?:điều|khoản|điểm|mẫu|phụ lục|danh mục|cụm từ|theo|tại)\b", re.sub(r"một số điều", "", part), re.I):
            return False
        if norm_number(m.group(0)) == target:
            return bool(re.search(r"hết hiệu lực", core[m.end():], re.I) or re.search(r"(?:thay thế|bãi bỏ)", core[:m.start()], re.I)
                        or re.search(r"^(?:Bộ luật|Luật|Nghị định|Nghị quyết|Thông tư|Pháp lệnh|Quyết định)\b.*[;.]$", core)
                        and not re.search(r"\b(?:điều|khoản|điểm)\b", re.sub(r"một số điều", "", core[m.end():]), re.I))
        start = m.end()
    return False


def build(kho, docs, effects_by_id, excerpt_dir):
    """Đọc bản đọc trong kho nếu có, nếu không thì đọc trích đoạn đã lưu từ Công báo."""
    labels = kho.labels()
    targets = {v["so_hieu"] for v in labels.values() if v["vai_tro"] != "hợp nhất"}
    targets |= {g for v in labels.values() for g in v["van_ban_goc"]}
    held = {(v["so_hieu"], v["ngay_ban_hanh"]): ma for ma, v in labels.items()}
    ignored = store.load(kho.nhan / "bo_qua.json", {})
    out = {}
    for doc in sorted(docs, key=lambda d: (d["ban_hanh"], d["id"])):
        hits = {}
        for e in effects_by_id.get(doc["id"], []):
            old = hits.get(e["so_hieu"])
            if not old or e["kieu"] == REPLACED and not (old["kieu"] == REPLACED and replaces_whole(old["cau"], e["so_hieu"])):
                hits[e["so_hieu"]] = e
        for number in targets & set(hits):
            if rank(doc["so_hieu"]) > rank(number) and not doc["so_hieu"].endswith("NQ-CP"):
                continue
            if "%s<-%s" % (number, doc["so_hieu"]) in ignored:
                continue
            ma = held.get((doc["so_hieu"], doc["ban_hanh"]))
            path = excerpt_dir / (doc["id"] + ".txt")
            texts = kho.text(ma).split("\n\n") if ma else path.read_text(encoding="utf-8").splitlines()
            base = {"boi": doc["so_hieu"], "ngay": doc["ban_hanh"], "hieu_luc": doc["hieu_luc"], "nguon": doc["url"]}
            titled = {norm_number(m.group(0)) for m in NUMBER.finditer(HISTORY.sub(" ", doc["trich_yeu"]))}
            sole = titled == {number} and doc["trich_yeu"].lower().startswith("sửa đổi")
            mapped = [(sorted(set(a)), c) for a, c in amended_articles(texts, number, sole)]
            rows = [dict(base, dieu=a, cau=c[:600], kieu=_kind(c, a)) for a, c in mapped if a]
            hit = hits[number]
            whole = hit["kieu"] == REPLACED and replaces_whole(hit["cau"], number)
            if whole or not rows:  # không rõ Điều thì vẫn cảnh báo ở mức văn bản
                kind = hit["kieu"] if whole or hit["kieu"] != REPLACED else PARTLY
                rows.append(dict(base, dieu=[], cau=hit["cau"], kieu=kind))
            out.setdefault(number, []).extend(rows)
    store.save(kho.nhan / "sua_doi.json", out)
    return out

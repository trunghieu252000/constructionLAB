"""Đối chiếu danh mục theo dõi với Công báo và với kho tri thức."""

import re

from .congbao import norm_number
from .effects import REPLACED

MISSING, STALE, OK, UNKNOWN = "THIẾU", "CŨ", "ĐỦ", "KHÔNG THẤY TRÊN CÔNG BÁO"


def read_kb(labels):
    """Văn bản đã có trong kho, từ 3_nhan/van_ban.json."""
    return [{"so_hieu": v["so_hieu"], "ngay": v["ngay_ban_hanh"], "goc": v["van_ban_goc"] if v["vai_tro"] == "hợp nhất" else []}
            for v in labels.values()]


def _title(text):
    text = re.sub(r"^h[ợơ]p nhất\s+", "", text.strip().rstrip("."), flags=re.I)
    return re.sub(r"[\s,]+", " ", text).lower()


def assess(entry, docs, effects_by_id, kb, keywords=()):
    """Tình trạng một văn bản trong danh mục."""
    number = norm_number(entry["so_hieu"])
    want_law = entry["ten"].startswith(("Luật", "Bộ luật"))
    # Công báo có dòng gắn sai (31/2024/QH15 bị ghi là một nghị quyết), nên phải khớp cả loại văn bản.
    base = next((d for d in docs if d["so_hieu"] == number and (d["loai"] in ("Luật", "Bộ luật")) == want_law), None)
    base_date = base["ban_hanh"] if base else ""
    changes = []
    for doc in docs:
        for effect in effects_by_id.get(doc["id"], []):
            # Văn bản cấp dưới không sửa được cấp trên; các cặp đó chỉ là câu dẫn chiếu.
            # Ngoại lệ có thật (NQ-CP theo cơ chế 206/2025/QH15 tạm điều chỉnh luật) vẫn được giữ lại.
            allowed = rank(doc["so_hieu"]) <= rank(number) or doc["so_hieu"].endswith("NQ-CP")
            if effect["so_hieu"] == number and doc["ban_hanh"] > base_date and allowed:
                changes.append({"doc": doc, "kieu": effect["kieu"], "cau": effect["cau"]})
    changes.sort(key=lambda c: (c["doc"]["ban_hanh"], c["doc"]["id"]))
    merged = [d for d in docs if entry.get("hop_nhat") and d["loai"] == "Văn bản hợp nhất"
              and _title(d["trich_yeu"]) == _title(entry["hop_nhat"]) and d["ban_hanh"] >= base_date]
    merged = max(merged, key=lambda d: d["ban_hanh"]) if merged else None
    have = [k for k in kb if k["so_hieu"] == number or number in k["goc"]]
    have_date = max((k["ngay"] for k in have), default="")
    best = merged or base
    later = [c for c in changes if best and c["doc"]["ban_hanh"] > best["ban_hanh"]]
    held = {(k["so_hieu"], k["ngay"]) for k in kb}
    # Văn bản khác chủ đề nhưng có một điều khoản sửa lẻ: chỉ nêu câu trích trong báo cáo, không nạp cả văn bản.
    for c in changes:
        c["sua_le"] = number not in norm_number(c["doc"]["trich_yeu"]) and not topical(c["doc"], keywords)
    main = {c["doc"]["id"]: c["doc"] for c in later if not c["sua_le"]}
    needed = ([best] if best else []) + list(main.values())
    todo = [d for d in needed if (d["so_hieu"], d["ban_hanh"]) not in held]
    if not have:
        status = MISSING if best else UNKNOWN
    else:
        status = STALE if todo else OK
    return {"entry": entry, "status": status, "base": base, "merged": merged, "changes": changes, "later": later,
            "todo": todo, "have": have, "have_date": have_date,
            "replaced": [c for c in changes if c["kieu"] == REPLACED]}


def rank(number):
    """Cấp hiệu lực theo số hiệu; số nhỏ là cấp cao hơn."""
    if re.search(r"/QH\d+$", number):
        return 1
    if "UBTVQH" in number:
        return 2
    if number.endswith(("NĐ-CP", "NQ-CP")):
        return 3
    return 4 if number.endswith("QĐ-TTG") else 5


def topical(doc, keywords):
    text = doc["trich_yeu"].lower()
    return doc["loai"] in ("Luật", "Nghị định", "Nghị quyết", "Thông tư", "Văn bản hợp nhất") and any(
        k.lower() in text for k in keywords)

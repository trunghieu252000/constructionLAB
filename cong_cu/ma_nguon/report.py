"""Báo cáo Markdown: tình trạng kho và văn bản mới."""

from .check import MISSING, OK, STALE, UNKNOWN

ORDER = {STALE: 0, MISSING: 1, UNKNOWN: 2, OK: 3}


def _doc(doc):
    return "[%s](%s) (%s)" % (doc["so_hieu"], doc["url"], doc["ban_hanh"])


def _short(text, limit=220):
    text = text.replace("|", "/").replace("\n", " ")
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + "…"


def counts(results):
    return {s: sum(r["status"] == s for r in results) for s in (OK, STALE, MISSING, UNKNOWN)}


def render(results, new_docs, new_label, today, errors, unread):
    out = ["# Rà soát văn bản pháp luật " + today, ""]
    out.append(" · ".join("**%s**: %d" % kv for kv in counts(results).items()))
    out += ["", "> Nguồn: Công báo điện tử. Phần \"sửa đổi / thay thế\" do máy dò câu chữ, là ứng viên cần người đọc lại, "
            "không phải kết luận pháp lý. Ngày hiệu lực là ngày Công báo ghi, có thể sai hoặc đã bị luật sau đổi.", ""]
    if errors:
        out += ["## ⚠️ Lần quét này KHÔNG đầy đủ", ""] + ["- %s: %s" % kv for kv in errors.items()] + [""]
    if unread:
        out += ["## ⚠️ Không đọc được toàn văn (%d)" % len(unread), ""] + ["- " + u for u in sorted(unread)[:30]] + [""]
    out += ["## Văn bản mới liên quan (%s): %d" % (new_label, len(new_docs)), ""]
    for doc, hits in new_docs:
        mark = " → tác động tới " + ", ".join("%s (%s)" % h for h in hits) if hits else ""
        effect = ", hiệu lực " + doc["hieu_luc"] if doc["hieu_luc"] else ""
        out.append("- %s%s: %s%s" % (_doc(doc), effect, _short(doc["trich_yeu"]), mark))
    out += ["", "## Tình trạng từng văn bản trong danh mục", "",
            "| Tình trạng | Nhóm | Văn bản | Cần tải / nên dùng | Trong kho |", "|---|---|---|---|---|"]
    for r in sorted(results, key=lambda r: (ORDER[r["status"]], r["entry"]["nhom"])):
        e = r["entry"]
        need = "<br>".join(_doc(d) for d in r["todo"]) or ("tra tay tại vanban.chinhphu.vn" if r["status"] == UNKNOWN else "—")
        have = "<br>".join("%s (%s)" % (k["so_hieu"], k["ngay"]) for k in r["have"]) or "—"
        out.append("| %s | %s | %s %s | %s | %s |" % (r["status"], e["nhom"], e["so_hieu"], e["ten"], need, have))
    detail = [r for r in results if r["later"] or (r["changes"] and not r["base"])]
    if detail:
        out += ["", "## Câu trích cần đọc lại", ""]
        for r in detail:
            out += ["### %s %s" % (r["entry"]["so_hieu"], r["entry"]["ten"]), ""]
            for c in (r["later"] or r["changes"]):
                out.append("- **%s%s** bởi %s: “%s”" % (c["kieu"], " (sửa lẻ, không nạp vào kho)" if c["sua_le"] else "", _doc(c["doc"]), _short(c["cau"], 350)))
            out.append("")
    return "\n".join(out).rstrip() + "\n"

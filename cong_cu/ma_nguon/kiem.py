"""Kiểm trích dẫn trong câu trả lời: Điều có tồn tại không, câu trích có đúng nguyên văn không."""

import re

from . import tim
from .effects import _NUM
from .text import squash

SO = r"(?:%s|\d+(?:/\d{4})?/VBHN-[A-ZĐ-]+)" % _NUM
# Dạng bắt buộc: “câu trích” (103/2024/NĐ-CP, Điều 5 khoản 2)
CITE = re.compile(r"\((%s),\s*(?:(?:điểm \w+ )?(?:khoản (\d+[a-zđ]?) )?Điều (\d+[a-zđ]?)(?:,? (?:điểm \w+ )?khoản (\d+[a-zđ]?))?|(PL\d+|chú thích|mở đầu))[^)]*\)" % SO, re.I)
ANY_CITE = re.compile(r"\([^()]*?%s[^()]*\)" % SO, re.I)
LOOSE = re.compile(r"Điều \d+[a-zđ]?[^.;\n()]{0,60}(?:Luật|Nghị định|Nghị quyết|Thông tư)", re.I)
FILE_CITE = re.compile(r"\((ho_so_du_an/[^,)]+)(?:,\s*tr\.\s*(\d+))?[^)]*\)")


def quote_before(text):
    """Câu trích đứng ngay trước chỗ dẫn nguồn, kể cả khi bên trong có ngoặc kép lồng nhau; không có thì ''."""
    text = text.rstrip()
    if text.endswith("”"):
        depth = 0
        for i in range(len(text) - 1, -1, -1):
            depth += (text[i] == "”") - (text[i] == "“")
            if not depth:
                return text[i + 1:-1]
        return text[-300:]  # ngoặc không cân: vẫn đem so để báo lỗi, không cho qua
    if text.endswith('"') and text.count('"') > 1:
        return text[text.rindex('"', 0, -1) + 1:-1]
    return ""


def _pieces(quote):
    return [p for p in (squash(p).strip() for p in re.split(r"\[?(?:…|\.\.\.)\]?", quote)) if p]


def _in_clause(body, clause, pieces):
    """Câu trích có nằm trong đúng khoản không. Không tách được khoản thì coi như không kiểm được (True)."""
    parts, current = {}, None
    for para in body.split("\n\n"):
        m = re.match(r"^“?(\d+[a-zđ]?)\.", para)
        current = m.group(1) if m else current
        if current:
            parts.setdefault(current, []).append(para)
    if clause not in parts:
        return not parts
    text = squash("\n".join(parts[clause]))
    return all(p in text for p in pieces)


def check(kho, db, text, day, read_file=None):
    """(lỗi, cảnh báo, số trích dẫn đạt)."""
    errors, notes, good, spans = [], [], 0, []
    for m in CITE.finditer(text):
        spans.append(m.span())
        number, dieu, clause = m.group(1).upper(), m.group(3) or m.group(5), m.group(2) or m.group(4)
        where = "%s Điều %s" % (number, dieu)
        found = tim.resolve(kho, number)
        if not found:
            errors.append("%s: văn bản không có trong kho" % where)
            continue
        rows = [(ma, tim.get(db, ma, dieu)) for ma in found]
        rows = [(ma, r) for ma, r in rows if r]
        if not rows:
            errors.append("%s: không có Điều này" % where)
            continue
        quote = quote_before(text[:m.start()])
        if quote:
            pieces = _pieces(quote)
            holding = [r for _, r in rows if all(p in squash(r[3] + "\n" + r[4]) for p in pieces)]
            if not pieces or not holding:
                errors.append("%s: câu trích KHÔNG khớp nguyên văn: “%s”" % (where, quote[:120]))
                continue
            if clause and not any(_in_clause(r[3], clause, pieces) for r in holding):
                errors.append("%s: câu trích có trong Điều này nhưng KHÔNG nằm ở khoản %s" % (where, clause))
                continue
        else:
            notes.append("%s: dẫn nguồn nhưng không kèm câu trích nguyên văn" % where)
        good += 1
        for ma, _ in rows:
            direct, _general = tim.warnings(kho, ma, dieu, day)
            for line in direct:
                changer = re.search(r"bởi (\S+)", line).group(1)
                if changer not in text:
                    errors.append("%s đã bị tác động bởi %s nhưng câu trả lời không nhắc tới" % (where, changer))
    for m in FILE_CITE.finditer(text):
        quote = quote_before(text[:m.start()])
        body = read_file(m.group(1), m.group(2)) if read_file else None
        if body is None:
            errors.append("%s: không mở được hồ sơ hoặc trang này" % m.group(1))
        elif quote and not all(p in squash(body) for p in _pieces(quote)):
            errors.append("%s: câu trích KHÔNG khớp hồ sơ: “%s”" % (m.group(1), quote[:120]))
        else:
            good += 1
    projects = sorted({m.group(1).split("/")[1] for m in FILE_CITE.finditer(text)})
    if len(projects) > 1:
        notes.append("dùng hồ sơ của nhiều dự án (%s): chỉ đúng nếu đang so sánh" % ", ".join(projects))
    for m in ANY_CITE.finditer(text):
        if not any(a < m.end() and m.start() < b for a, b in spans):
            notes.append("không kiểm được vì sai mẫu trích dẫn: %s" % m.group(0)[:100])
    for m in LOOSE.finditer(text):
        if not any(a <= m.start() < b for a, b in spans) and "CẦN XÁC MINH" not in text[m.start():m.start() + 200]:
            if not any(0 <= a - m.end() < 200 for a, _ in spans) :
                notes.append("nhắc điều luật chưa kèm nguồn theo mẫu: “%s…”" % m.group(0))
    return list(dict.fromkeys(errors)), list(dict.fromkeys(notes)), good

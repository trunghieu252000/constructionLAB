"""Tìm trong toàn văn DOCX những câu sửa đổi / thay thế / bãi bỏ văn bản khác.

Kết quả là ỨNG VIÊN kèm câu trích, không phải kết luận pháp lý.
"""

import re

from .congbao import download, norm_number
from .readers import paragraphs

_NUM = r"\d{1,4}(?:/\d{4})?/(?:QH\d{1,2}|NĐ-CP|TT-[A-ZĐ]{2,8}|TTLT-[A-ZĐ-]+|QĐ-TTg|NQ-CP|UBTVQH\d{1,2})\b"
NUMBER = re.compile(r"(?<![\d/….])" + _NUM, re.I)
ENDS = re.compile(r"hết hiệu lực|thay thế|bãi bỏ", re.I)
AMENDS = re.compile(r"sửa đổi|bổ sung|thay (?:cụm )?từ|bỏ (?:cụm )?từ", re.I)
# "(được) sửa đổi, bổ sung bởi/theo Luật số ..." chỉ mô tả lịch sử, không phải hành vi sửa đổi mới.
# Chỉ xoá tới số hiệu cuối của cụm lịch sử, để "... được sửa đổi bởi Nghị định số X hết hiệu lực" vẫn còn "hết hiệu lực".
HISTORY = re.compile(
    r"(?:(?:đã )?được (?:sửa đổi|bổ sung)|(?:sửa đổi,? )?(?:sửa đổi|bổ sung)(?: một số điều)? (?:bởi|theo|tại)\b)"
    r"(?:(?!hết hiệu lực|thay thế|bãi bỏ)[^;:.)])*?" + _NUM +
    r"(?:(?:\s*,|\s+và)(?:(?!hết hiệu lực|thay thế|bãi bỏ)[^;:.)])*?" + _NUM + r")*", re.I
)
PREAMBLE = re.compile(r"^(?:căn cứ|theo đề nghị|xét đề nghị)\b", re.I)
PARTIAL = re.compile(
    r"(?:thay thế|bãi bỏ|thay)\s+(?:(?:một số|các|bằng|toàn bộ)\s+)*"
    r"(?:cụm từ|từ|phụ lục|mẫu|biểu|bảng|điều|khoản|điểm|mục|chương|quy định|nội dung)", re.I
)
REPLACED, PARTLY, AMENDED = "thay thế/bãi bỏ", "bãi bỏ một phần", "sửa đổi"


def find_effects(paragraphs, own_number=""):
    """[{so_hieu, kieu: REPLACED | PARTLY | AMENDED, cau}] - mỗi số hiệu giữ một câu cho mỗi kiểu."""
    found, ending_list = {}, False
    for text in paragraphs:
        if PREAMBLE.match(text):
            continue
        core = HISTORY.sub(" ", text)
        # "Các văn bản sau đây hết hiệu lực:" -> các dòng a), b), c)... ngay sau thuộc danh sách đó.
        if ending_list and not re.match(r"^(?:[a-zđ]{1,2}\)|-|\d+\.\d+)", text):
            ending_list = False
        ends = ending_list or bool(ENDS.search(core))
        if ends:
            kind = PARTLY if PARTIAL.search(core) else REPLACED
        else:
            kind = AMENDED if AMENDS.search(core) else None
        if ENDS.search(core) and text.endswith(":"):
            ending_list = True
        if not kind:
            continue
        for match in NUMBER.finditer(core):
            number = norm_number(match.group(0))
            if number != own_number:
                found.setdefault((number, kind), text[:600])
    return [{"so_hieu": n, "kieu": k, "cau": c} for (n, k), c in sorted(found.items())]


ARTICLE = r"(?:Điều|điều) (\d+[a-zđ]?)\b(?!\s*(?:tháng|năm))"
QUOTED = re.compile(r"“[^”]*(?:”|$)")
ACTION = re.compile(r"sửa đổi|bổ sung|bãi bỏ|thay thế|thay cụm|bỏ cụm|hết hiệu lực", re.I)


def _articles(fragment):
    """Số Điều được nhắc, gồm cả dạng 'các Điều 16, 17 và 24'."""
    found = []
    for m in re.finditer(r"(?:Điều|điều) (\d+[a-zđ]?(?:(?:, | và |; )\d+[a-zđ]?(?![\d/]))*)", fragment):
        found += re.findall(r"\d+[a-zđ]?", m.group(1))
    return found


def amended_articles(texts, target, sole=False):
    """[(các Điều của target bị tác động, câu gốc)]. Danh sách Điều rỗng nghĩa là chưa xác định được Điều nào.

    sole: tên văn bản cho biết nó chỉ sửa target, nên lệnh sửa không nêu số hiệu cũng là sửa target.
    """
    default = target if sole else ""
    out, context, level, quoting = [], default, 0, False  # level: cấp của câu mở ngữ cảnh (0 = Điều, 1 = "1.", 2 = "a)")
    for text in texts:
        opened, closed = text.count("“"), text.count("”")
        inside, quoting = quoting, (quoting or opened > closed) and not closed > opened
        if inside or text.startswith("“") or PREAMBLE.match(text):
            continue  # nội dung mới được chèn vào, không phải lệnh sửa
        core = HISTORY.sub(" ", QUOTED.sub(" ", text))
        numbers = [(m.start(), norm_number(m.group(0))) for m in NUMBER.finditer(core)]
        heading = re.match(r"^Điều \d+[a-zđ]?\.", core)
        here = 0 if heading else 1 if re.match(r"^\d+[a-zđ]?\.\s", text) else 2 if re.match(r"^[a-zđ]{1,2}\)\s", text) else 3
        if here < 3 and here <= level:  # sang mục ngang cấp: ngữ cảnh của mục trước hết tác dụng
            context, level = default, 0
        body = core[heading.end():] if heading else core
        shift = len(core) - len(body)
        if any(n == target for _, n in numbers):
            start = 0
            for pos, number in numbers:
                if number == target:
                    hit = _articles(body[max(0, start - shift):max(0, pos - shift)])
                    if ACTION.search(core) or hit:
                        out.append((hit, text))
                start = pos
            if ACTION.search(core) and here < 3:
                context, level = target, here
        elif numbers:
            if ACTION.search(core) and here < 3:
                context, level = numbers[0][1], here
        elif context == target and here < 3 and ACTION.search(core[:200]) and not OTHER_LAW.search(core):
            head = re.split(r"như sau|bằng ", body)[0]
            hit = _articles(re.sub(r"vào (?:trước|sau) .*", "", head)) or _articles(head)
            if hit:
                out.append((hit, text))
    return out


# "Điều 60 Luật Nhà ở năm 2023": nêu tên văn bản khác mà không có số hiệu
OTHER_LAW = re.compile(r"(?:Điều|điều) \d+[a-zđ]?,? (?:của )?(?:Bộ luật|Luật|Nghị định|Nghị quyết|Thông tư|Pháp lệnh)(?! này)")
DEEP_TYPES = {"Luật", "Nghị định", "Nghị quyết", "Thông tư"}


def needs_deep_scan(doc):
    """Văn bản có thể làm thay đổi văn bản khác. Nghị quyết nhân sự/điều hành (không có năm trong số) bị bỏ."""
    if doc["loai"] == "Nghị quyết" and not re.search(r"/\d{4}/(QH\d+|NQ-CP)$", doc["so_hieu"]):
        return False
    if doc["loai"] == "Thông tư" and doc["ban_hanh"] < "2025-07-01":
        return False
    return doc["loai"] in DEEP_TYPES and bool(doc["files"])


def relevant(paragraphs):
    """Các đoạn cần cho find_effects; lưu lại để chỉnh quy tắc mà không phải tải lại văn bản."""
    return [t[:1500] for t in paragraphs if not PREAMBLE.match(t) and (NUMBER.search(t) or ENDS.search(t))]


def download_excerpts(client, docs, cache_dir, pool, log=print):
    """Tải toàn văn các văn bản chưa có trích đoạn trong cache_dir. Trả về {id: lỗi}; lỗi sẽ được thử lại lần sau."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    todo = [d for d in docs if needs_deep_scan(d) and not (cache_dir / (d["id"] + ".txt")).exists()]

    def work(doc):
        try:
            _, _, parts = download(client, doc, paragraphs)
            text = "\n".join(t for part in parts for t in relevant(part))
            tmp = cache_dir / (doc["id"] + ".tmp")
            tmp.write_text(text, encoding="utf-8")
            tmp.replace(cache_dir / (doc["id"] + ".txt"))
            return doc["id"], None
        except Exception as exc:  # một file hỏng không được làm hỏng cả lượt quét
            return doc["id"], "%s (%s): %s" % (doc["so_hieu"], doc["url"], exc)

    errors = {}
    for done, (doc_id, error) in enumerate(pool.map(work, todo), 1):
        if error:
            errors[doc_id] = error
        if done % 200 == 0:
            log("  đã đọc toàn văn %d/%d" % (done, len(todo)))
    return errors


def load_effects(docs, cache_dir):
    """{id văn bản: [tác động]} tính từ trích đoạn đã lưu."""
    out = {}
    for doc in docs:
        path = cache_dir / (doc["id"] + ".txt")
        if path.exists():
            out[doc["id"]] = find_effects(path.read_text(encoding="utf-8").splitlines(), doc["so_hieu"])
    return out

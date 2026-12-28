"""Tách bản đọc thành từng Điều."""

import re

HEAD = re.compile(r"^(?:Điều|ĐIỀU) (\d+)([a-zđ]?)\s*(?:\[\^e?\d+\])*\s*[.:]\s*(.*)", re.S)
CHAPTER = re.compile(r"^(?:Chương|CHƯƠNG|Phần|PHẦN|Mục|MỤC)\s+(?:[IVXLC]+|\d+|thứ \w+)\b")
ANNEX = re.compile(r"^(?:Phụ lục|PHỤ LỤC|Mẫu số|MẪU SỐ|Mẫu [IVX\d])\b(?!.*(?:này|kèm theo Nghị định này)\s*[;.]$)")
NOTE = re.compile(r"^\[\^(e?\d+)\]: (.*)", re.S)
# Chú thích trong file .doc cũ nằm cuối văn bản và mất số tham chiếu.
LOOSE_NOTE = re.compile(r"^(?:\d+ )?(?:Điều|Khoản|Điểm|Đoạn|Cụm từ|Mục|Chương|Tên|Từ|Nội dung) [^.“\"]{0,80}?(?:này |“[^”]*” )?(?:đã )?được (?:sửa đổi|bổ sung|bãi bỏ|thay thế|thay)")
SIGN = r"Nơi nhận|XÁC THỰC VĂN BẢN HỢP NHẤT|TM\. CHÍNH PHỦ|KT\. |CHỦ TỊCH QUỐC HỘI|CHỦ NHIỆM"
END = re.compile(r"^(?:%s)|^\|.*(?:%s)" % (SIGN, SIGN), re.S)
MAX_ANNEX = 6000


def split(text):
    """[{dieu, tieu_de, chuong, noi_dung}] theo thứ tự văn bản. dieu = '5', '5a', 'mở đầu', 'PL1', 'chú thích'.

    Chỉ nhận "Điều n" nối đúng dãy số của văn bản chính. Điều trong hợp đồng mẫu ở phụ lục đánh số lại từ 1
    nên không bị lẫn với Điều cùng số của văn bản chính.
    """
    notes, body = {}, []
    for para in text.split("\n\n"):
        m = NOTE.match(para)
        if m:
            notes[m.group(1)] = m.group(2)
        elif para.strip():
            body.append(para.strip())
    out = [{"dieu": "mở đầu", "tieu_de": "", "chuong": "", "dong": []}]
    last, chapter, annex, ended, tail = 0, "", 0, False, 0
    seen = set()
    for para in body:
        m = HEAD.match(para)
        number = int(m.group(1)) if m else 0
        name = m.group(1) + m.group(2) if m else ""
        follows = m and not annex and name not in seen and (last < number <= last + 2 or (number == last and m.group(2)))
        if follows and not (ended and number > last + 1):
            last = number
            seen.add(name)
            out.append({"dieu": name, "tieu_de": m.group(3).split("\n")[0][:300], "chuong": chapter, "dong": [para]})
            continue
        if last and len(para) < 3000 and END.match(para):
            ended = True
        tail += len(para) if ended else 0
        if ended and LOOSE_NOTE.match(para) and out[-1]["dieu"] != "chú thích" and not notes:
            out.append({"dieu": "chú thích", "tieu_de": "Chú thích của bản hợp nhất", "chuong": "", "dong": []})
        elif last and ANNEX.match(para) and (ended or annex) and len(para) < 300:
            annex += 1
            out.append({"dieu": "PL%d" % annex, "tieu_de": para[:300], "chuong": "", "dong": []})
        elif ended and not annex and tail > 2500 and out[-1]["dieu"] != "chú thích":  # phụ lục không có tiêu đề nhận ra được
            annex += 1
            out.append({"dieu": "PL%d" % annex, "tieu_de": para[:300], "chuong": "", "dong": []})
        elif annex and sum(map(len, out[-1]["dong"])) + len(para) > MAX_ANNEX and out[-1]["dong"]:
            annex += 1
            out.append({"dieu": "PL%d" % annex, "tieu_de": out[-1]["tieu_de"], "chuong": "", "dong": []})
        elif CHAPTER.match(para) and not annex and len(para) < 300:
            chapter = para
        out[-1]["dong"].append(para)
    for item in out:
        content = "\n\n".join(item.pop("dong"))
        used = [n for n in dict.fromkeys(re.findall(r"\[\^(e?\d+)\]", content)) if n in notes]
        item["noi_dung"] = content
        item["chu_thich"] = "\n".join("[^%s]: %s" % (n, notes[n]) for n in used)
    return [i for i in out if i["noi_dung"]]


def instructions(body, needle):
    """Trong một Điều sửa đổi rất dài, chỉ lấy các mục (1., 2., ...) mà câu lệnh có nhắc tới needle, vd 'Điều 50'."""
    blocks, quoting = [[]], False
    for para in body.split("\n\n"):
        if not quoting and re.match(r"^\d+[a-zđ]?\.\s", para):
            blocks.append([])
        blocks[-1].append(para)
        opened, closed = para.count("“"), para.count("”")
        quoting = opened > closed or (quoting and closed <= opened)
    pattern = re.compile(re.escape(needle) + r"(?![\da-zđ])")
    return ["\n\n".join(b) for b in blocks[1:] if pattern.search(b[0])]

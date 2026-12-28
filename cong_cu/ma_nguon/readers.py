"""Bản gốc -> bản đọc. Chỉ trích chữ, không thêm bớt nội dung, không ghi nhãn."""

import bisect
import io
import re
import shutil
import subprocess
import tempfile
import unicodedata
import zipfile
from pathlib import Path
from xml.etree import ElementTree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
SOFFICE = ("soffice", "libreoffice", r"C:\Program Files\LibreOffice\program\soffice.exe")


def _docx_parts(blob):
    with zipfile.ZipFile(io.BytesIO(blob)) as archive:
        # DOCX trên Công báo ghi đường dẫn kiểu Windows: "word\document.xml".
        parts = {n.replace("\\", "/").lower(): archive.read(n) for n in archive.namelist()
                 if n.lower().endswith(("document.xml", "footnotes.xml", "endnotes.xml"))}
    if "word/document.xml" not in parts:
        raise ValueError("DOCX không có word/document.xml")
    return parts


def _tidy(text):
    return re.sub(r"[ \t\u00a0]+", " ", unicodedata.normalize("NFC", text)).strip()


def _text(node):
    out = []
    for item in node.iter():
        if item.tag == W + "t":
            out.append(item.text or "")
        elif item.tag in (W + "tab", W + "br"):
            out.append(" ")
        elif item.tag in (W + "footnoteReference", W + "endnoteReference"):
            out.append("[^%s%s]" % ("e" if "endnote" in item.tag else "", item.get(W + "id")))
    return _tidy("".join(out))


def _body(element):
    for child in element:
        if child.tag == W + "p":
            yield _text(child)
        elif child.tag == W + "tbl":
            rows = [[" / ".join(filter(None, (_text(p) for p in cell.iter(W + "p")))).replace("|", "\\|")
                     for cell in row.findall(W + "tc")] for row in child.findall(W + "tr")]
            width = max((len(r) for r in rows), default=0)
            if width:
                lines = ["| " + " | ".join(r + [""] * (width - len(r))) + " |" for r in rows]
                yield "\n".join([lines[0], "|" + "---|" * width] + lines[1:])
        elif child.tag in (W + "sdt", W + "sdtContent"):
            for text in _body(child):
                yield text


def _docx(blob):
    parts = _docx_parts(blob)
    out = list(_body(ElementTree.fromstring(parts["word/document.xml"]).find(W + "body")))
    for name, mark in (("footnote", ""), ("endnote", "e")):
        if "word/%ss.xml" % name in parts:
            for note in ElementTree.fromstring(parts["word/%ss.xml" % name]).iter(W + name):
                text = " ".join(filter(None, (_text(p) for p in note.iter(W + "p"))))
                if text and not note.get(W + "type"):
                    out.append("[^%s%s]: %s" % (mark, note.get(W + "id"), text))
    return [t for t in out if t]


def _doc(blob):
    """DOC đời cũ: textutil (macOS) hoặc LibreOffice (Windows/Linux)."""
    office = next((p for p in map(shutil.which, SOFFICE) if p), None)
    with tempfile.TemporaryDirectory() as folder:
        source = Path(folder) / "a.doc"
        source.write_bytes(blob)
        if shutil.which("textutil"):
            command = ["textutil", "-convert", "txt", "-encoding", "UTF-8", "-output", str(source.with_suffix(".txt")), str(source)]
        elif office:
            command = [office, "--headless", "--convert-to", "txt:Text (encoded):UTF8", "--outdir", folder, str(source)]
        else:
            raise ValueError("file .doc đời cũ cần textutil (macOS) hoặc LibreOffice")
        run = subprocess.run(command, capture_output=True, timeout=120)
        target = source.with_suffix(".txt")
        if run.returncode or not target.exists():
            raise ValueError("không chuyển được file .doc")
        raw = target.read_text(encoding="utf-8-sig", errors="replace")
    raw = re.sub(r'HYPERLINK "[^"]*"(?: *\\[a-z](?: "[^"]*")?)* ?', "", raw)  # mã trường của Word, không phải nội dung
    lines = (_tidy(re.sub(r"[\x00-\x08\x0e-\x1f\ufffc]", " ", line)) for line in re.split(r"[\n\r\x0b\x0c\u2028]", raw))
    return [t for t in lines if t and not re.search(r"^(?:PAGE \d+ ?)?(?:CÔNG BÁO/Số .*)?(?:PAGE \d+)?$", t)]


def pdf_lines(blob):
    """Các dòng chữ của PDF, đã bỏ đầu trang Công báo và số trang."""
    from pypdf import PdfReader

    out = []
    for page in PdfReader(io.BytesIO(blob)).pages:
        for line in (page.extract_text() or "").splitlines():
            line = _tidy(line)
            if line and not re.match(r"^(?:\d+ )?CÔNG BÁO ?/ ?Số .*$|^\d{1,3}$", line):
                out.append(line)
    return out


def _pdf(blob):
    lines = pdf_lines(blob)
    if sum(map(len, lines)) < 1500:
        raise ValueError("PDF không có lớp chữ (bản scan), cần OCR")
    # Dòng PDF ngắt theo khổ giấy: chỉ mở đoạn mới ở đầu Điều/khoản/điểm/chương hoặc sau dấu kết câu.
    out = []
    for line in lines:
        if out and not LABEL_START.match(line) and not re.search(r"[.:;”|]$", out[-1]) and not line.isupper():
            out[-1] += " " + line
        else:
            out.append(line)
    return out


LABEL_START = re.compile(r"^(?:“?(?:Điều|ĐIỀU) \d+[a-zđ]?\s?[.:]|(?:Chương|CHƯƠNG) [IVXLC]+\b|(?:Mục|MỤC) \d+\b|“?\d+(?:\.\d+)*\.|“?[a-zđ]\d?\)|Phụ lục|PHỤ LỤC|- )")
_LABEL = re.compile(r"(?:“?(?:Điều|ĐIỀU)\d+[a-zđ]?\.|(?:Chương|CHƯƠNG)[IVXLC]+|(?:Mục|MỤC)\d+\.?|\d+(?:\.\d+)*\.|[a-zđ]\))$")


def _squeeze(text):
    text = re.sub(r"\[\^e?\d+\]", "", text).replace("–", "-").replace("—", "-")
    return re.sub(r"\s+", "", text)


def _label_before(flat, at, starts):
    label = _LABEL.search(flat[max(0, at - 16):at])
    return label if label and at - len(label.group(0)) in starts else None


def _anchors(keys, flat, starts):
    """Vị trí từng đoạn trong PDF, giữ đúng thứ tự: neo vào đoạn chỉ xuất hiện một lần, rồi điền các đoạn lặp vào giữa."""
    unique = []
    for i, key in enumerate(keys):
        at = flat.find(key) if len(key) >= 12 else -1
        if at >= 0 and flat.find(key, at + 1) < 0:
            unique.append((i, at))
    ends, links = [], []  # dãy tăng dài nhất: chú thích bị PDF đặt ở chân trang sẽ tự rơi ra ngoài
    for n, (_, at) in enumerate(unique):
        k = bisect.bisect_left([unique[e][1] for e in ends], at) if not ends or at <= unique[ends[-1]][1] else len(ends)
        links.append(ends[k - 1] if k else None)
        ends[k:k + 1] = [n]
    placed, n = {}, ends[-1] if ends else None
    while n is not None:
        placed[unique[n][0]] = unique[n][1]
        n = links[n]
    limits, following = [0] * len(keys), len(flat)
    for i in range(len(keys) - 1, -1, -1):
        limits[i] = following
        following = placed.get(i, following)
    cursor = 0
    for i, key in enumerate(keys):
        if i not in placed and len(key) >= 6:
            at = first = flat.find(key, cursor, limits[i])
            while at >= 0 and not _label_before(flat, at, starts):  # trùng cụm từ: ưu tiên chỗ có số đứng trước
                at = flat.find(key, at + 1, limits[i])
            if first >= 0:
                placed[i] = at if at >= 0 else first
        if i in placed:
            cursor = placed[i] + len(key)
    return placed


def restore_numbers(paras, lines):
    """Word có thể đánh số tự động: 'Điều 1.' không nằm trong phần chữ nên bị mất khi trích.

    Lấy lại số từ PDF cùng văn bản: xem ngay trước mỗi đoạn trong PDF có số nào.
    Trả về (đoạn đã đủ số, số nhãn đã khôi phục, tỉ lệ đoạn tìm thấy trong PDF).
    """
    starts, chunks, size = set(), [], 0
    for line in lines:
        starts.add(size)
        chunks.append(_squeeze(line))
        size += len(chunks[-1])
    flat = "".join(chunks)
    keys, whole = [], []
    for para in paras:
        plain = not para.startswith(("|", "[^"))
        pieces = [_squeeze(p) for p in re.split(r"\[\^e?\d+\]", para)] if plain else [""]
        keys.append(pieces[0][:45])
        whole.append(max(pieces, key=len)[:45])
    placed = _anchors(keys, flat, starts)
    out, restored, previous = [], 0, ""
    for i, para in enumerate(paras):
        at = placed.get(i)
        if at is not None and not LABEL_START.match(para):
            label = _label_before(flat, at, starts)
            # Số thuộc về đuôi câu trước ("... tại khoản 1.") thì không phải nhãn của đoạn này.
            if label and not (previous and flat[:at].endswith(previous[-12:])):
                name = re.sub(r"^(“?[^\W\d]{3,}?)(?=[\dIVXLC]+\.?$|\d)", r"\1 ", label.group(0))
                para = name + ("\n\n" if name[0] in "CM" else " ") + para
                restored += 1
        out.append(para)
        previous = _squeeze(para)
    wanted = [w for w in whole if len(w) >= 12]
    return "\n\n".join(out).split("\n\n"), restored, sum(w in flat for w in wanted) / max(1, len(wanted))


def paragraphs(blob):
    if blob[:2] == b"PK":
        return _docx(blob)
    if blob[:4] == b"\xd0\xcf\x11\xe0":
        return _doc(blob)
    if blob[:5] == b"%PDF-":
        return _pdf(blob)
    raise ValueError("định dạng chưa hỗ trợ (chỉ nhận .docx, .doc, .pdf)")


def reading_copy(blob, lines=None):
    """(bản đọc, {thông tin đối chiếu PDF}). lines: dòng chữ của PDF cùng văn bản, nếu có."""
    paras = paragraphs(blob)
    if not lines or sum(map(len, lines)) < 1500:
        return "\n\n".join(paras), {}
    paras, restored, ratio = restore_numbers([p for t in paras for p in t.split("\n\n")], lines)
    return "\n\n".join(paras), {"so_khoi_phuc": restored, "khop": round(ratio, 3)}


def articles_in(lines):
    """Dãy Điều chính đọc thẳng từ đầu dòng PDF, để phát hiện Điều mà bản đọc bỏ sót."""
    out, last = [], 0
    for line in lines:
        m = re.match(r"^(?:Điều|ĐIỀU)(\d+)([a-zđ]?)[.:]", _squeeze(line[:40]))
        if m and (int(m.group(1)) == last + 1 or (int(m.group(1)) == last and m.group(2))):
            last = int(m.group(1))
            out.append(m.group(1) + m.group(2))
    return out


def unconfirmed(headings, lines):
    """Các (số Điều, tên) của bản đọc mà PDF không có đúng cặp số + tên đó."""
    flat = "".join(map(_squeeze, lines)).lower()
    out = []
    for name, title in headings:
        words = next((w for w in (_squeeze(p) for p in re.split(r"\[\^e?\d+\]", title)) if len(w) > 2), "")[:25].lower()
        if not re.search(r"điều%s[^\W\d_]?\d{0,3}[.:]?\d{0,3}[.:]?\W{0,3}%s" % (name, re.escape(words)), flat):
            out.append(name)
    return out

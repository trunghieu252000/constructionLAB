"""Đọc danh sách văn bản trên Công báo điện tử (congbao.chinhphu.vn)."""

import gzip
import html
import re
import threading
import time
import unicodedata
import urllib.error
import urllib.request

BASE = "https://congbao.chinhphu.vn"
USER_AGENT = "personal-offline-archive/1.0"
ALLOWED_DOWNLOAD_HOST = re.compile(r"^https://[a-z0-9]+\.cdnchinhphu\.vn/")

# Cơ quan -> đường dẫn danh sách. Chỉ những cơ quan ban hành văn bản liên quan thẩm định BĐS.
AGENCIES = {
    "Quốc hội": "quoc-hoi-c31",
    "UBTVQH": "uy-ban-thuong-vu-quoc-hoi-c28",
    "Chính phủ": "chinh-phu-c1",
    "Văn phòng Quốc hội": "van-phong-quoc-hoi-c47",
    "Bộ Xây dựng": "bo-xay-dung-c16",
    "Bộ Tài chính": "bo-tai-chinh-c10",
    "Bộ Nông nghiệp và Môi trường": "bo-nong-nghiep-va-moi-truong-c167",
    "Bộ Công an": "bo-cong-an-c26",
}


class FetchError(RuntimeError):
    pass


class Client:
    """GET lịch sự: giãn cách toàn cục giữa các request, thử lại lỗi tạm thời, dừng khi bị chặn."""

    def __init__(self, delay=0.3, timeout=40, retries=2):
        self.delay, self.timeout, self.retries = delay, timeout, retries
        self._lock = threading.Lock()
        self._next = 0.0

    def _wait(self):
        with self._lock:
            now = time.monotonic()
            start = max(now, self._next)
            self._next = start + self.delay
        time.sleep(max(0.0, start - now))

    def get(self, url):
        if not (url.startswith(BASE + "/") or ALLOWED_DOWNLOAD_HOST.match(url)):
            raise FetchError("URL ngoài danh sách cho phép: " + url)
        last = None
        for attempt in range(self.retries + 1):
            self._wait()
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept-Encoding": "gzip"})
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as res:
                    body = res.read()
                    return gzip.decompress(body) if res.headers.get("Content-Encoding") == "gzip" else body
            except urllib.error.HTTPError as exc:
                if exc.code in (403, 404, 429):
                    raise FetchError("HTTP %d: %s" % (exc.code, url))
                last = exc
            except OSError as exc:
                last = exc
            time.sleep(1.5 * (attempt + 1))
        raise FetchError("%s: %s" % (last, url))


def clean(fragment):
    text = html.unescape(re.sub(r"<[^>]+>", " ", fragment))
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", text)).strip()


def iso_date(text):
    m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4})", text or "")
    if not m or int(m.group(3)) < 1945:  # Công báo ghi 01/01/1900 khi không có ngày
        return ""
    return "%s-%02d-%02d" % (m.group(3), int(m.group(2)), int(m.group(1)))


def norm_number(text):
    """Chuẩn hoá số hiệu để so sánh: '96/2024/nđ-cp ' -> '96/2024/NĐ-CP'."""
    text = unicodedata.normalize("NFC", text or "").upper().replace("–", "-")
    return re.sub(r"\s+", "", text)


def part_order(url):
    """Thứ tự phần theo số Công báo trong tên file: file_name=2024_945+%2b+946_103-2024... -> (2024, 945)."""
    m = re.search(r"file_name=(\d{4})_(\d+)", url)
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)


def source_files(doc):
    """[(đuôi, [url từng phần])] theo thứ tự ưu tiên; PDF là phương án cuối."""
    return [(ext, doc["files"][ext]) for ext in ("docx", "doc", "pdf") if doc["files"].get(ext)]


def download(client, doc, read):
    """Tải đủ các phần ở định dạng đầu tiên đọc được. Trả về (đuôi, [bytes], [kết quả read])."""
    problems = []
    for ext, urls in source_files(doc):
        try:
            blobs = [client.get(url) for url in urls]
            return ext, blobs, [read(b) for b in blobs]
        except Exception as exc:  # thử định dạng kế tiếp, giữ lý do để báo cáo
            problems.append("%s: %s" % (ext, str(exc).split(": https://")[0]))
    raise FetchError("; ".join(problems) or "không có file tải về")


def list_url(slug, page):
    path = "/van-ban-dang-cong-bao/" + slug
    return BASE + path + (".htm" if page == 1 else "/trang-%d.htm" % page)


def parse_total_pages(page_html):
    m = re.search(r"totalPageSodo\s*=\s*(\d+)", page_html)
    return int(m.group(1)) if m else 1


def parse_list(page_html):
    """Trả về danh sách văn bản trong một trang danh sách."""
    docs = []
    for block in re.split(r'<div class="item--vb[^"]*"', page_html)[1:]:
        rows = {}
        for name, value in re.findall(
            r'<span class="name">(.*?)</span>\s*<div class="value">(.*?)</div>', block, re.S
        ):
            rows.setdefault(clean(name), clean(value))
        link = re.search(r'href="(/van-ban/[^"#]+-(\d+)\.htm)"', block)
        if not link or not rows.get("Số, ký hiệu"):
            continue
        files = {}
        for url, name in re.findall(r'href="(https://[^"]+/api/download/stream[^"]+)"[^>]*data-file="([^"]+)"', block):
            ext = name.rsplit(".", 1)[-1].lower()
            url = html.unescape(url)
            if url not in files.setdefault(ext, []):  # văn bản dài bị Công báo cắt thành nhiều file
                files[ext].append(url)
        for ext in files:
            files[ext].sort(key=part_order)
        docs.append({
            "id": link.group(2),
            "so_hieu": norm_number(rows["Số, ký hiệu"]),
            "loai": rows.get("Loại văn bản", ""),
            "co_quan": rows.get("Cơ quan ban hành", ""),
            "trich_yeu": rows.get("Trích yếu", ""),
            "ban_hanh": iso_date(rows.get("Ngày ban hành")),
            "hieu_luc": iso_date(rows.get("Ngày hiệu lực")),
            "cong_bao": rows.get("Công báo", ""),
            "url": BASE + link.group(1),
            "files": files,
        })
    return docs

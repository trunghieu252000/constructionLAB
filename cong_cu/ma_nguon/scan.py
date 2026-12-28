"""Quét danh sách Công báo vào danh mục cục bộ."""

import datetime as dt
from concurrent.futures import ThreadPoolExecutor

from .congbao import AGENCIES, FetchError, list_url, parse_list, parse_total_pages

BASELINE_SINCE = "2023-11-01"  # Luật Nhà ở và Luật KD BĐS hiện hành ban hành cuối 11/2023
# Danh sách xếp theo ngày ban hành; văn bản đăng muộn chen vào giữa, nên luôn đọc lùi thêm.
OVERLAP_DAYS = 120
BATCH = 4  # số trang đọc mỗi lượt của một cơ quan
WORKERS = 6


def scan_agency(client, slug, since, pool):
    first = client.get(list_url(slug, 1)).decode("utf-8", "replace")
    docs, total = parse_list(first), parse_total_pages(first)
    if not docs:
        raise FetchError("Trang danh sách không có văn bản nào; có thể giao diện Công báo đã đổi: " + slug)
    page, oldest = 2, min(d["ban_hanh"] or "9999" for d in docs)
    while page <= total and oldest >= since:
        pages = range(page, min(page + BATCH, total + 1))
        results = list(pool.map(lambda p: parse_list(client.get(list_url(slug, p)).decode("utf-8", "replace")), pages))
        for number, found in zip(pages, results):
            if not found:
                raise FetchError("Trang %d của %s rỗng" % (number, slug))
            docs.extend(found)
        dates = [d["ban_hanh"] for d in results[-1] if d["ban_hanh"]]
        oldest = max(dates) if dates else oldest  # ngày mới nhất của trang cuối: chắc chắn đã qua mốc
        page += BATCH
    return [d for d in docs if not d["ban_hanh"] or d["ban_hanh"] >= since]


def scan(client, catalog, log=print, since=None):
    """Cập nhật catalog tại chỗ, các cơ quan chạy song song. Trả về (id văn bản mới, lỗi theo cơ quan)."""
    docs, state = catalog.setdefault("docs", {}), catalog.setdefault("last_scan", {})
    now = dt.datetime.now(dt.timezone.utc)
    stamp = now.isoformat(timespec="seconds")

    def start_date(slug):
        if since or slug not in state:
            return since or BASELINE_SINCE
        last = dt.datetime.fromisoformat(state[slug])
        return max(BASELINE_SINCE, (last - dt.timedelta(days=OVERLAP_DAYS)).date().isoformat())

    new, errors = [], {}
    # Hai pool riêng: luồng cơ quan chờ luồng tải trang, dùng chung một pool sẽ tự khoá nhau.
    with ThreadPoolExecutor(WORKERS) as pages, ThreadPoolExecutor(len(AGENCIES)) as agencies:
        jobs = {n: agencies.submit(scan_agency, client, s, start_date(s), pages) for n, s in AGENCIES.items()}
        for name, job in jobs.items():
            slug = AGENCIES[name]
            try:
                found = job.result()
            except FetchError as exc:
                errors[name] = str(exc)
                log("  LỖI %s: %s" % (name, exc))
                continue
            added = 0
            for doc in found:
                old = docs.get(doc["id"])
                doc["first_seen"] = old["first_seen"] if old else stamp
                if not old:
                    added += 1
                    if slug in state:  # lần quét nền đầu tiên không tính là "mới"
                        new.append(doc["id"])
                docs[doc["id"]] = doc
            log("  %s: đọc %d, thêm %d (từ %s)" % (name, len(found), added, start_date(slug)))
            state[slug] = stamp
    return new, errors

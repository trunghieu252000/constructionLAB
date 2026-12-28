#!/usr/bin/env python3
"""Kiểm kê file trong ho_so_du_an/ — chạy được trên macOS, Linux và Windows.

Cách dùng (từ thư mục gốc repo):
    .venv/bin/python cong_cu/kiem_ke.py [thu_muc ...]

Mỗi dòng: <ngày>|<kích thước byte>|<sha256 12 ký tự>|<đường dẫn>
- <ngày> = ngày sửa đổi file (mtime), chỉ để tham khảo.
- So sánh sha256 với lần index trước để biết file đã đổi — KHÔNG dựa vào ngày,
  vì chép thư mục sang máy khác có thể làm ngày thay đổi.
"""
import datetime
import hashlib
import sys
from pathlib import Path
from typing import Iterator, Optional, Sequence

DEFAULT_ROOTS = ("ho_so_du_an",)
SKIP_NAMES = frozenset({".DS_Store", ".gitkeep", "INDEX.md", "README.md"})
HASH_PREFIX_LEN = 12
CHUNK_SIZE = 1 << 20


def iter_files(roots: Sequence[str]) -> Iterator[Path]:
    for root in roots:
        base = Path(root)
        if not base.is_dir():
            print(f"[inventory] bỏ qua: không có thư mục {root}", file=sys.stderr)
            continue
        yield from sorted(p for p in base.rglob("*") if p.is_file() and p.name not in SKIP_NAMES)


def sha256_prefix(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK_SIZE), b""):
            digest.update(chunk)
    return digest.hexdigest()[:HASH_PREFIX_LEN]


def file_date(path: Path) -> str:
    return datetime.date.fromtimestamp(path.stat().st_mtime).isoformat()


def inventory_line(path: Path) -> str:
    return f"{file_date(path)}|{path.stat().st_size}|{sha256_prefix(path)}|{path.as_posix()}"


def main(argv: Optional[Sequence[str]] = None) -> int:
    roots = list(argv if argv is not None else sys.argv[1:]) or list(DEFAULT_ROOTS)
    count = 0
    for path in iter_files(roots):
        try:
            print(inventory_line(path))
            count += 1
        except OSError as exc:
            print(f"[inventory] không đọc được {path}: {exc}", file=sys.stderr)
    print(f"[inventory] tổng số file: {count}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):  # Windows mặc định không in được tiếng Việt khi chuyển hướng
        stream.reconfigure(encoding="utf-8")
    sys.exit(main())

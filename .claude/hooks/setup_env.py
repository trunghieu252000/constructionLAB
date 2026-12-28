#!/usr/bin/env python3
"""Tạo/cập nhật .venv theo requirements.txt. Chạy được trên macOS, Linux và Windows; không cần git hay bash.

Lần đầu trên mỗi máy (chưa có .venv):
    Windows:      nhấp đúp setup-windows.bat
    macOS/Linux:  python3 .claude/hooks/setup_env.py
Từ đó về sau SessionStart hook tự gọi lại bằng chính .venv: không có gì đổi thì thoát ngay.

Mọi hệ điều hành dùng chung đường dẫn .venv/bin/python (hooks, skills, CLAUDE.md đều gọi đường dẫn này).
Windows vốn đặt Python ở .venv/Scripts/, nên script chép thêm một bản launcher sang .venv/bin/python.exe.
"""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]
VENV_DIR = PROJECT_DIR / ".venv"
REQ_FILE = PROJECT_DIR / "requirements.txt"
STAMP_FILE = VENV_DIR / ".requirements.sha256"
MIN_PYTHON = (3, 9)
CHECK_IN_VENV = "import sys; sys.exit(sys.prefix == sys.base_prefix)"  # exit 0 khi đúng là Python của venv


class SetupError(Exception):
    pass


def venv_python(windows=os.name == "nt"):
    return VENV_DIR / "bin" / ("python.exe" if windows else "python")


def is_usable(python):
    """False nếu thiếu file, hoặc .venv chép từ máy/hệ điều hành khác nên không chạy được."""
    if not python.is_file():
        return False
    try:
        return subprocess.run([str(python), "-c", CHECK_IN_VENV], capture_output=True, timeout=60).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def add_windows_launcher(venv_dir):
    bin_dir = venv_dir / "bin"
    bin_dir.mkdir(exist_ok=True)
    shutil.copy2(venv_dir / "Scripts" / "python.exe", bin_dir / "python.exe")


def run(args, error):
    if subprocess.run([str(a) for a in args]).returncode != 0:
        raise SetupError(error)


def main():
    if sys.version_info < MIN_PYTHON:
        raise SetupError("cần Python %d.%d trở lên, đang dùng %s" % (*MIN_PYTHON, sys.version.split()[0]))
    # Chuẩn hoá xuống dòng để CRLF/LF không làm cài lại vô ích khi chép giữa các máy
    req_hash = hashlib.sha256(REQ_FILE.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    python = venv_python()
    usable = is_usable(python)
    if usable and STAMP_FILE.is_file() and STAMP_FILE.read_text(encoding="utf-8").strip() == req_hash:
        return
    if not usable:
        run([sys.executable, "-m", "venv", "--clear", VENV_DIR],
            "không tạo được .venv (Linux có thể cần gói python3-venv)")
        if os.name == "nt":
            add_windows_launcher(VENV_DIR)
        if not is_usable(python):
            raise SetupError("đã tạo .venv nhưng không chạy được %s" % python)
    run([python, "-m", "pip", "install", "-q", "--disable-pip-version-check", "-r", REQ_FILE],
        "pip install thất bại, kiểm tra mạng tới PyPI")
    STAMP_FILE.write_text(req_hash + "\n", encoding="utf-8")
    print("[setup_env] Môi trường Python sẵn sàng: %s" % python)


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    try:
        main()
    except (SetupError, OSError) as exc:
        print("[setup_env] LỖI: %s" % exc, file=sys.stderr)
        sys.exit(1)

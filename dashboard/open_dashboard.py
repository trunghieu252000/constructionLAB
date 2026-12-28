"""Mở bảng theo dõi agent trên trình duyệt; tự bật server chạy nền nếu chưa có. Chạy trên macOS/Linux/Windows.

Chạy:  .venv/bin/python dashboard/open_dashboard.py [--no-browser]
Exit 0: in địa chỉ trang. Exit 1: không bật được server.
Chỉ dùng stdlib (Python 3.9).
"""
import argparse
import json
import os
import socket
import subprocess
import sys
import time
import urllib.request
import webbrowser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from server import DEFAULT_PORT, HOST, PROJECT_DIR  # noqa: E402

SERVER_SCRIPT = os.path.join(PROJECT_DIR, "dashboard", "server.py")
PORTS = range(DEFAULT_PORT, DEFAULT_PORT + 10)  # cổng bị chương trình khác chiếm thì thử cổng kế tiếp
START_TIMEOUT_S = 15


def is_our_dashboard(port):
    """True nếu cổng đang chạy đúng dashboard của thư mục project này (không phải bản sao khác)."""
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))  # không đi qua proxy công ty
    try:
        with opener.open("http://%s:%d/api/info" % (HOST, port), timeout=2) as response:
            info = json.loads(response.read())
        return isinstance(info, dict) and info.get("project_dir") == PROJECT_DIR
    except (OSError, ValueError):
        return False


def port_in_use(port):
    with socket.socket() as probe:
        probe.settimeout(1)
        return probe.connect_ex((HOST, port)) == 0


def start_server(port):
    """Bật server tách khỏi phiên Claude, để trang không tắt khi lệnh này kết thúc."""
    args = [sys.executable, "-X", "utf8", SERVER_SCRIPT, "--port", str(port)]
    options = {"cwd": PROJECT_DIR, "stdin": subprocess.DEVNULL,
               "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
    if os.name != "nt":
        return subprocess.Popen(args, start_new_session=True, **options)
    flags = subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP
    try:
        return subprocess.Popen(args, creationflags=flags | subprocess.CREATE_BREAKAWAY_FROM_JOB, **options)
    except OSError:  # môi trường không cho tách khỏi job
        return subprocess.Popen(args, creationflags=flags, **options)


def ensure_server():
    """Trả về cổng đang chạy dashboard, hoặc None nếu không bật được."""
    used = [port for port in PORTS if port_in_use(port)]
    for port in used:
        if is_our_dashboard(port):
            return port
    free = [port for port in PORTS if port not in used]
    if not free:
        return None
    process = start_server(free[0])
    deadline = time.time() + START_TIMEOUT_S
    while time.time() < deadline and process.poll() is None:
        if is_our_dashboard(free[0]):
            return free[0]
        time.sleep(0.2)
    return None


def main():
    parser = argparse.ArgumentParser(description="Mở bảng theo dõi agent")
    parser.add_argument("--no-browser", action="store_true", help="chỉ bật server, không mở trình duyệt")
    args = parser.parse_args()
    port = ensure_server()
    if port is None:
        print("Không bật được dashboard. Chạy trực tiếp để xem lỗi: .venv/bin/python dashboard/server.py", file=sys.stderr)
        return 1
    url = "http://%s:%d" % (HOST, port)
    if args.no_browser or webbrowser.open(url):
        print("Dashboard: %s" % url)
    else:
        print("Dashboard đang chạy nhưng không tự mở được trình duyệt, hãy mở: %s" % url)
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    sys.exit(main())

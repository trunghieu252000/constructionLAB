"""Dashboard realtime cho pipeline thẩm định: đọc ket_qua/_nhat_ky/*.jsonl và đẩy qua SSE.

Chạy:  .venv/bin/python dashboard/server.py [--port 8765]
Mở:    http://127.0.0.1:8765

Chỉ bind 127.0.0.1 (log chứa nguyên văn báo cáo thẩm định). Chỉ dùng stdlib (Python 3.9).
"""
import argparse
import json
import os
import re
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from findings_parser import parse_findings, parse_verdict  # noqa: E402

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVENTS_DIR = os.path.join(PROJECT_DIR, "ket_qua", "_nhat_ky")
STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
INDEX_HTML = os.path.join(STATIC_DIR, "index.html")
STATIC_PREFIX = "/static/"
STATIC_FILE_PATTERN = re.compile(r"^[A-Za-z0-9_-]+\.(js|css|html)$")
CONTENT_TYPES = {"js": "text/javascript; charset=utf-8", "css": "text/css; charset=utf-8", "html": "text/html; charset=utf-8"}
DEFAULT_PORT = 8765
HOST = "127.0.0.1"
TAIL_POLL_SECONDS = 0.4
KEEPALIVE_SECONDS = 15
SESSION_ID_PATTERN = re.compile(r"^[A-Za-z0-9_-]+$")
PROMPT_PREVIEW_CHARS = 120
# Một phiên là lần thẩm định khi đã kiểm kho luật hoặc đã gọi một trong 5 vai; các phiên hỏi đáp thường không hiện.
PIPELINE_AGENTS = {"legal-advisor", "construction-qc", "finance-cfo", "project-director", "excel-assistant"}
_known_reviews = set()


def is_review(path):
    if path in _known_reviews:
        return True
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            try:
                record = json.loads(line)
            except ValueError:
                continue
            if record.get("agent_type") in PIPELINE_AGENTS or (record.get("tool_name") == "Skill" and record.get("target") == "kb-indexer"):
                _known_reviews.add(path)
                return True
    return False


def list_sessions(events_dir=EVENTS_DIR):
    """Các lần thẩm định, mới nhất trước, kèm câu hỏi đầu tiên của User để dễ nhận ra."""
    if not os.path.isdir(events_dir):
        return []
    sessions = []
    for name in os.listdir(events_dir):
        if not name.endswith(".jsonl"):
            continue
        path = os.path.join(events_dir, name)
        if not is_review(path):
            continue
        sessions.append({
            "id": name[: -len(".jsonl")],
            "mtime": os.path.getmtime(path),
            "size": os.path.getsize(path),
            "first_prompt": _first_prompt(path),
        })
    return sorted(sessions, key=lambda s: s["mtime"], reverse=True)


def _first_prompt(path):
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            try:
                record = json.loads(line)
            except ValueError:
                continue
            if record.get("event") == "UserPromptSubmit" and record.get("prompt"):
                return record["prompt"][:PROMPT_PREVIEW_CHARS]
    return None


def resolve_static_path(name, static_dir=STATIC_DIR):
    """Chỉ phục vụ file phẳng trong static/ (không thư mục con) để chặn path traversal."""
    if not STATIC_FILE_PATTERN.match(name):
        return None
    path = os.path.join(static_dir, name)
    return path if os.path.isfile(path) else None


def enrich(record):
    """Gắn phát hiện rủi ro + phán quyết vào sự kiện có báo cáo nguyên văn của agent."""
    report = record.get("report")
    if report:
        record["findings"] = parse_findings(report)
        record["verdict"] = parse_verdict(report)
    return record


def resolve_session_path(session_id, events_dir=EVENTS_DIR):
    if session_id in (None, "", "latest"):
        sessions = list_sessions(events_dir)
        return os.path.join(events_dir, sessions[0]["id"] + ".jsonl") if sessions else None
    if not SESSION_ID_PATTERN.match(session_id):
        return None
    path = os.path.join(events_dir, session_id + ".jsonl")
    return path if os.path.isfile(path) else None


class DashboardHandler(BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802 (tên do http.server quy định)
        url = urlparse(self.path)
        query = parse_qs(url.query)
        if url.path == "/":
            self._send_file(INDEX_HTML, "text/html; charset=utf-8")
        elif url.path.startswith(STATIC_PREFIX):
            self._send_static(url.path[len(STATIC_PREFIX):])
        elif url.path == "/api/info":  # open_dashboard.py dùng để nhận ra đúng server của project này
            self._send_json({"project_dir": PROJECT_DIR})
        elif url.path == "/api/sessions":
            self._send_json(list_sessions())
        elif url.path == "/api/stream":
            self._stream(query.get("session", ["latest"])[0])
        else:
            self.send_error(404)

    def log_message(self, fmt, *args):  # SSE giữ kết nối lâu, tắt log truy cập cho đỡ ồn
        return

    def _send_static(self, name):
        path = resolve_static_path(name)
        if path is None:
            self.send_error(404)
            return
        self._send_file(path, CONTENT_TYPES[name.rsplit(".", 1)[1]])

    def _send_file(self, path, content_type):
        with open(path, "rb") as handle:
            body = handle.read()
        self._send_bytes(body, content_type)

    def _send_json(self, data):
        self._send_bytes(json.dumps(data, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

    def _send_bytes(self, body, content_type):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _stream(self, session_id):
        path = resolve_session_path(session_id)
        if path is None:
            self.send_error(404, "Session log not found")  # status line HTTP chỉ nhận latin-1
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        try:
            self._tail(path)
        except ConnectionError:
            return  # trình duyệt đóng tab hoặc đổi phiên

    def _tail(self, path):
        self._write_sse("session", json.dumps({"id": os.path.basename(path)[: -len(".jsonl")]}))
        last_keepalive = time.time()
        pending = ""
        with open(path, encoding="utf-8") as handle:
            while True:
                chunk = handle.readline()
                if chunk:
                    pending += chunk
                    if pending.endswith("\n"):  # chỉ gửi dòng đã ghi xong
                        self._emit_line(pending)
                        pending = ""
                    continue
                if time.time() - last_keepalive > KEEPALIVE_SECONDS:
                    self.wfile.write(b": keepalive\n\n")
                    self.wfile.flush()
                    last_keepalive = time.time()
                time.sleep(TAIL_POLL_SECONDS)

    def _emit_line(self, line):
        try:
            record = json.loads(line)
        except ValueError:
            return  # dòng hỏng (hiếm), bỏ qua thay vì làm đứt luồng
        self._write_sse("agent-event", json.dumps(enrich(record), ensure_ascii=False))

    def _write_sse(self, event, data):
        self.wfile.write(("event: %s\ndata: %s\n\n" % (event, data)).encode("utf-8"))
        self.wfile.flush()


def main():
    parser = argparse.ArgumentParser(description="Dashboard realtime hoạt động agent")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    args = parser.parse_args()
    server = ThreadingHTTPServer((HOST, args.port), DashboardHandler)
    server.daemon_threads = True
    print("Dashboard: http://%s:%d  (log: %s)" % (HOST, args.port, os.path.relpath(EVENTS_DIR, PROJECT_DIR)))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng dashboard.")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):  # Windows mặc định không in được tiếng Việt khi chuyển hướng
        stream.reconfigure(encoding="utf-8")
    main()

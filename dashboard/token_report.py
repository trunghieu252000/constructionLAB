"""Đo token thực tế của một phiên Claude Code, tách theo từng agent, đọc từ transcript.

Chạy SAU KHI phiên thẩm định kết thúc (phiên còn chạy thì token còn tăng):
    .venv/bin/python dashboard/token_report.py <session_id>      # id hiện trong ô "Phiên" của dashboard
    .venv/bin/python dashboard/token_report.py latest            # phiên thật mới nhất trong ket_qua/_nhat_ky/

Transcript: <config>/projects/<project>/<session_id>.jsonl (Main) và
            <config>/projects/<project>/<session_id>/subagents/agent-*.jsonl (+ .meta.json ghi agentType).
Một câu trả lời nhiều khối nội dung được ghi thành nhiều dòng cùng message.id và cùng usage,
nên PHẢI lọc trùng theo message.id, nếu không số sẽ bị nhân lên ~2-3 lần.
Chỉ dùng stdlib (Python 3.9).
"""
import argparse
import glob
import json
import os
import sys

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVENTS_DIR = os.path.join(PROJECT_DIR, "ket_qua", "_nhat_ky")
USAGE_FIELDS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")
COLUMN_TITLES = ("Input mới", "Ghi cache", "Đọc cache", "Đầu ra")
MAIN_AGENT = "main"


def config_dirs():
    candidates = [os.environ.get("CLAUDE_CONFIG_DIR"), os.path.expanduser("~/.claude"), os.path.expanduser("~/.claude-hd")]
    return [d for d in dict.fromkeys(candidates) if d and os.path.isdir(d)]


def find_main_transcript(session_id, dirs=None):
    for base in dirs if dirs is not None else config_dirs():
        matches = glob.glob(os.path.join(base, "projects", "*", session_id + ".jsonl"))
        if matches:
            return matches[0]
    return None


def latest_session_id(events_dir=EVENTS_DIR):
    logs = [f for f in glob.glob(os.path.join(events_dir, "*.jsonl")) if not os.path.basename(f).startswith("demo-")]
    if not logs:
        return None
    return os.path.basename(max(logs, key=os.path.getmtime))[: -len(".jsonl")]


def sum_usage(transcript_path):
    """Cộng usage của các câu trả lời, mỗi message.id chỉ tính một lần."""
    totals = dict.fromkeys(USAGE_FIELDS, 0)
    seen, models = set(), set()
    with open(transcript_path, encoding="utf-8") as handle:
        for line in handle:
            try:
                message = json.loads(line).get("message")
            except ValueError:
                continue
            if not isinstance(message, dict) or not message.get("usage"):
                continue
            message_id = message.get("id")
            if message_id in seen:
                continue
            seen.add(message_id)
            if message.get("model"):
                models.add(message["model"])
            for field in USAGE_FIELDS:
                totals[field] += message["usage"].get(field) or 0
    return {"messages": len(seen), "models": sorted(models), **totals}


def subagent_type(transcript_path):
    meta_path = transcript_path[: -len(".jsonl")] + ".meta.json"
    try:
        with open(meta_path, encoding="utf-8") as handle:
            return json.load(handle).get("agentType") or "subagent"
    except (OSError, ValueError):
        return "subagent"


def merge(into, usage):
    into["runs"] = into.get("runs", 0) + 1
    into["messages"] = into.get("messages", 0) + usage["messages"]
    into["models"] = sorted(set(into.get("models", [])) | set(usage["models"]))
    for field in USAGE_FIELDS:
        into[field] = into.get(field, 0) + usage[field]
    return into


def session_report(main_transcript):
    """{agent_type: usage} cho Main và mọi subagent; agent chạy lại nhiều lần được cộng dồn."""
    report = {MAIN_AGENT: merge({}, sum_usage(main_transcript))}
    subagent_dir = os.path.join(main_transcript[: -len(".jsonl")], "subagents")
    for path in sorted(glob.glob(os.path.join(subagent_dir, "agent-*.jsonl"))):
        merge(report.setdefault(subagent_type(path), {}), sum_usage(path))
    return report


def format_report(session_id, report):
    rows = sorted(report.items(), key=lambda kv: (kv[0] != MAIN_AGENT, kv[0]))
    width = max(len(name) for name, _ in rows + [("TỔNG", None)]) + 2
    header = "%-*s%7s" % (width, "Agent", "Lượt") + "".join("%14s" % t for t in COLUMN_TITLES) + "   Model"
    lines = ["Token của phiên %s (đã lọc trùng theo message.id)" % session_id, header, "-" * len(header)]
    totals = dict.fromkeys(USAGE_FIELDS, 0)
    for name, usage in rows:
        for field in USAGE_FIELDS:
            totals[field] += usage[field]
        runs = " x%d" % usage["runs"] if usage["runs"] > 1 else ""
        lines.append("%-*s%7d" % (width, name + runs, usage["messages"])
                     + "".join("%14s" % format(usage[f], ",") for f in USAGE_FIELDS) + "   " + ", ".join(usage["models"]))
    lines.append("-" * len(header))
    lines.append("%-*s%7s" % (width, "TỔNG", "") + "".join("%14s" % format(totals[f], ",") for f in USAGE_FIELDS))
    lines.append("Đọc cache tính giá thấp hơn nhiều so với input mới; xem bảng giá hiện hành để quy ra tiền.")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Đo token theo agent của một phiên Claude Code")
    parser.add_argument("session", help='session_id, hoặc "latest" = phiên thật mới nhất trong ket_qua/_nhat_ky/')
    parser.add_argument("--json", dest="json_path", help="ghi thêm kết quả ra file JSON")
    args = parser.parse_args()
    session_id = latest_session_id() if args.session == "latest" else args.session
    if not session_id:
        print("Không tìm thấy phiên nào trong ket_qua/_nhat_ky/.", file=sys.stderr)
        return 1
    transcript = find_main_transcript(session_id)
    if not transcript:
        print("Không tìm thấy transcript của phiên %s trong %s." % (session_id, ", ".join(config_dirs()) or "(không có thư mục cấu hình)"), file=sys.stderr)
        return 1
    report = session_report(transcript)
    print(format_report(session_id, report))
    if args.json_path:
        with open(args.json_path, "w", encoding="utf-8") as handle:
            json.dump({"session_id": session_id, "agents": report}, handle, ensure_ascii=False, indent=2)
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):  # Windows mặc định không in được tiếng Việt khi chuyển hướng
        stream.reconfigure(encoding="utf-8")
    sys.exit(main())

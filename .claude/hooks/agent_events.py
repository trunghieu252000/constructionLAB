#!/usr/bin/env python3
"""Hook ghi sự kiện hoạt động của main session và subagent ra JSONL để dashboard đọc realtime.

Đăng ký trong .claude/settings.json cho: SessionStart, UserPromptSubmit, PreToolUse,
PostToolUse, SubagentStart, SubagentStop, Stop (chạy async, không chặn phiên).

Đầu ra: ket_qua/_nhat_ky/<session_id>.jsonl, mỗi dòng 1 sự kiện đã rút gọn.
Chỉ dùng stdlib, tương thích Python 3.9, chạy trên macOS/Linux/Windows. Lỗi được in ra stderr nhưng luôn exit 0 để không làm hỏng phiên.
"""
import json
import os
import re
import sys
import time

try:
    import fcntl
except ImportError:  # Windows
    fcntl = None
    import msvcrt

EVENTS_SUBDIR = os.path.join("ket_qua", "_nhat_ky")
TEXT_CAP = 4000  # ký tự, cho prompt / lệnh / kết quả tool thông thường
REPORT_CAP = 200000  # ký tự, cho báo cáo nguyên văn của agent (cần để bóc phát hiện rủi ro)
SAFE_SESSION_ID = re.compile(r"[^A-Za-z0-9_-]")
AGENT_TOOL_NAMES = ("Agent", "Task")
SHELL_TOOL_NAMES = ("Bash", "PowerShell")  # Windows không có Git Bash thì Claude Code dùng PowerShell
MAIN_AGENT = "main"
# Khoá của Windows chặn cả việc đọc vùng bị khoá, nên khoá 1 byte ở xa cuối file để dashboard vẫn đọc được
WINDOWS_LOCK_OFFSET = 1 << 30

# Trường đại diện của tool_input để hiển thị "đang làm gì" trên dashboard
TOOL_TARGET_KEYS = ("file_path", "path", "command", "pattern", "url", "query", "skill", "notebook_path")


def _cap(value, limit=TEXT_CAP):
    if value is None:
        return None
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    if len(text) <= limit:
        return text
    return text[:limit] + "… [cắt bớt %d ký tự]" % (len(text) - limit)


def _tool_target(tool_name, tool_input):
    if not isinstance(tool_input, dict):
        return None
    if tool_name in AGENT_TOOL_NAMES:
        return tool_input.get("subagent_type") or "general-purpose"
    for key in TOOL_TARGET_KEYS:
        if tool_input.get(key):
            return _cap(str(tool_input[key]), 500)
    return None


def _agent_report_text(tool_response):
    """Ghép các khối text trong tool_response của Agent tool thành báo cáo nguyên văn."""
    if not isinstance(tool_response, dict):
        return _cap(tool_response, REPORT_CAP)
    content = tool_response.get("content")
    if isinstance(content, list):
        parts = [b.get("text", "") for b in content if isinstance(b, dict)]
        return _cap("\n".join(p for p in parts if p), REPORT_CAP)
    return _cap(content, REPORT_CAP)


def _tool_fields(payload, event):
    tool_name = payload.get("tool_name")
    tool_input = payload.get("tool_input") or {}
    fields = {
        "tool_name": tool_name,
        "tool_use_id": payload.get("tool_use_id"),
        "target": _tool_target(tool_name, tool_input),
    }
    is_agent_call = tool_name in AGENT_TOOL_NAMES
    if event == "PreToolUse":
        if is_agent_call:
            fields["description"] = tool_input.get("description")
            fields["prompt"] = _cap(tool_input.get("prompt"))
        elif tool_name in SHELL_TOOL_NAMES:
            fields["description"] = tool_input.get("description")
        return fields

    response = payload.get("tool_response")
    fields["duration_ms"] = payload.get("duration_ms")
    if is_agent_call and isinstance(response, dict):
        fields["agent_status"] = response.get("status")
        fields["child_agent_id"] = response.get("agentId")
        fields["total_tokens"] = response.get("totalTokens")
        fields["total_tool_uses"] = response.get("totalToolUseCount")
        fields["report"] = _agent_report_text(response)
    else:
        fields["result_preview"] = _cap(response, 600)
    return fields


def build_event(payload, now=None):
    """Chuyển payload hook thô thành sự kiện gọn cho dashboard."""
    event = payload.get("hook_event_name", "Unknown")
    record = {
        "ts": now if now is not None else time.time(),
        "event": event,
        "session_id": payload.get("session_id"),
        "agent_id": payload.get("agent_id"),
        "agent_type": payload.get("agent_type") or MAIN_AGENT,
    }
    if event in ("PreToolUse", "PostToolUse"):
        record.update(_tool_fields(payload, event))
    elif event == "UserPromptSubmit":
        record["prompt"] = _cap(payload.get("prompt"))
    elif event == "SessionStart":
        record["source"] = payload.get("source")
        record["agent_type"] = MAIN_AGENT
    elif event == "SubagentStop":
        record["report"] = _cap(payload.get("last_assistant_message"), REPORT_CAP)
    elif event == "Stop":
        record["message"] = _cap(payload.get("last_assistant_message"))
    return record


def is_internal_agent_event(payload):
    """Agent nội bộ của Claude Code (có agent_id nhưng không có agent_type) không thuộc pipeline.

    Nếu ghi lại, chúng bị gán nhầm thành "main" và hiện như Main tự nộp báo cáo cho chính mình.
    """
    return bool(payload.get("agent_id")) and not payload.get("agent_type")


def events_file_path(project_dir, session_id):
    safe_id = SAFE_SESSION_ID.sub("_", session_id or "unknown-session") or "unknown-session"
    return os.path.join(project_dir, EVENTS_SUBDIR, safe_id + ".jsonl")


def _lock(handle):
    if fcntl:
        fcntl.flock(handle, fcntl.LOCK_EX)
        return
    os.lseek(handle.fileno(), WINDOWS_LOCK_OFFSET, os.SEEK_SET)
    msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)


def _unlock(handle):
    if fcntl:
        fcntl.flock(handle, fcntl.LOCK_UN)
        return
    os.lseek(handle.fileno(), WINDOWS_LOCK_OFFSET, os.SEEK_SET)
    msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)


def append_event(path, record):
    """Ghi 1 dòng, khoá file vì 3 agent ở bước [2] chạy song song cùng ghi."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    line = json.dumps(record, ensure_ascii=False) + "\n"
    with open(path, "a", encoding="utf-8", newline="\n") as handle:
        _lock(handle)
        try:
            handle.write(line)
            handle.flush()  # ghi xuống file trước khi nhả khoá
        finally:
            _unlock(handle)


def main():
    try:
        payload = json.load(sys.stdin)
        if is_internal_agent_event(payload):
            return 0
        project_dir = os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or os.getcwd()
        record = build_event(payload)
        append_event(events_file_path(project_dir, record["session_id"]), record)
    except Exception as exc:  # hook quan sát không được phép làm hỏng phiên làm việc
        print("[agent_events] bỏ qua sự kiện: %s" % exc, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())

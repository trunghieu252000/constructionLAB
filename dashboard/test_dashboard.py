"""Test hook ghi sự kiện, parser phát hiện rủi ro và các hàm đọc log của dashboard server."""
import importlib.util
import io
import json
import os
import sys

import pytest

DASHBOARD_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(DASHBOARD_DIR)
sys.path.insert(0, DASHBOARD_DIR)

from findings_parser import parse_findings, parse_verdict, severity_level  # noqa: E402
import server  # noqa: E402


def _load_hook_module():
    path = os.path.join(PROJECT_DIR, ".claude", "hooks", "agent_events.py")
    spec = importlib.util.spec_from_file_location("agent_events", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


hook = _load_hook_module()

LEGAL_REPORT = """## BÁO CÁO PHÁP LÝ
```yaml
- id: L-01
  domain: Pháp lý
  title: "Chưa nộp đủ tiền sử dụng đất"
  likelihood: 4
  impact: 5   # mất dự án
  worst_case: "Thu hồi đất"
  financial_exposure_vnd: 120,000,000,000
- id: L-02
  domain: Pháp lý
  title: 'Thế chấp ngân hàng chưa giải chấp'
  likelihood: 2
  impact: 3
```
### Ghi chú
- id: không phải phát hiện
"""


# ---- findings_parser ----

def test_parse_findings_reads_every_block_and_scores_it():
    findings = {f["id"]: f for f in parse_findings(LEGAL_REPORT)}

    assert set(findings) == {"L-01", "L-02"}
    assert findings["L-01"]["title"] == "Chưa nộp đủ tiền sử dụng đất"
    assert findings["L-01"]["impact"] == 5
    assert findings["L-01"]["score"] == 20
    assert findings["L-01"]["level"] == "NGHIÊM TRỌNG"
    assert findings["L-01"]["financial_exposure_vnd"] == 120000000000
    assert findings["L-02"]["title"] == "Thế chấp ngân hàng chưa giải chấp"
    assert findings["L-02"]["level"] == "TRUNG BÌNH"  # 2 x 3 = 6


def test_parse_findings_keeps_legal_basis_and_wrapped_values():
    text = ('- id: L-01\n  title: "Thế chấp"\n  worst_case: "Ngân hàng phát mãi\n    trước khi sang tên"\n'
            '  legal_basis: >\n    “phải thực hiện giải chấp”\n    (29/2023/QH15, Điều 40 khoản 1)\n  mitigation: Trả thẳng ngân hàng\n  impact: 4\n')

    finding = parse_findings(text)[0]

    assert finding["worst_case"] == "Ngân hàng phát mãi trước khi sang tên"
    assert finding["legal_basis"] == "“phải thực hiện giải chấp” (29/2023/QH15, Điều 40 khoản 1)"
    assert finding["mitigation"] == "Trả thẳng ngân hàng"
    assert finding["impact"] == 4


def test_parse_findings_later_block_with_same_id_wins():
    text = "- id: P-01\n  likelihood: 1\n  impact: 1\n\n- id: P-01\n  likelihood: 5\n  impact: 5\n"

    findings = parse_findings(text)

    assert len(findings) == 1
    assert findings[0]["score"] == 25


def test_parse_findings_handles_empty_and_unscored_input():
    assert parse_findings("") == []
    assert parse_findings(None) == []
    assert "score" not in parse_findings("- id: C-03\n  title: Thiếu hồ sơ hoàn công\n")[0]


@pytest.mark.parametrize("score,level", [(25, "NGHIÊM TRỌNG"), (15, "NGHIÊM TRỌNG"), (14, "CAO"), (8, "CAO"), (7, "TRUNG BÌNH"), (4, "TRUNG BÌNH"), (3, "THẤP")])
def test_severity_level_matches_claude_md_scale(score, level):
    assert severity_level(score) == level


@pytest.mark.parametrize("text,expected", [
    ("### 1. Phán quyết: **CONDITIONAL GO** — mức tin cậy Trung bình", "CONDITIONAL GO"),
    ("### 1. Phán quyết: NO-GO — mức tin cậy Cao", "NO-GO"),
    ("Phán quyết: GO", "GO"),
    ("Báo cáo không có kết luận", None),
])
def test_parse_verdict(text, expected):
    assert parse_verdict(text) == expected


# ---- hook agent_events ----

def test_build_event_marks_main_session_tool_calls_as_main():
    record = hook.build_event({"hook_event_name": "PreToolUse", "session_id": "s1", "tool_name": "Read",
                               "tool_use_id": "t1", "tool_input": {"file_path": "kho_luat/INDEX.md"}}, now=1.0)

    assert record["agent_type"] == "main"
    assert record["target"] == "kho_luat/INDEX.md"


def test_build_event_keeps_subagent_identity_on_tool_calls():
    record = hook.build_event({"hook_event_name": "PreToolUse", "session_id": "s1", "agent_id": "a1",
                               "agent_type": "legal-advisor", "tool_name": "Bash", "tool_use_id": "t2",
                               "tool_input": {"command": "ls ho_so_du_an", "description": "Liệt kê"}}, now=1.0)

    assert (record["agent_type"], record["agent_id"]) == ("legal-advisor", "a1")
    assert record["target"] == "ls ho_so_du_an"
    assert record["description"] == "Liệt kê"


def test_build_event_captures_agent_handoff_prompt_and_report():
    pre = hook.build_event({"hook_event_name": "PreToolUse", "tool_name": "Agent", "tool_use_id": "t3",
                            "tool_input": {"subagent_type": "finance-cfo", "description": "Thẩm định tài chính",
                                           "prompt": "Phân tích giá mua"}}, now=1.0)
    post = hook.build_event({"hook_event_name": "PostToolUse", "tool_name": "Agent", "tool_use_id": "t3",
                             "tool_input": {"subagent_type": "finance-cfo"}, "duration_ms": 5000,
                             "tool_response": {"status": "completed", "agentId": "a9", "totalTokens": 1234,
                                               "content": [{"type": "text", "text": "phần 1"}, {"type": "text", "text": "phần 2"}]}}, now=2.0)

    assert (pre["target"], pre["prompt"]) == ("finance-cfo", "Phân tích giá mua")
    assert post["report"] == "phần 1\nphần 2"
    assert (post["total_tokens"], post["child_agent_id"]) == (1234, "a9")


def test_build_event_caps_long_text_and_keeps_full_reports():
    long_prompt = "x" * (hook.TEXT_CAP + 50)
    long_report = "y" * (hook.TEXT_CAP + 50)

    prompt_event = hook.build_event({"hook_event_name": "UserPromptSubmit", "prompt": long_prompt})
    stop_event = hook.build_event({"hook_event_name": "SubagentStop", "agent_type": "legal-advisor",
                                   "last_assistant_message": long_report})

    assert len(prompt_event["prompt"]) < len(long_prompt)
    assert "cắt bớt 50" in prompt_event["prompt"]
    assert stop_event["report"] == long_report


def test_events_file_path_sanitizes_session_id(tmp_path):
    path = hook.events_file_path(str(tmp_path), "../../etc/passwd")

    assert os.path.dirname(path) == os.path.join(str(tmp_path), "ket_qua", "_nhat_ky")
    assert os.path.basename(path) == "______etc_passwd.jsonl"


def test_main_appends_one_json_line_per_event(tmp_path, monkeypatch):
    monkeypatch.setenv("CLAUDE_PROJECT_DIR", str(tmp_path))
    for prompt in ("câu 1", "câu 2"):
        monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps(
            {"hook_event_name": "UserPromptSubmit", "session_id": "abc", "prompt": prompt})))
        assert hook.main() == 0

    lines = (tmp_path / "ket_qua" / "_nhat_ky" / "abc.jsonl").read_text(encoding="utf-8").splitlines()
    assert [json.loads(line)["prompt"] for line in lines] == ["câu 1", "câu 2"]


def test_append_event_locks_far_from_data_on_windows(tmp_path, monkeypatch):
    """Giả lập msvcrt: khoá/mở cùng một vị trí ngoài vùng dữ liệu, nội dung vẫn nối vào cuối file."""
    calls = []

    class FakeMsvcrt:
        LK_LOCK, LK_UNLCK = "lock", "unlock"

        @staticmethod
        def locking(fd, mode, size):
            calls.append((mode, os.lseek(fd, 0, os.SEEK_CUR), size))

    monkeypatch.setattr(hook, "fcntl", None)
    monkeypatch.setattr(hook, "msvcrt", FakeMsvcrt, raising=False)
    path = tmp_path / "a.jsonl"
    hook.append_event(str(path), {"n": 1})
    hook.append_event(str(path), {"n": 2})

    assert path.read_bytes() == b'{"n": 1}\n{"n": 2}\n'
    assert calls == [("lock", hook.WINDOWS_LOCK_OFFSET, 1), ("unlock", hook.WINDOWS_LOCK_OFFSET, 1)] * 2


def test_open_dashboard_starts_once_and_skips_foreign_port(monkeypatch):
    import http.server
    import threading

    import open_dashboard

    # Cổng đầu do chương trình khác chiếm, cổng sau còn trống
    foreign = http.server.ThreadingHTTPServer((server.HOST, 0), http.server.SimpleHTTPRequestHandler)
    foreign.RequestHandlerClass.log_message = lambda *args: None
    threading.Thread(target=foreign.serve_forever, daemon=True).start()
    with open_dashboard.socket.socket() as probe:
        probe.bind((server.HOST, 0))
        free_port = probe.getsockname()[1]
    monkeypatch.setattr(open_dashboard, "PORTS", [foreign.server_port, free_port])
    started = []
    real_start = open_dashboard.start_server
    monkeypatch.setattr(open_dashboard, "start_server", lambda port: started.append(real_start(port)) or started[-1])
    try:
        assert open_dashboard.ensure_server() == free_port
        assert open_dashboard.ensure_server() == free_port
        assert len(started) == 1
    finally:
        for process in started:
            process.kill()
            process.wait()
        foreign.shutdown()
        foreign.server_close()


def test_hooks_run_without_a_shell():
    """Hook phải gọi thẳng Python (có args): trên Windows không có Git Bash, hook dạng shell lỗi có thể chặn tool."""
    with open(os.path.join(PROJECT_DIR, ".claude", "settings.json"), encoding="utf-8") as handle:
        settings = json.load(handle)
    hooks = [h for groups in settings["hooks"].values() for g in groups for h in g["hooks"]]
    assert hooks
    for entry in hooks:
        assert entry["command"] == "${CLAUDE_PROJECT_DIR}/.venv/bin/python"
        assert os.path.isfile(entry["args"][-1].replace("${CLAUDE_PROJECT_DIR}", PROJECT_DIR))


def test_main_never_fails_on_bad_input(monkeypatch, capsys):
    monkeypatch.setattr(sys, "stdin", io.StringIO("không phải json"))

    assert hook.main() == 0
    assert "bỏ qua sự kiện" in capsys.readouterr().err


# ---- server ----

def _write_session(events_dir, session_id, records, mtime):
    path = events_dir / (session_id + ".jsonl")
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
    os.utime(path, (mtime, mtime))


REVIEW_EVENT = {"event": "SubagentStart", "agent_type": "legal-advisor"}
KB_CHECK = {"event": "PreToolUse", "agent_type": "main", "tool_name": "Skill", "target": "kb-indexer"}


def test_list_sessions_shows_only_reviews_newest_first(tmp_path):
    _write_session(tmp_path, "old", [{"event": "UserPromptSubmit", "prompt": "dự án A"}, REVIEW_EVENT], 100)
    _write_session(tmp_path, "new", [{"event": "SessionStart"}, {"event": "UserPromptSubmit", "prompt": "dự án B"}, KB_CHECK], 200)
    _write_session(tmp_path, "chat", [{"event": "UserPromptSubmit", "prompt": "legal-advisor là ai?"}, {"event": "Stop", "agent_type": "main"}], 300)

    sessions = server.list_sessions(str(tmp_path))

    assert [s["id"] for s in sessions] == ["new", "old"]
    assert sessions[0]["first_prompt"] == "dự án B"


def test_resolve_session_path_rejects_traversal_and_resolves_latest(tmp_path):
    _write_session(tmp_path, "a", [REVIEW_EVENT], 100)
    _write_session(tmp_path, "b", [REVIEW_EVENT], 200)

    assert server.resolve_session_path("latest", str(tmp_path)).endswith("b.jsonl")
    assert server.resolve_session_path("a", str(tmp_path)).endswith("a.jsonl")
    assert server.resolve_session_path("../a", str(tmp_path)) is None
    assert server.resolve_session_path("missing", str(tmp_path)) is None
    assert server.list_sessions(str(tmp_path / "nope")) == []


def test_enrich_adds_findings_and_verdict_only_when_report_present():
    enriched = server.enrich({"event": "SubagentStop", "report": LEGAL_REPORT + "\nPhán quyết: NO-GO"})

    assert [f["id"] for f in enriched["findings"]] == ["L-01", "L-02"]
    assert enriched["verdict"] == "NO-GO"
    assert "findings" not in server.enrich({"event": "PreToolUse"})


def test_stream_returns_404_for_rejected_session_id():
    import threading
    import urllib.error
    import urllib.request

    httpd = server.ThreadingHTTPServer(("127.0.0.1", 0), server.DashboardHandler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        url = "http://127.0.0.1:%d/api/stream?session=..%%2Fsecret" % httpd.server_address[1]
        with pytest.raises(urllib.error.HTTPError) as error:
            urllib.request.urlopen(url, timeout=5)
        assert error.value.code == 404
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_resolve_static_path_serves_flat_files_only(tmp_path):
    (tmp_path / "live-common.js").write_text("export {}", encoding="utf-8")

    assert server.resolve_static_path("live-common.js", str(tmp_path)).endswith("live-common.js")
    assert server.resolve_static_path("missing.js", str(tmp_path)) is None
    assert server.resolve_static_path("../server.py", str(tmp_path)) is None
    assert server.resolve_static_path("sub/x.js", str(tmp_path)) is None
    assert server.resolve_static_path("secret.py", str(tmp_path)) is None


def test_page_and_its_script_load_over_http():
    import threading
    import urllib.error
    import urllib.request

    httpd = server.ThreadingHTTPServer(("127.0.0.1", 0), server.DashboardHandler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:%d" % httpd.server_address[1]
    try:
        for url, filename in (("/", server.INDEX_HTML), ("/static/live-common.js", os.path.join(server.STATIC_DIR, "live-common.js")),
                              ("/static/3d.html", os.path.join(server.STATIC_DIR, "3d.html"))):
            with urllib.request.urlopen(base + url, timeout=5) as response, open(filename, "rb") as handle:
                assert response.read() == handle.read(), url
        with pytest.raises(urllib.error.HTTPError):
            urllib.request.urlopen(base + "/3d", timeout=5)
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_static_pages_exist_for_every_route():
    for path in (server.INDEX_HTML, os.path.join(server.STATIC_DIR, "live-common.js")):
        assert os.path.isfile(path), path


def test_every_local_module_imported_by_pages_is_servable():
    import re as regex
    imported = set()
    for name in os.listdir(server.STATIC_DIR):
        with open(os.path.join(server.STATIC_DIR, name), encoding="utf-8") as handle:
            imported.update(regex.findall(r'["\']/static/([A-Za-z0-9_-]+\.js)["\']', handle.read()))

    assert imported == {"live-common.js", "room-3d.js", "office-props.js", "three-module.js", "three-core.js"}
    for name in imported:
        assert server.resolve_static_path(name) is not None, name


def test_main_skips_internal_agent_events_without_agent_type(tmp_path, monkeypatch):
    monkeypatch.setenv("CLAUDE_PROJECT_DIR", str(tmp_path))
    monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps(
        {"hook_event_name": "SubagentStop", "session_id": "abc", "agent_id": "ab32", "agent_type": "",
         "last_assistant_message": "câu trả lời của main"})))

    assert hook.main() == 0
    assert not (tmp_path / "ket_qua" / "_nhat_ky" / "abc.jsonl").exists()


def test_internal_agent_detection_keeps_main_and_named_subagents():
    assert hook.is_internal_agent_event({"agent_id": "x", "agent_type": ""})
    assert not hook.is_internal_agent_event({"agent_id": "x", "agent_type": "legal-advisor"})
    assert not hook.is_internal_agent_event({"hook_event_name": "PreToolUse"})


def test_demo_session_produces_findings_and_verdict_through_real_parser(tmp_path):
    import demo_session

    path = tmp_path / "demo-test.jsonl"
    demo_session.write_demo(str(path), delay=0)

    records = [server.enrich(json.loads(line)) for line in path.read_text(encoding="utf-8").splitlines()]
    finding_ids = {f["id"] for r in records for f in r.get("findings", [])}
    assert finding_ids == {"L-01", "L-02", "C-01", "F-01", "F-02", "P-01"}
    assert any(r.get("verdict") == "NO-GO" for r in records)
    assert [r["target"] for r in records if r["event"] == "PreToolUse" and r["tool_name"] == "Agent"] == [
        "legal-advisor", "construction-qc", "finance-cfo", "project-director", "excel-assistant"]
    assert all("DEMO" in r["report"] for r in records if r.get("report"))


def test_demo_findings_carry_worst_case_and_evidence(tmp_path):
    import demo_session

    path = tmp_path / "demo-detail.jsonl"
    demo_session.write_demo(str(path), delay=0)

    findings = [f for line in path.read_text(encoding="utf-8").splitlines()
                for f in server.enrich(json.loads(line)).get("findings", [])]
    assert findings and all(f.get("worst_case") and f.get("evidence") for f in findings)


# ---- token_report ----

def _write_transcript(path, messages):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        for message_id, usage in messages:
            handle.write(json.dumps({"type": "assistant", "message": {"id": message_id, "model": "m", "usage": usage}}) + "\n")


def test_token_report_dedupes_by_message_id_and_splits_per_agent(tmp_path):
    import token_report

    usage = {"input_tokens": 1, "cache_creation_input_tokens": 10, "cache_read_input_tokens": 100, "output_tokens": 5}
    main = tmp_path / "projects" / "p" / "sid.jsonl"
    _write_transcript(main, [("m1", usage), ("m1", usage), ("m2", usage)])  # m1 ghi 2 dòng: chỉ tính 1 lần
    legal = tmp_path / "projects" / "p" / "sid" / "subagents" / "agent-a1.jsonl"
    _write_transcript(legal, [("s1", usage)])
    (legal.parent / "agent-a1.meta.json").write_text(json.dumps({"agentType": "legal-advisor"}), encoding="utf-8")
    rerun = legal.parent / "agent-a2.jsonl"
    _write_transcript(rerun, [("s2", usage)])
    (legal.parent / "agent-a2.meta.json").write_text(json.dumps({"agentType": "legal-advisor"}), encoding="utf-8")

    assert token_report.find_main_transcript("sid", [str(tmp_path)]) == str(main)
    report = token_report.session_report(str(main))

    assert report["main"]["messages"] == 2
    assert report["main"]["cache_read_input_tokens"] == 200
    assert report["legal-advisor"]["runs"] == 2
    assert report["legal-advisor"]["output_tokens"] == 10
    text = token_report.format_report("sid", report)
    assert "legal-advisor x2" in text and "TỔNG" in text


def test_latest_session_skips_demo_logs(tmp_path):
    import token_report

    (tmp_path / "real.jsonl").write_text("", encoding="utf-8")
    os.utime(tmp_path / "real.jsonl", (100, 100))
    (tmp_path / "demo-x.jsonl").write_text("", encoding="utf-8")
    assert token_report.latest_session_id(str(tmp_path)) == "real"

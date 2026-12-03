"""Phát một phiên MẪU đủ pipeline [0]-[5] vào outputs/_events/ để xem dashboard mà không chạy thẩm định thật.

Chạy:  python3 dashboard/demo_session.py [--delay 0.8]
Dữ liệu là GIẢ, gắn nhãn [DEMO]. File tên demo-*.jsonl đã được gitignore, không lẫn vào kết quả thật.
Chỉ dùng stdlib (Python 3.9).
"""
import argparse
import json
import os
import sys
import time

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVENTS_DIR = os.path.join(PROJECT_DIR, "outputs", "_events")
DEFAULT_DELAY_S = 0.8

PARALLEL_TEAM = [
    ("legal-advisor", "Thẩm định pháp lý", [("L-01", "Pháp lý", "Chưa nộp đủ tiền sử dụng đất", 4, 5, 120000000000),
                                             ("L-02", "Pháp lý", "Thế chấp chưa giải chấp", 3, 4, 40000000000)]),
    ("construction-qc", "Thẩm định kỹ thuật", [("C-01", "Kỹ thuật", "Thiếu hồ sơ hoàn công móng", 4, 4, 25000000000)]),
    ("finance-cfo", "Thẩm định tài chính", [("F-01", "Tài chính", "Nợ nhà thầu chưa ghi sổ", 3, 3, 15000000000),
                                             ("F-02", "Tài chính", "Giá mua cao hơn NAV", 2, 2, 0)]),
]
DIRECTOR_FINDINGS = [("P-01", "Triển khai", "Không có Giám đốc dự án có kinh nghiệm", 5, 4, 0)]
# Kịch bản xấu nhất & bằng chứng mẫu, để panel hiện đúng hình dạng báo cáo thật
DEMO_DETAILS = {
    "L-01": ("Nhà nước thu hồi đất, mất toàn bộ tiền đã trả cho Bên bán", "KHÔNG CÓ TÀI LIỆU"),
    "L-02": ("Ngân hàng xử lý tài sản thế chấp trước khi chuyển nhượng xong", "project_data/01_ho_so/tai_lieu_0.pdf tr.2"),
    "C-01": ("Phải khoan khảo sát và gia cố móng, chậm 9 tháng", "project_data/02_ho_so/tai_lieu_1.pdf tr.5"),
    "F-01": ("Nhà thầu cũ khởi kiện đòi nợ, phong toả công trường", "KHÔNG CÓ TÀI LIỆU"),
    "F-02": ("Trả giá cao hơn giá trị tài sản ròng", "project_data/03_ho_so/tai_lieu_2.pdf tr.1"),
    "P-01": ("Dự án đình trệ vì không ai điều phối thi công và pháp lý song song", "Câu trả lời của User ở Cổng thông tin"),
}


def report(title, findings, extra=""):
    blocks = "".join(
        '- id: %s\n  domain: %s\n  title: "%s"\n  likelihood: %d\n  impact: %d\n  financial_exposure_vnd: %d\n'
        '  worst_case: "%s"\n  evidence: "%s"\n' % (f + DEMO_DETAILS[f[0]])
        for f in findings)
    return "## %s [DEMO · DỮ LIỆU MẪU]\n```yaml\n%s```\n%s" % (title, blocks, extra)


def demo_events():
    """Chuỗi sự kiện theo đúng hình dạng hook agent_events.py ghi ra."""
    yield {"event": "SessionStart", "source": "startup"}
    yield {"event": "UserPromptSubmit", "prompt": "[DEMO] Thẩm định dự án mẫu, chạy với giả định rủi ro cao nhất"}
    yield {"event": "PreToolUse", "tool_name": "Skill", "tool_use_id": "k1", "target": "kb-indexer"}
    yield {"event": "PostToolUse", "tool_name": "Skill", "tool_use_id": "k1", "target": "kb-indexer", "duration_ms": 800}
    yield {"event": "PreToolUse", "tool_name": "Bash", "tool_use_id": "k2", "description": "Kiểm kê Data Room",
           "target": ".venv/bin/python .claude/skills/kb-indexer/inventory.py"}
    yield {"event": "PostToolUse", "tool_name": "Bash", "tool_use_id": "k2", "duration_ms": 1400}
    for i, (agent, description, _) in enumerate(PARALLEL_TEAM):
        yield {"event": "PreToolUse", "tool_name": "Agent", "tool_use_id": "a%d" % i, "target": agent,
               "description": description, "prompt": "Vấn đề: dự án mẫu. clarification_status=worst_case_ordered"}
        yield {"event": "SubagentStart", "agent_type": agent, "agent_id": "id-" + agent}
    for step in range(3):
        for agent, _, _ in PARALLEL_TEAM:
            tool_id = "%s-r%d" % (agent, step)
            yield {"event": "PreToolUse", "agent_type": agent, "agent_id": "id-" + agent, "tool_name": "Read",
                   "tool_use_id": tool_id, "target": "project_data/0%d_ho_so/tai_lieu_%d.pdf" % (step + 1, step)}
            yield {"event": "PostToolUse", "agent_type": agent, "agent_id": "id-" + agent, "tool_name": "Read",
                   "tool_use_id": tool_id, "duration_ms": 300 + step * 100}
    # Luật sư & CFO tra cứu văn bản trên mạng (nguồn tra cứu nền ghi trong CLAUDE.md)
    for agent, url in (("legal-advisor", "https://qlda.gxd.vn/van-ban/dau-tu-xay-dung.html"),
                       ("legal-advisor", "https://vbpl.vn"), ("finance-cfo", "https://thuvienphapluat.vn")):
        yield {"event": "PreToolUse", "agent_type": agent, "agent_id": "id-" + agent, "tool_name": "WebFetch",
               "tool_use_id": "w-%s-%s" % (agent, url[-8:]), "target": url}
        yield {"event": "PostToolUse", "agent_type": agent, "agent_id": "id-" + agent, "tool_name": "WebFetch",
               "tool_use_id": "w-%s-%s" % (agent, url[-8:]), "duration_ms": 1200}
    for agent, description, findings in PARALLEL_TEAM:
        yield {"event": "SubagentStop", "agent_type": agent, "agent_id": "id-" + agent, "report": report(description, findings)}
    yield {"event": "PreToolUse", "tool_name": "Agent", "tool_use_id": "d1", "target": "project-director",
           "description": "Phản biện chéo & phán quyết", "prompt": "3 báo cáo nguyên văn ..."}
    yield {"event": "SubagentStart", "agent_type": "project-director", "agent_id": "id-pd"}
    yield {"event": "PreToolUse", "agent_type": "project-director", "agent_id": "id-pd", "tool_name": "Grep",
           "tool_use_id": "pd1", "target": "tiền sử dụng đất"}
    yield {"event": "PostToolUse", "agent_type": "project-director", "agent_id": "id-pd", "tool_name": "Grep",
           "tool_use_id": "pd1", "duration_ms": 120}
    yield {"event": "SubagentStop", "agent_type": "project-director", "agent_id": "id-pd",
           "report": report("PHÁN QUYẾT HỘI ĐỒNG", DIRECTOR_FINDINGS, "### 1. Phán quyết: NO-GO — mức tin cậy Trung bình")}
    yield {"event": "PreToolUse", "tool_name": "Agent", "tool_use_id": "e1", "target": "excel-assistant",
           "description": "Xuất Excel", "prompt": "Chuẩn hoá JSON và xuất .xlsx"}
    yield {"event": "SubagentStart", "agent_type": "excel-assistant", "agent_id": "id-ex"}
    yield {"event": "PreToolUse", "agent_type": "excel-assistant", "agent_id": "id-ex", "tool_name": "Bash",
           "tool_use_id": "ex1", "target": ".venv/bin/python .claude/skills/export-dd-excel/generate_report.py ..."}
    yield {"event": "PostToolUse", "agent_type": "excel-assistant", "agent_id": "id-ex", "tool_name": "Bash",
           "tool_use_id": "ex1", "duration_ms": 2100}
    yield {"event": "SubagentStop", "agent_type": "excel-assistant", "agent_id": "id-ex", "report": "file_xlsx: outputs/DD_demo.xlsx [DEMO]"}
    yield {"event": "PreToolUse", "tool_name": "Bash", "tool_use_id": "g1", "target": "git push -u origin HEAD", "description": "Push kết quả [DEMO]"}
    yield {"event": "PostToolUse", "tool_name": "Bash", "tool_use_id": "g1", "target": "git push -u origin HEAD", "duration_ms": 900}
    yield {"event": "Stop", "message": "[DEMO] Phán quyết NO-GO"}


def write_demo(path, delay):
    session_id = os.path.basename(path)[: -len(".jsonl")]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    for event in demo_events():
        record = {"ts": time.time(), "session_id": session_id, "agent_id": None, "agent_type": "main", **event}
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
        time.sleep(delay)


def main():
    parser = argparse.ArgumentParser(description="Phát phiên mẫu cho dashboard")
    parser.add_argument("--delay", type=float, default=DEFAULT_DELAY_S, help="giây giữa 2 sự kiện")
    args = parser.parse_args()
    path = os.path.join(EVENTS_DIR, "demo-%s.jsonl" % time.strftime("%Y%m%d-%H%M%S"))
    print("Đang phát phiên mẫu vào %s (mở dashboard để xem)..." % os.path.relpath(path, PROJECT_DIR))
    write_demo(path, args.delay)
    print("Xong.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

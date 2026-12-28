"""Phát một phiên MẪU đủ pipeline [0]-[5] vào ket_qua/_nhat_ky/ để xem dashboard mà không chạy thẩm định thật.

Chạy:  .venv/bin/python dashboard/demo_session.py [--delay 0.8]
Dữ liệu là GIẢ, gắn nhãn [DEMO]. File tên demo-*.jsonl đã được gitignore, không lẫn vào kết quả thật.
Chỉ dùng stdlib (Python 3.9).
"""
import argparse
import json
import os
import sys
import time

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVENTS_DIR = os.path.join(PROJECT_DIR, "ket_qua", "_nhat_ky")
DEFAULT_DELAY_S = 0.8

PARALLEL_TEAM = [
    ("legal-advisor", "Thẩm định pháp lý", [("L-01", "Pháp lý", "Chưa nộp đủ tiền sử dụng đất", 4, 5, 120000000000),
                                             ("L-02", "Pháp lý", "Thế chấp chưa giải chấp", 3, 4, 40000000000)]),
    ("construction-qc", "Thẩm định kỹ thuật", [("C-01", "Kỹ thuật", "Thiếu hồ sơ hoàn công móng", 4, 4, 25000000000)]),
    ("finance-cfo", "Thẩm định tài chính", [("F-01", "Tài chính", "Nợ nhà thầu chưa ghi sổ", 3, 3, 15000000000),
                                             ("F-02", "Tài chính", "Giá mua cao hơn giá trị thật", 2, 2, 0)]),
]
DIRECTOR_FINDINGS = [("P-01", "Triển khai", "Không có Giám đốc dự án có kinh nghiệm", 5, 4, 0)]
# Kịch bản xấu nhất & bằng chứng mẫu, để panel hiện đúng hình dạng báo cáo thật
DEMO_DETAILS = {
    "L-01": ("Nhà nước thu hồi đất, mất toàn bộ tiền đã trả cho Bên bán", "KHÔNG CÓ TÀI LIỆU"),
    "L-02": ("Ngân hàng xử lý tài sản thế chấp trước khi chuyển nhượng xong", "“Tài sản bảo đảm: toàn bộ quyền sử dụng đất của dự án” (ho_so_du_an/du-an-mau/1_phap_ly/hop-dong-the-chap.pdf, tr. 2)"),
    "C-01": ("Phải khoan khảo sát và gia cố móng, chậm 9 tháng", "“Chưa có kết quả thí nghiệm cọc khu B” (ho_so_du_an/du-an-mau/2_ky_thuat/bien-ban-hien-trang.pdf, tr. 5)"),
    "F-01": ("Nhà thầu cũ khởi kiện đòi nợ, phong toả công trường", "KHÔNG CÓ TÀI LIỆU"),
    "F-02": ("Trả giá cao hơn giá trị tài sản ròng", "ho_so_du_an/du-an-mau/3_tai_chinh/bao-cao-tai-chinh.pdf, tr. 1"),
    "P-01": ("Dự án đình trệ vì không ai điều phối thi công và pháp lý song song", "Câu trả lời của User ở Cổng thông tin"),
}


DEMO_FILES = ("ho_so_du_an/du-an-mau/1_phap_ly/hop-dong-the-chap.pdf", "ho_so_du_an/du-an-mau/2_ky_thuat/bien-ban-hien-trang.pdf",
              "ho_so_du_an/du-an-mau/3_tai_chinh/bao-cao-tai-chinh.pdf")
# (căn cứ luật, việc cần làm, bảo vệ trong hợp đồng). Câu trích luật là nguyên văn thật trong kho luật.
NO_LAW = "KHO CHƯA CÓ [CẦN XÁC MINH]"
DEMO_ACTIONS = {
    "L-01": ("“Người sử dụng đất không thực hiện nghĩa vụ tài chính với Nhà nước.” (44/VBHN-VPQH, Điều 81 khoản 6)",
             "Đòi thông báo nộp tiền và chứng từ đã nộp; đối chiếu trực tiếp với cơ quan thuế", "Bên bán nộp đủ trước khi ký; giữ lại 30% giá tới khi có xác nhận"),
    "L-02": ("“Trường hợp dự án đang thế chấp để bảo đảm cho việc thực hiện nghĩa vụ theo quy định của pháp luật thì phải thực hiện giải chấp” (06/VBHN-VPQH, Điều 40 khoản 1)",
             "Lấy xác nhận dư nợ và điều kiện giải chấp từ ngân hàng", "Trả thẳng vào tài khoản giải chấp, không trả cho Bên bán"),
    "C-01": (NO_LAW, "Thuê đơn vị kiểm định độc lập khoan và thí nghiệm lại cọc", "Giảm giá theo chi phí gia cố thực tế"),
    "F-01": (NO_LAW, "Gửi thư đối chiếu công nợ tới từng nhà thầu", "Bên bán bồi hoàn mọi khoản nợ phát sinh trước ngày bàn giao"),
    "F-02": (NO_LAW, "Thuê thẩm định giá độc lập", "Cơ chế điều chỉnh giá sau kiểm toán"),
    "P-01": (NO_LAW, "Tuyển Giám đốc dự án hoặc thuê tư vấn quản lý trước khi ký", "Bên bán hỗ trợ chuyển giao tối thiểu 12 tháng"),
}


def report(title, findings, extra=""):
    blocks = "".join(
        '- id: %s\n  domain: %s\n  title: "%s"\n  likelihood: %d\n  impact: %d\n  financial_exposure_vnd: %d\n'
        '  worst_case: "%s"\n  evidence: "%s"\n  legal_basis: "%s"\n  mitigation: "%s"\n  deal_protection: "%s"\n'
        % (f + DEMO_DETAILS[f[0]] + DEMO_ACTIONS[f[0]])
        for f in findings)
    return "## %s [DEMO · DỮ LIỆU MẪU]\n```yaml\n%s```\n%s" % (title, blocks, extra)


def demo_events():
    """Chuỗi sự kiện theo đúng hình dạng hook agent_events.py ghi ra."""
    yield {"event": "SessionStart", "source": "startup"}
    yield {"event": "UserPromptSubmit", "prompt": "[DEMO] Thẩm định dự án mẫu (dữ liệu giả), chạy với giả định rủi ro cao nhất"}
    yield {"event": "PreToolUse", "tool_name": "Skill", "tool_use_id": "k1", "target": "kb-indexer"}
    yield {"event": "PostToolUse", "tool_name": "Skill", "tool_use_id": "k1", "target": "kb-indexer", "duration_ms": 800}
    yield {"event": "PreToolUse", "tool_name": "Bash", "tool_use_id": "k2", "description": "Kiểm kê Data Room",
           "target": ".venv/bin/python cong_cu/kiem_ke.py"}
    yield {"event": "PostToolUse", "tool_name": "Bash", "tool_use_id": "k2", "duration_ms": 1400}
    for i, (agent, description, _) in enumerate(PARALLEL_TEAM):
        yield {"event": "PreToolUse", "tool_name": "Agent", "tool_use_id": "a%d" % i, "target": agent,
               "description": description, "prompt": "Vấn đề: dự án mẫu. clarification_status=worst_case_ordered"}
        yield {"event": "SubagentStart", "agent_type": agent, "agent_id": "id-" + agent}
    for step in range(3):
        for agent, _, _ in PARALLEL_TEAM:
            tool_id = "%s-r%d" % (agent, step)
            yield {"event": "PreToolUse", "agent_type": agent, "agent_id": "id-" + agent, "tool_name": "Read",
                   "tool_use_id": tool_id, "target": DEMO_FILES[step]}
            yield {"event": "PostToolUse", "agent_type": agent, "agent_id": "id-" + agent, "tool_name": "Read",
                   "tool_use_id": tool_id, "duration_ms": 300 + step * 100}
    # Luật sư & Tài chính tra kho luật trong máy
    for agent, number in (("legal-advisor", "44/VBHN-VPQH 81"), ("legal-advisor", "06/VBHN-VPQH 40"), ("finance-cfo", "103/2024/NĐ-CP 50")):
        tool_id = "w-%s-%s" % (agent, number[:2])
        yield {"event": "PreToolUse", "agent_type": agent, "agent_id": "id-" + agent, "tool_name": "Bash", "tool_use_id": tool_id,
               "description": "Đọc nguyên văn Điều luật", "target": ".venv/bin/python cong_cu/kho.py doc " + number}
        yield {"event": "PostToolUse", "agent_type": agent, "agent_id": "id-" + agent, "tool_name": "Bash",
               "tool_use_id": tool_id, "duration_ms": 200}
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
    yield {"event": "SubagentStop", "agent_type": "excel-assistant", "agent_id": "id-ex", "report": "file_xlsx: ket_qua/_mau/bao_cao_mau.xlsx [DEMO]"}
    yield {"event": "PreToolUse", "tool_name": "Bash", "tool_use_id": "g1", "target": ".venv/bin/python cong_cu/kho.py kiem 01_legal.md", "description": "Kiểm trích dẫn"}
    yield {"event": "PostToolUse", "tool_name": "Bash", "tool_use_id": "g1", "duration_ms": 900}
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
    for stream in (sys.stdout, sys.stderr):  # Windows mặc định không in được tiếng Việt khi chuyển hướng
        stream.reconfigure(encoding="utf-8")
    sys.exit(main())

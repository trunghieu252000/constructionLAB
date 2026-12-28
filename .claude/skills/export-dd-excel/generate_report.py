#!/usr/bin/env python3
"""Xuất báo cáo thẩm định M&A BĐS (Due Diligence) từ JSON ra file Excel.

Cách dùng:
    .venv/bin/python .claude/skills/export-dd-excel/generate_report.py <input.json> <output.xlsx>

Schema JSON: xem SKILL.md cùng thư mục. Script từ chối xuất khi JSON sai schema
hoặc khi chưa qua Cổng thông tin (meta.clarification_status).
"""
import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.worksheet import Worksheet

from expert_review import build_review_sheet, has_expert_input

# ---------------------------------------------------------------- constants
SCORE_CRITICAL = 15
SCORE_HIGH = 8
SCORE_MEDIUM = 4
SCALE_MIN, SCALE_MAX = 1, 5

LEVEL_CRITICAL = "NGHIÊM TRỌNG"
LEVEL_HIGH = "CAO"
LEVEL_MEDIUM = "TRUNG BÌNH"
LEVEL_LOW = "THẤP"
LEVELS = (LEVEL_CRITICAL, LEVEL_HIGH, LEVEL_MEDIUM, LEVEL_LOW)

VALID_DOMAINS = ("Pháp lý", "Kỹ thuật", "Tài chính", "Triển khai")
VALID_DECISIONS = ("NO-GO", "CONDITIONAL GO", "GO")
# Mã nội bộ -> chữ hiện cho người đọc (cùng chữ với dashboard). Không để lộ mã GO/NO-GO trong báo cáo.
DECISION_LABELS = {"NO-GO": "KHÔNG NÊN MUA", "CONDITIONAL GO": "CHỈ MUA NẾU ĐÁP ỨNG ĐIỀU KIỆN", "GO": "TIẾN HÀNH MUA"}
AGENT_LABELS = {"legal-advisor": "Pháp chế", "construction-qc": "Kỹ sư xây dựng", "finance-cfo": "Tài chính",
                "project-director": "Giám đốc dự án", "excel-assistant": "Trợ lý"}
VALID_CONFIDENCE = ("Thấp", "Trung bình", "Cao")
VALID_CLARIFICATION = ("clarified", "worst_case_ordered")
VALID_PRIORITIES = ("Cao", "Trung bình", "Thấp")
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")

SHEET_SUMMARY = "1. Tổng quan"
SHEET_RISKS = "2. Ma trận rủi ro"
SHEET_HEATMAP = "3. Bản đồ nhiệt"
SHEET_BREAKERS = "4. Điểm chặn giao dịch"
SHEET_ASSUMPTIONS = "5. Phản biện giả định"
SHEET_PRICE = "6. Điều chỉnh giá"
SHEET_REQUESTS = "7. Yêu cầu tài liệu"
SHEET_SOURCES = "8. Nguồn tham chiếu"

RISK_COLUMNS: Tuple[Tuple[str, str, int], ...] = (
    # (json key | computed marker, header, width)
    ("id", "ID", 8),
    ("domain", "Lĩnh vực", 12),
    ("title", "Rủi ro", 32),
    ("description", "Mô tả", 50),
    ("evidence", "Bằng chứng / Nguồn", 32),
    ("legal_basis", "Căn cứ pháp lý", 30),
    ("likelihood", "Khả năng (1-5)", 10),
    ("impact", "Tác động (1-5)", 10),
    ("=score", "Điểm", 8),
    ("=level", "Mức độ", 15),
    ("worst_case", "Kịch bản xấu nhất", 45),
    ("financial_exposure_vnd", "Thiệt hại tối đa (VNĐ)", 20),
    ("mitigation", "Xác minh / Giảm thiểu", 45),
    ("deal_protection", "Bảo vệ trong hợp đồng", 40),
    ("owner", "Phụ trách", 16),
    ("status", "Trạng thái", 12),
)
COL_LIKELIHOOD = get_column_letter(7)
COL_IMPACT = get_column_letter(8)
COL_SCORE = get_column_letter(9)
COL_LEVEL = get_column_letter(10)
COL_EXPOSURE = get_column_letter(12)

VND_FORMAT = "#,##0"
FILL_HEADER = PatternFill("solid", fgColor="1F3864")
FILL_BY_LEVEL = {
    LEVEL_CRITICAL: PatternFill("solid", fgColor="C00000"),
    LEVEL_HIGH: PatternFill("solid", fgColor="F4B183"),
    LEVEL_MEDIUM: PatternFill("solid", fgColor="FFE699"),
    LEVEL_LOW: PatternFill("solid", fgColor="C6E0B4"),
}
FILL_BY_DECISION = {
    "NO-GO": PatternFill("solid", fgColor="C00000"),
    "CONDITIONAL GO": PatternFill("solid", fgColor="F4B183"),
    "GO": PatternFill("solid", fgColor="A9D08E"),
}
FONT_HEADER = Font(bold=True, color="FFFFFF")
FONT_TITLE = Font(bold=True, size=16, color="1F3864")
FONT_BOLD = Font(bold=True)
WRAP_TOP = Alignment(wrap_text=True, vertical="top")
THIN_BORDER = Border(*(Side(style="thin", color="BFBFBF"),) * 4)


class ReportValidationError(ValueError):
    """JSON đầu vào không đúng schema."""

    def __init__(self, errors: Sequence[str]):
        self.errors = list(errors)
        super().__init__("JSON không hợp lệ:\n- " + "\n- ".join(self.errors))


# ---------------------------------------------------------------- domain logic
def risk_score(likelihood: int, impact: int) -> int:
    return likelihood * impact


def severity_level(score: int) -> str:
    if score >= SCORE_CRITICAL:
        return LEVEL_CRITICAL
    if score >= SCORE_HIGH:
        return LEVEL_HIGH
    if score >= SCORE_MEDIUM:
        return LEVEL_MEDIUM
    return LEVEL_LOW


def level_formula(score_cell: str) -> str:
    return (
        f'=IF({score_cell}>={SCORE_CRITICAL},"{LEVEL_CRITICAL}",'
        f'IF({score_cell}>={SCORE_HIGH},"{LEVEL_HIGH}",'
        f'IF({score_cell}>={SCORE_MEDIUM},"{LEVEL_MEDIUM}","{LEVEL_LOW}")))'
    )


def sort_risks(risks: Sequence[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Trả về danh sách MỚI, sắp xếp theo điểm giảm dần rồi phơi nhiễm giảm dần."""
    return sorted(
        risks,
        key=lambda r: (
            -risk_score(r["likelihood"], r["impact"]),
            -r.get("financial_exposure_vnd", 0),
            r["id"],
        ),
    )


# ---------------------------------------------------------------- validation
def _require(obj: Any, keys: Sequence[str], where: str) -> List[str]:
    if not isinstance(obj, dict):
        return [f"{where}: phải là object"]
    return [
        f"{where}.{k}: bắt buộc, không được rỗng"
        for k in keys
        if obj.get(k) in (None, "", [])
    ]


def _check_enum(value: Any, allowed: Sequence[str], where: str) -> List[str]:
    if value is None or value in allowed:
        return []
    return [f"{where}: '{value}' không hợp lệ, chỉ nhận {list(allowed)}"]


def _check_list(data: Dict[str, Any], key: str, item_keys: Sequence[str]) -> List[str]:
    items = data.get(key, [])
    if not isinstance(items, list):
        return [f"{key}: phải là list"]
    errors: List[str] = []
    for i, item in enumerate(items):
        errors.extend(_require(item, item_keys, f"{key}[{i}]"))
    return errors


def _check_int(value: Any, where: str, lo: Optional[int] = None, hi: Optional[int] = None) -> List[str]:
    if value is None:
        return []
    if isinstance(value, bool) or not isinstance(value, int):
        return [f"{where}: phải là số nguyên"]
    if (lo is not None and value < lo) or (hi is not None and value > hi):
        return [f"{where}: {value} nằm ngoài khoảng [{lo}, {hi}]"]
    return []


def _validate_meta_verdict(data: Dict[str, Any]) -> List[str]:
    meta, verdict = data.get("meta", {}), data.get("verdict", {})
    errors = _require(meta, ("project_name", "issue", "report_date", "clarification_status"), "meta")
    errors += _require(verdict, ("decision", "confidence", "summary"), "verdict")
    if not isinstance(meta, dict) or not isinstance(verdict, dict):
        return errors
    if meta.get("report_date") and not DATE_PATTERN.match(str(meta["report_date"])):
        errors.append("meta.report_date: phải có dạng YYYY-MM-DD")
    errors += _check_enum(meta.get("clarification_status"), VALID_CLARIFICATION, "meta.clarification_status")
    errors += _check_int(meta.get("asking_price_vnd"), "meta.asking_price_vnd", lo=0)
    errors += _check_enum(verdict.get("decision"), VALID_DECISIONS, "verdict.decision")
    errors += _check_enum(verdict.get("confidence"), VALID_CONFIDENCE, "verdict.confidence")
    return errors


def _validate_risks(risks: Any) -> List[str]:
    if not isinstance(risks, list) or not risks:
        return ["risks: phải là list và có ít nhất 1 rủi ro"]
    required = ("id", "domain", "title", "description", "evidence", "likelihood", "impact", "worst_case", "mitigation")
    errors: List[str] = []
    seen_ids = set()
    for i, risk in enumerate(risks):
        where = f"risks[{i}]"
        errors += _require(risk, required, where)
        if not isinstance(risk, dict):
            continue
        errors += _check_enum(risk.get("domain"), VALID_DOMAINS, f"{where}.domain")
        errors += _check_int(risk.get("likelihood"), f"{where}.likelihood", SCALE_MIN, SCALE_MAX)
        errors += _check_int(risk.get("impact"), f"{where}.impact", SCALE_MIN, SCALE_MAX)
        errors += _check_int(risk.get("financial_exposure_vnd"), f"{where}.financial_exposure_vnd", lo=0)
        if risk.get("id") in seen_ids:
            errors.append(f"{where}.id: trùng mã '{risk['id']}'")
        seen_ids.add(risk.get("id"))
    return errors


def validate(data: Any) -> None:
    """Raise ReportValidationError liệt kê TẤT CẢ lỗi tìm thấy."""
    if not isinstance(data, dict):
        raise ReportValidationError(["Gốc JSON phải là object"])
    errors = _validate_meta_verdict(data) + _validate_risks(data.get("risks"))
    errors += _check_list(data, "deal_breakers", ("item", "reason", "condition_to_clear"))
    errors += _check_list(data, "assumptions_challenged", ("assumption", "challenge", "worst_case"))
    errors += _check_list(data, "price_adjustments", ("item", "amount_vnd", "basis"))
    errors += _check_list(data, "data_requests", ("document", "reason", "priority"))
    errors += _check_list(data, "sources", ("ref", "location"))
    for i, adj in enumerate(data.get("price_adjustments", []) or []):
        if isinstance(adj, dict):
            errors += _check_int(adj.get("amount_vnd"), f"price_adjustments[{i}].amount_vnd")
    for i, req in enumerate(data.get("data_requests", []) or []):
        if isinstance(req, dict):
            errors += _check_enum(req.get("priority"), VALID_PRIORITIES, f"data_requests[{i}].priority")
    if errors:
        raise ReportValidationError(errors)


# ---------------------------------------------------------------- sheet helpers
def _write_table(ws: Worksheet, start_row: int, columns: Sequence[Tuple[str, int]], rows: Sequence[Sequence[Any]]) -> int:
    """Ghi header + rows; trả về số dòng cuối cùng đã ghi."""
    for col, (header, width) in enumerate(columns, start=1):
        cell = ws.cell(row=start_row, column=col, value=header)
        cell.font, cell.fill, cell.alignment, cell.border = FONT_HEADER, FILL_HEADER, WRAP_TOP, THIN_BORDER
        ws.column_dimensions[get_column_letter(col)].width = width
    for r, values in enumerate(rows, start=start_row + 1):
        for c, value in enumerate(values, start=1):
            cell = ws.cell(row=r, column=c, value=value)
            cell.alignment, cell.border = WRAP_TOP, THIN_BORDER
    ws.freeze_panes = ws.cell(row=start_row + 1, column=1)
    return start_row + len(rows)


def _ref(sheet: str, cell_range: str) -> str:
    return f"'{sheet}'!{cell_range}"


def _risk_row(risk: Dict[str, Any], row: int) -> List[Any]:
    values: List[Any] = []
    for key, _, _ in RISK_COLUMNS:
        if key == "=score":
            values.append(f"={COL_LIKELIHOOD}{row}*{COL_IMPACT}{row}")
        elif key == "=level":
            values.append(level_formula(f"{COL_SCORE}{row}"))
        elif key == "status":
            values.append(risk.get("status", "Mở"))
        elif key == "financial_exposure_vnd":
            values.append(risk.get(key, 0))
        else:
            values.append(risk.get(key, ""))
    return values


def _style_risk_sheet(ws: Worksheet, last_row: int) -> None:
    if last_row < 2:
        return
    for row in range(2, last_row + 1):
        ws[f"{COL_EXPOSURE}{row}"].number_format = VND_FORMAT
    bands = ((SCORE_CRITICAL, 25, LEVEL_CRITICAL), (SCORE_HIGH, SCORE_CRITICAL - 1, LEVEL_HIGH),
             (SCORE_MEDIUM, SCORE_HIGH - 1, LEVEL_MEDIUM), (SCALE_MIN, SCORE_MEDIUM - 1, LEVEL_LOW))
    for lo, hi, level in bands:
        rule = CellIsRule(operator="between", formula=[str(lo), str(hi)], fill=FILL_BY_LEVEL[level])
        ws.conditional_formatting.add(f"{COL_SCORE}2:{COL_SCORE}{last_row}", rule)
        ws.conditional_formatting.add(
            f"{COL_LEVEL}2:{COL_LEVEL}{last_row}",
            CellIsRule(operator="equal", formula=[f'"{level}"'], fill=FILL_BY_LEVEL[level]),
        )
    scale = DataValidation(type="whole", operator="between", formula1=str(SCALE_MIN), formula2=str(SCALE_MAX),
                           showErrorMessage=True, error="Chỉ nhập số nguyên 1–5")
    ws.add_data_validation(scale)
    scale.add(f"{COL_LIKELIHOOD}2:{COL_IMPACT}{last_row}")
    ws.auto_filter.ref = f"A1:{get_column_letter(len(RISK_COLUMNS))}{last_row}"


# ---------------------------------------------------------------- sheets
def build_risk_sheet(wb: Workbook, risks: Sequence[Dict[str, Any]]) -> int:
    ws = wb.create_sheet(SHEET_RISKS)
    ordered = sort_risks(risks)
    rows = [_risk_row(risk, row) for row, risk in enumerate(ordered, start=2)]
    columns = [(header, width) for _, header, width in RISK_COLUMNS]
    last_row = _write_table(ws, 1, columns, rows)
    _style_risk_sheet(ws, last_row)
    return last_row


def build_heatmap_sheet(wb: Workbook, last_risk_row: int) -> None:
    ws = wb.create_sheet(SHEET_HEATMAP)
    ws["A1"] = "Số lượng rủi ro theo Khả năng (hàng) × Tác động (cột)"
    ws["A1"].font = FONT_BOLD
    ws["A2"] = "Khả năng ↓ / Tác động →"
    lik = _ref(SHEET_RISKS, f"${COL_LIKELIHOOD}$2:${COL_LIKELIHOOD}${last_risk_row}")
    imp = _ref(SHEET_RISKS, f"${COL_IMPACT}$2:${COL_IMPACT}${last_risk_row}")
    for impact in range(SCALE_MIN, SCALE_MAX + 1):
        ws.cell(row=2, column=impact + 1, value=impact).font = FONT_BOLD
    for offset, likelihood in enumerate(range(SCALE_MAX, SCALE_MIN - 1, -1)):
        row = 3 + offset
        ws.cell(row=row, column=1, value=likelihood).font = FONT_BOLD
        for impact in range(SCALE_MIN, SCALE_MAX + 1):
            cell = ws.cell(row=row, column=impact + 1, value=f"=COUNTIFS({lik},{likelihood},{imp},{impact})")
            cell.fill = FILL_BY_LEVEL[severity_level(risk_score(likelihood, impact))]
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.border = THIN_BORDER
    ws.column_dimensions["A"].width = 24


def _summary_kpis(last_risk_row: int, n_breakers: int) -> List[Tuple[str, Any, bool]]:
    level_range = _ref(SHEET_RISKS, f"${COL_LEVEL}$2:${COL_LEVEL}${last_risk_row}")
    exposure_range = _ref(SHEET_RISKS, f"${COL_EXPOSURE}$2:${COL_EXPOSURE}${last_risk_row}")
    kpis: List[Tuple[str, Any, bool]] = [
        (f"Số rủi ro {level}", f'=COUNTIF({level_range},"{level}")', False) for level in LEVELS
    ]
    kpis.append(("Tổng thiệt hại tối đa (VNĐ)", f"=SUM({exposure_range})", True))
    kpis.append(("Số điểm chặn giao dịch", n_breakers, False))
    return kpis


def _write_label_values(ws: Worksheet, start_row: int, pairs: Sequence[Tuple[str, Any, bool]]) -> int:
    row = start_row
    for label, value, is_money in pairs:
        ws.cell(row=row, column=1, value=label).font = FONT_BOLD
        cell = ws.cell(row=row, column=2, value=value)
        cell.alignment = WRAP_TOP
        if is_money:
            cell.number_format = VND_FORMAT
        row += 1
    return row


def build_summary_sheet(ws: Worksheet, data: Dict[str, Any], last_risk_row: int, review_status: str) -> None:
    meta, verdict = data["meta"], data["verdict"]
    ws.title = SHEET_SUMMARY
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 34, 110
    ws["A1"] = f"BÁO CÁO THẨM ĐỊNH M&A — {meta['project_name']}"
    ws["A1"].font = FONT_TITLE
    row = 3
    if meta["clarification_status"] == "worst_case_ordered":
        ws.cell(row=2, column=1, value="⚠ BÁO CÁO CHẠY VỚI GIẢ ĐỊNH RỦI RO CAO NHẤT — dữ kiện thiếu được giả định theo hướng bất lợi nhất")
        ws.cell(row=2, column=1).font = Font(bold=True, color="C00000")
    ws.cell(row=row, column=1, value="CHUYÊN GIA DUYỆT").font = FONT_BOLD
    ws.cell(row=row, column=2, value=review_status).font = Font(bold=True, size=12, color="C00000")
    ws.cell(row=row + 1, column=2, value="Báo cáo do hệ thống AI lập. Chỉ dùng để ra quyết định khi dòng trên ghi ĐÃ ĐƯỢC CHUYÊN GIA DUYỆT (xem sheet 9).")
    row += 3
    info = [("Vấn đề thẩm định", meta["issue"], False), ("Ngày báo cáo", meta["report_date"], False),
            ("Cấu trúc giao dịch", meta.get("deal_structure", "CHƯA XÁC ĐỊNH"), False),
            ("Bên bán", meta.get("seller", "CHƯA XÁC ĐỊNH"), False),
            ("Giá chào (VNĐ)", meta.get("asking_price_vnd", "CHƯA XÁC ĐỊNH"), "asking_price_vnd" in meta)]
    row = _write_label_values(ws, row, info) + 1
    ws.cell(row=row, column=1, value="KẾT LUẬN").font = FONT_BOLD
    decision = ws.cell(row=row, column=2, value=f"{DECISION_LABELS[verdict['decision']]} (độ tin cậy: {verdict['confidence'].lower()})")
    decision.font, decision.fill = Font(bold=True, size=14, color="FFFFFF"), FILL_BY_DECISION[verdict["decision"]]
    row = _write_label_values(ws, row + 1, [("Tóm tắt", verdict["summary"], False)]) + 1
    conditions = [(f"Điều kiện tiên quyết {i}", c, False) for i, c in enumerate(verdict.get("conditions", []), 1)]
    row = _write_label_values(ws, row, conditions) + 1
    row = _write_label_values(ws, row, _summary_kpis(last_risk_row, len(data.get("deal_breakers", [])))) + 1
    issues = [(f"Vấn đề mở {i}", s, False) for i, s in enumerate(data.get("open_issues", []), 1)]
    _write_label_values(ws, row, issues)


def build_price_sheet(wb: Workbook, data: Dict[str, Any]) -> None:
    ws = wb.create_sheet(SHEET_PRICE)
    adjustments = data.get("price_adjustments", [])
    rows = [[a["item"], a["amount_vnd"], a["basis"]] for a in adjustments]
    last = _write_table(ws, 1, [("Khoản điều chỉnh (âm = giảm giá trị)", 50), ("Số tiền (VNĐ)", 22), ("Căn cứ", 60)], rows)
    total_row = last + 2
    ws.cell(row=total_row, column=1, value="Tổng điều chỉnh").font = FONT_BOLD
    ws.cell(row=total_row, column=2, value=f"=SUM(B2:B{max(last, 2)})" if rows else 0)
    if "asking_price_vnd" in data["meta"]:
        ws.cell(row=total_row + 1, column=1, value="Giá chào của Bên bán").font = FONT_BOLD
        ws.cell(row=total_row + 1, column=2, value=data["meta"]["asking_price_vnd"])
        ws.cell(row=total_row + 2, column=1, value="Giá trị sau điều chỉnh (kịch bản xấu nhất)").font = FONT_BOLD
        ws.cell(row=total_row + 2, column=2, value=f"=B{total_row + 1}+B{total_row}").font = FONT_BOLD
    for row in range(2, total_row + 3):
        ws.cell(row=row, column=2).number_format = VND_FORMAT


def build_simple_sheets(wb: Workbook, data: Dict[str, Any]) -> None:
    breakers = [[i, d["item"], d["reason"], d["condition_to_clear"]] for i, d in enumerate(data.get("deal_breakers", []), 1)]
    _write_table(wb.create_sheet(SHEET_BREAKERS), 1,
                 [("STT", 6), ("Điểm chặn giao dịch", 40), ("Lý do", 60), ("Điều kiện để gỡ", 60)], breakers)
    assumptions = [[i, a["assumption"], a["challenge"], a["worst_case"], AGENT_LABELS.get(a.get("agent", ""), a.get("agent", ""))]
                   for i, a in enumerate(data.get("assumptions_challenged", []), 1)]
    _write_table(wb.create_sheet(SHEET_ASSUMPTIONS), 1,
                 [("STT", 6), ("Giả định của bên mua", 40), ("Phản biện", 60), ("Kịch bản xấu nhất", 50), ("Người phản biện", 18)],
                 assumptions)
    build_price_sheet(wb, data)
    requests = [[i, r["document"], r["reason"], r["priority"], r.get("status", "Chưa nhận")]
                for i, r in enumerate(data.get("data_requests", []), 1)]
    _write_table(wb.create_sheet(SHEET_REQUESTS), 1,
                 [("STT", 6), ("Tài liệu yêu cầu Bên bán", 50), ("Lý do", 60), ("Ưu tiên", 12), ("Trạng thái", 14)],
                 requests)
    sources = [[s["ref"], s["location"], "Đã xác minh" if s.get("verified") else "CẦN XÁC MINH"]
               for s in data.get("sources", [])]
    _write_table(wb.create_sheet(SHEET_SOURCES), 1,
                 [("Tài liệu / Văn bản", 50), ("Vị trí (path/URL, trang/điều)", 60), ("Trạng thái", 16)], sources)


def build_workbook(data: Dict[str, Any]) -> Workbook:
    validate(data)
    wb = Workbook()
    summary = wb.active
    last_risk_row = build_risk_sheet(wb, data["risks"])
    build_heatmap_sheet(wb, last_risk_row)
    build_simple_sheets(wb, data)
    review_status = build_review_sheet(wb, DECISION_LABELS[data["verdict"]["decision"]], data["verdict"]["summary"], sort_risks(data["risks"]), severity_level)
    build_summary_sheet(summary, data, last_risk_row, review_status)
    wb.calculation.fullCalcOnLoad = True
    return wb


def summarize(data: Dict[str, Any]) -> Dict[str, Any]:
    counts = {level: 0 for level in LEVELS}
    for risk in data["risks"]:
        counts[severity_level(risk_score(risk["likelihood"], risk["impact"]))] += 1
    return {
        "decision": data["verdict"]["decision"],
        "risk_counts": counts,
        "total_exposure_vnd": sum(r.get("financial_exposure_vnd", 0) for r in data["risks"]),
        "deal_breakers": len(data.get("deal_breakers", [])),
    }


# ---------------------------------------------------------------- CLI
def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Xuất báo cáo thẩm định M&A BĐS ra Excel")
    parser.add_argument("input_json", type=Path)
    parser.add_argument("output_xlsx", type=Path)
    args = parser.parse_args(argv)
    try:
        data = json.loads(args.input_json.read_text(encoding="utf-8"))
        workbook = build_workbook(data)
        if args.output_xlsx.exists() and has_expert_input(args.output_xlsx):
            print(f"Không ghi đè: {args.output_xlsx} đã có ý kiến chuyên gia. Hãy xuất ra tên hoặc thư mục khác.", file=sys.stderr)
            return 1
        args.output_xlsx.parent.mkdir(parents=True, exist_ok=True)
        workbook.save(args.output_xlsx)
    except ReportValidationError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Lỗi đọc/ghi file: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({"output": str(args.output_xlsx), **summarize(data)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):  # Windows mặc định không in được tiếng Việt khi chuyển hướng
        stream.reconfigure(encoding="utf-8")
    sys.exit(main())

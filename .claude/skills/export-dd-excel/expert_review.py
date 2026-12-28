#!/usr/bin/env python3
"""Sheet "Chuyên gia review": dựng chỗ cho chuyên gia ghi ý kiến, và đọc lại ý kiến đó.

Đọc lại một file đã được chuyên gia điền:
    .venv/bin/python .claude/skills/export-dd-excel/expert_review.py <report.xlsx>
"""
import json
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

SHEET_REVIEW = "9. Chuyên gia review"
AGREE, WRONG, INCOMPLETE = "Đồng ý", "Sai", "Cần bổ sung"
OPINIONS = (AGREE, WRONG, INCOMPLETE)
OVERALL = "Tổng thể"  # dòng phán quyết: chuyên môn nào cũng góp ý được
EXPERTISE = ("Pháp lý", "Kỹ thuật", "Tài chính", "Triển khai")

APPROVED, NOT_REVIEWED, LACKS_INFO = "ĐÃ DUYỆT", "CHƯA DUYỆT", "THIẾU THÔNG TIN"
OUTSIDE, MUST_FIX, MUST_ADD = "NGOÀI CHUYÊN MÔN", "PHẢI SỬA", "CẦN BỔ SUNG"

HEADER_ROW = 7
FIRST_ROW = HEADER_ROW + 1
MISSED_ROWS = 8
COLUMNS: Tuple[Tuple[str, int], ...] = (
    ("Mã", 8), ("Lĩnh vực", 12), ("Kết luận của hệ thống", 38), ("Bằng chứng", 36), ("Căn cứ pháp lý", 44), ("Điểm của hệ thống", 16),
    ("Ý kiến chuyên gia", 15), ("Khả năng đúng ra là (1-5)", 13), ("Tác động đúng ra là (1-5)", 13),
    ("Lý do / nội dung cần sửa", 48), ("Người duyệt", 20), ("Chuyên môn", 13), ("Ngày duyệt", 13), ("Trạng thái", 20),
)
INPUT_COLS = range(7, 14)  # G..M
FILL_HEADER = PatternFill("solid", fgColor="1F3864")
FILL_INPUT_HEADER = PatternFill("solid", fgColor="7F6000")
FILL_INPUT = PatternFill("solid", fgColor="FFF9E5")
FILL_OK, FILL_WAIT, FILL_BAD = (PatternFill("solid", bgColor=c) for c in ("C6E0B4", "FFE699", "F8CBAD"))
WRAP = Alignment(wrap_text=True, vertical="top")
BORDER = Border(*(Side(style="thin", color="BFBFBF"),) * 4)
GUIDE = (
    "Chuyên gia chỉ điền các ô màu vàng (cột G đến M). Mỗi người chỉ duyệt phần đúng chuyên môn của mình.",
    "“Đồng ý”: câu trích có thật, hiểu đúng nghĩa và điểm hợp lý. “Sai” hoặc “Cần bổ sung”: bắt buộc ghi lý do. Điểm chưa đúng thì ghi điểm mới ở cột H, I.",
    "Rủi ro mà hệ thống bỏ sót: ghi vào bảng cuối sheet này. Đây là phần quan trọng nhất, vì hệ thống không tự biết mình thiếu gì.",
)


def status_formula(r: int) -> str:
    return (f'=IF(G{r}="","{NOT_REVIEWED}",'
            f'IF(OR(TRIM(K{r})="",L{r}="",M{r}="",AND(G{r}<>"{AGREE}",TRIM(J{r})="")),"{LACKS_INFO}",'
            f'IF(AND(B{r}<>"{OVERALL}",L{r}<>B{r}),"{OUTSIDE}",'
            f'IF(G{r}="{INCOMPLETE}","{MUST_ADD}",'
            f'IF(OR(G{r}="{WRONG}",H{r}<>"",I{r}<>""),"{MUST_FIX}","{APPROVED}")))))')


def review_status(row: Dict[str, Any]) -> str:
    """Cùng luật với status_formula, để đọc lại file mà không cần Excel tính công thức."""
    opinion = row["opinion"]
    if not opinion:
        return NOT_REVIEWED
    if not (row["reviewer"] and row["expertise"] and row["date"]) or (opinion != AGREE and not row["reason"]):
        return LACKS_INFO
    if row["domain"] != OVERALL and row["expertise"] != row["domain"]:
        return OUTSIDE
    if opinion == INCOMPLETE:
        return MUST_ADD
    if opinion == WRONG or row["likelihood"] is not None or row["impact"] is not None:
        return MUST_FIX
    return APPROVED


def overall_formula(last_row: int, missed_first: int, sheet: str = "") -> str:
    """BẢN NHÁP cho tới khi mọi dòng đã duyệt và không có rủi ro bỏ sót nào được ghi thêm."""
    prefix = f"'{sheet}'!" if sheet else ""
    status = f"{prefix}$N${FIRST_ROW}:$N${last_row}"
    missed = f"{prefix}$C${missed_first}:$C${missed_first + MISSED_ROWS - 1}"
    total = last_row - FIRST_ROW + 1
    done = f'COUNTIF({status},"{APPROVED}")'
    return (f'=IF(COUNTA({missed})>0,"BẢN NHÁP: chuyên gia nêu "&COUNTA({missed})&" rủi ro bị bỏ sót, phải thẩm định bổ sung",'
            f'IF({done}={total},"ĐÃ ĐƯỢC CHUYÊN GIA DUYỆT ({total}/{total} mục)",'
            f'"BẢN NHÁP: chuyên gia mới duyệt "&{done}&"/{total} mục"))')


def _header(ws, row: int) -> None:
    for col, (title, width) in enumerate(COLUMNS, 1):
        cell = ws.cell(row=row, column=col, value=title)
        cell.font, cell.alignment, cell.border = Font(bold=True, color="FFFFFF"), WRAP, BORDER
        cell.fill = FILL_INPUT_HEADER if col in INPUT_COLS else FILL_HEADER
        ws.column_dimensions[get_column_letter(col)].width = width


def _add_choices(ws, last_row: int) -> None:
    rules = [(DataValidation(type="list", formula1='"%s"' % ",".join(OPINIONS)), "G"),
             (DataValidation(type="list", formula1='"%s"' % ",".join(EXPERTISE)), "L"),
             (DataValidation(type="whole", operator="between", formula1="1", formula2="5"), "HI"),
             (DataValidation(type="date", operator="greaterThan", formula1="DATE(2020,1,1)"), "M")]
    messages = ("Chọn một trong ba ý kiến", "Chọn chuyên môn của người duyệt", "Chỉ nhập số nguyên 1-5", "Nhập ngày, ví dụ 15/01/2027")
    for (rule, cols), message in zip(rules, messages):
        rule.showErrorMessage, rule.error, rule.allow_blank = True, message, True
        ws.add_data_validation(rule)
        rule.add(f"{cols[0]}{FIRST_ROW}:{cols[-1]}{last_row}")
    status = f"N{FIRST_ROW}:N{last_row}"
    for fill, values in ((FILL_OK, (APPROVED,)), (FILL_WAIT, (NOT_REVIEWED, LACKS_INFO)), (FILL_BAD, (OUTSIDE, MUST_FIX, MUST_ADD))):
        test = ",".join(f'$N{FIRST_ROW}="{v}"' for v in values)
        ws.conditional_formatting.add(status, FormulaRule(formula=[f"OR({test})"], fill=fill))


def build_review_sheet(wb: Workbook, decision: str, summary: str, ordered_risks: Sequence[Dict[str, Any]], level_of) -> str:
    """Thêm sheet review; trả về công thức trạng thái để đặt ở sheet Tổng quan.

    Nội dung rủi ro chép giá trị, không tham chiếu sheet 2: sheet 2 có thể bị sắp xếp lại, làm ý kiến lệch dòng.
    """
    ws = wb.create_sheet(SHEET_REVIEW)
    rows: List[Tuple[Any, ...]] = [("KL", OVERALL, f"Kết luận: {decision}. {summary}", "Toàn bộ báo cáo", "", "")]
    for risk in ordered_risks:
        score = risk["likelihood"] * risk["impact"]
        rows.append((risk["id"], risk["domain"], f"{risk['title']}. {risk['description']}", risk["evidence"], risk.get("legal_basis", ""),
                     f"{risk['likelihood']} × {risk['impact']} = {score}\n{level_of(score)}"))
    last_row = FIRST_ROW + len(rows) - 1
    missed_title, missed_first = last_row + 2, last_row + 4

    ws["A1"] = "CHUYÊN GIA REVIEW"
    ws["A1"].font = Font(bold=True, size=16, color="1F3864")
    ws["A2"] = overall_formula(last_row, missed_first)
    ws["A2"].font = Font(bold=True, size=12, color="C00000")
    for i, line in enumerate(GUIDE):
        ws.cell(row=3 + i, column=1, value=line)
    _header(ws, HEADER_ROW)
    for r, values in enumerate(rows, FIRST_ROW):
        for col in range(1, len(COLUMNS) + 1):
            cell = ws.cell(row=r, column=col, value=values[col - 1] if col <= len(values) else None)
            cell.alignment, cell.border = WRAP, BORDER
            if col in INPUT_COLS:
                cell.fill = FILL_INPUT
        ws.cell(row=r, column=13).number_format = "dd/mm/yyyy"
        ws.cell(row=r, column=14, value=status_formula(r)).font = Font(bold=True)
    _add_choices(ws, last_row)

    ws.cell(row=missed_title, column=1, value="RỦI RO HỆ THỐNG BỎ SÓT").font = Font(bold=True, size=12, color="1F3864")
    for col, title in ((1, "STT"), (2, "Lĩnh vực"), (3, "Rủi ro bị bỏ sót"), (4, "Bằng chứng"), (5, "Căn cứ pháp lý"), (11, "Người nêu")):
        cell = ws.cell(row=missed_first - 1, column=col, value=title)
        cell.font, cell.fill, cell.border = Font(bold=True, color="FFFFFF"), FILL_INPUT_HEADER, BORDER
    for i in range(MISSED_ROWS):
        ws.cell(row=missed_first + i, column=1, value=i + 1).border = BORDER
        for col in (2, 3, 4, 5, 11):
            cell = ws.cell(row=missed_first + i, column=col)
            cell.fill, cell.border, cell.alignment = FILL_INPUT, BORDER, WRAP
    ws.freeze_panes = ws.cell(row=FIRST_ROW, column=4)
    ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return overall_formula(last_row, missed_first, SHEET_REVIEW)


def _text(value: Any) -> str:
    if isinstance(value, (date, datetime)):
        return value.strftime("%Y-%m-%d")
    return str(value).strip() if value is not None else ""


def read_review(path: Path) -> Optional[Dict[str, Any]]:
    """Ý kiến chuyên gia đã điền. None nếu file không có sheet review (báo cáo đời cũ)."""
    wb = load_workbook(path)
    if SHEET_REVIEW not in wb.sheetnames:
        return None
    ws = wb[SHEET_REVIEW]
    items, row = [], FIRST_ROW
    while ws.cell(row=row, column=1).value:
        get = lambda col: ws.cell(row=row, column=col).value  # noqa: E731
        item = {"id": _text(get(1)), "domain": _text(get(2)), "claim": _text(get(3)), "opinion": _text(get(7)), "likelihood": get(8),
                "impact": get(9), "reason": _text(get(10)), "reviewer": _text(get(11)), "expertise": _text(get(12)), "date": _text(get(13))}
        item["status"] = review_status(item)
        items.append(item)
        row += 1
    missed = []
    for r in range(row + 3, row + 3 + MISSED_ROWS):
        cells = [_text(ws.cell(row=r, column=c).value) for c in (2, 3, 4, 5, 11)]
        if any(cells):
            missed.append(dict(zip(("domain", "title", "evidence", "legal_basis", "reviewer"), cells)))
    approved = sum(i["status"] == APPROVED for i in items)
    return {"final": approved == len(items) and not missed, "approved": approved, "total": len(items), "items": items, "missed_risks": missed}


def has_expert_input(path: Path) -> bool:
    review = read_review(path)
    if not review:
        return False
    fields = ("opinion", "reason", "reviewer", "expertise", "date", "likelihood", "impact")
    return bool(review["missed_risks"]) or any(item[f] for item in review["items"] for f in fields)


def main(argv: Sequence[str]) -> int:
    if len(argv) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        review = read_review(Path(argv[0]))
    except (OSError, ValueError) as exc:
        print(f"Lỗi đọc file: {exc}", file=sys.stderr)
        return 1
    if review is None:
        print("File này không có sheet review.", file=sys.stderr)
        return 1
    print(json.dumps(review, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):  # Windows mặc định không in được tiếng Việt khi chuyển hướng
        stream.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))

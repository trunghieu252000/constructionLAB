"""Tests cho generate_report.py — chạy: .venv/bin/python -m pytest .claude/skills/export-dd-excel -q"""
import copy
import json
from pathlib import Path

import pytest
from openpyxl import load_workbook

import expert_review as er
import generate_report as gr

EXAMPLE = Path(__file__).with_name("example_input.json")


@pytest.fixture
def data():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


def _mutated(data, mutate):
    clone = copy.deepcopy(data)
    mutate(clone)
    return clone


@pytest.mark.parametrize("score,expected", [
    (25, gr.LEVEL_CRITICAL), (15, gr.LEVEL_CRITICAL), (14, gr.LEVEL_HIGH), (8, gr.LEVEL_HIGH),
    (7, gr.LEVEL_MEDIUM), (4, gr.LEVEL_MEDIUM), (3, gr.LEVEL_LOW), (1, gr.LEVEL_LOW),
])
def test_severity_level_boundaries(score, expected):
    assert gr.severity_level(score) == expected


def test_example_input_is_valid(data):
    gr.validate(data)


def test_rejects_missing_clarification_status(data):
    bad = _mutated(data, lambda d: d["meta"].pop("clarification_status"))
    with pytest.raises(gr.ReportValidationError, match="clarification_status"):
        gr.validate(bad)


def test_rejects_likelihood_out_of_range(data):
    bad = _mutated(data, lambda d: d["risks"][0].update(likelihood=6))
    with pytest.raises(gr.ReportValidationError, match="likelihood"):
        gr.validate(bad)


def test_rejects_duplicate_risk_ids(data):
    bad = _mutated(data, lambda d: d["risks"][1].update(id=d["risks"][0]["id"]))
    with pytest.raises(gr.ReportValidationError, match="trùng mã"):
        gr.validate(bad)


def test_rejects_invalid_decision_and_empty_risks(data):
    bad = _mutated(data, lambda d: (d["verdict"].update(decision="MAYBE"), d.update(risks=[])))
    with pytest.raises(gr.ReportValidationError) as exc:
        gr.validate(bad)
    assert len(exc.value.errors) == 2


def test_sort_risks_does_not_mutate_input(data):
    original = copy.deepcopy(data["risks"])
    ordered = gr.sort_risks(data["risks"])
    assert data["risks"] == original
    assert [r["id"] for r in ordered] == ["L-01", "P-01", "C-01"]


def test_workbook_structure_and_formulas(data):
    wb = gr.build_workbook(data)
    assert wb.sheetnames[0] == gr.SHEET_SUMMARY
    assert set(wb.sheetnames) == {
        gr.SHEET_SUMMARY, gr.SHEET_RISKS, gr.SHEET_HEATMAP, gr.SHEET_BREAKERS,
        gr.SHEET_ASSUMPTIONS, gr.SHEET_PRICE, gr.SHEET_REQUESTS, gr.SHEET_SOURCES, er.SHEET_REVIEW,
    }
    risks = wb[gr.SHEET_RISKS]
    assert risks.max_row == 1 + len(data["risks"])
    assert risks["A2"].value == "L-01"
    assert risks["I2"].value == "=G2*H2"
    assert risks["J2"].value.startswith("=IF(I2>=15")
    assert "⚠" in wb[gr.SHEET_SUMMARY]["A2"].value


def test_main_writes_file_and_returns_zero(tmp_path, capsys):
    out = tmp_path / "out" / "report.xlsx"
    assert gr.main([str(EXAMPLE), str(out)]) == 0
    assert out.exists()
    summary = json.loads(capsys.readouterr().out)
    assert summary["risk_counts"][gr.LEVEL_CRITICAL] == 2  # L-01 (4x5), P-01 (5x3)
    assert summary["total_exposure_vnd"] == 290000000000
    price = load_workbook(out)[gr.SHEET_PRICE]
    assert price["B5"].value == "=SUM(B2:B3)"
    assert price["B6"].value == 800000000000
    assert price["B7"].value == "=B6+B5"


def test_main_returns_2_on_invalid_json(tmp_path, data):
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(_mutated(data, lambda d: d.pop("verdict"))), encoding="utf-8")
    assert gr.main([str(bad), str(tmp_path / "x.xlsx")]) == 2


# ---- sheet chuyên gia review

def _row(**kw):
    base = dict(opinion="Đồng ý", domain="Pháp lý", expertise="Pháp lý", reviewer="A", date="2027-01-15", reason="", likelihood=None, impact=None)
    return {**base, **kw}


@pytest.mark.parametrize("row,expected", [
    (_row(), er.APPROVED),
    (_row(opinion=""), er.NOT_REVIEWED),
    (_row(reviewer=""), er.LACKS_INFO),
    (_row(opinion="Sai"), er.LACKS_INFO),  # "Sai" mà không ghi lý do
    (_row(opinion="Sai", reason="hiểu nhầm khoản 6"), er.MUST_FIX),
    (_row(likelihood=2), er.MUST_FIX),  # đồng ý nhưng sửa điểm: báo cáo vẫn phải sửa
    (_row(opinion="Cần bổ sung", reason="thiếu hồ sơ"), er.MUST_ADD),
    (_row(domain="Kỹ thuật"), er.OUTSIDE),  # luật sư không duyệt thay kỹ sư
    (_row(domain=er.OVERALL), er.APPROVED),
])
def test_review_status_rules(row, expected):
    assert er.review_status(row) == expected


def _fill(path, rows, **values):
    wb = load_workbook(path)
    ws = wb[er.SHEET_REVIEW]
    for r in rows:
        domain = ws.cell(row=r, column=2).value
        ws[f"G{r}"], ws[f"K{r}"], ws[f"M{r}"] = "Đồng ý", "Người duyệt thử", "2027-01-15"
        ws[f"L{r}"] = "Pháp lý" if domain == er.OVERALL else domain
    for cell, value in values.items():
        ws[cell] = value
    wb.save(path)


def test_report_is_draft_until_every_item_is_approved(tmp_path):
    out = tmp_path / "r.xlsx"
    gr.main([str(EXAMPLE), str(out)])
    review = er.read_review(out)
    assert [i["id"] for i in review["items"]] == ["KL", "L-01", "P-01", "C-01"]
    assert (review["final"], review["approved"], review["total"]) == (False, 0, 4)

    _fill(out, range(er.FIRST_ROW, er.FIRST_ROW + 3))
    assert er.read_review(out)["approved"] == 3 and not er.read_review(out)["final"]
    _fill(out, range(er.FIRST_ROW, er.FIRST_ROW + 4))
    assert er.read_review(out)["final"]

    _fill(out, [], C15="Đất nằm trong hành lang an toàn đê")  # rủi ro bỏ sót: quay lại bản nháp
    review = er.read_review(out)
    assert review["missed_risks"][0]["title"] == "Đất nằm trong hành lang an toàn đê"
    assert not review["final"]


def test_summary_formula_points_at_review_rows(data):
    wb = gr.build_workbook(data)
    formula = wb[gr.SHEET_SUMMARY]["B3"].value
    assert "$N$8:$N$11" in formula and "$C$15:$C$22" in formula and er.SHEET_REVIEW in formula
    assert wb[er.SHEET_REVIEW]["C14"].value == "Rủi ro bị bỏ sót"


def test_never_overwrites_a_file_with_expert_input(tmp_path, capsys):
    out = tmp_path / "r.xlsx"
    assert gr.main([str(EXAMPLE), str(out)]) == 0
    assert gr.main([str(EXAMPLE), str(out)]) == 0  # chưa ai điền: ghi đè được
    _fill(out, [er.FIRST_ROW])
    before = out.read_bytes()
    assert gr.main([str(EXAMPLE), str(out)]) == 1
    assert out.read_bytes() == before and "ý kiến chuyên gia" in capsys.readouterr().err


@pytest.mark.parametrize("decision", gr.VALID_DECISIONS)
def test_reader_never_sees_internal_codes(data, decision):
    wb = gr.build_workbook(_mutated(data, lambda d: d["verdict"].update(decision=decision)))
    text = "\n".join(wb.sheetnames + [str(c.value) for ws in wb for row in ws.iter_rows() for c in row if c.value is not None])
    assert gr.DECISION_LABELS[decision] in text
    for code in ("NO-GO", "CONDITIONAL GO", "legal-advisor", "Deal-breaker", "SPA", "escrow", "worst-case", "User"):
        assert code not in text, code

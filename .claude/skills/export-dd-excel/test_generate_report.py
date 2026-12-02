"""Tests cho generate_report.py — chạy: .venv/bin/python -m pytest .claude/skills/export-dd-excel -q"""
import copy
import json
from pathlib import Path

import pytest
from openpyxl import load_workbook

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
        gr.SHEET_ASSUMPTIONS, gr.SHEET_PRICE, gr.SHEET_REQUESTS, gr.SHEET_SOURCES,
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

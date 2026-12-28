"""Tests cho kiem_ke.py và doc_ho_so.py"""
import re

from docx import Document
from openpyxl import Workbook
from pypdf import PdfWriter

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import doc_ho_so as et  # noqa: E402
import kiem_ke as inv  # noqa: E402

LINE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}\|\d+\|[0-9a-f]{12}\|.+$")


def test_inventory_lists_files_and_skips_placeholders(tmp_path, monkeypatch, capsys):
    # Arrange
    (tmp_path / "ho_so_du_an" / "1_phap_ly").mkdir(parents=True)
    (tmp_path / "ho_so_du_an" / "1_phap_ly" / "qd.txt").write_text("QĐ 1234", encoding="utf-8")
    (tmp_path / "ho_so_du_an" / "1_phap_ly" / ".gitkeep").write_text("")
    (tmp_path / "ho_so_du_an" / "README.md").write_text("danh mục", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    # Act
    assert inv.main(["ho_so_du_an", "khong_ton_tai"]) == 0
    lines = capsys.readouterr().out.strip().splitlines()
    # Assert
    assert len(lines) == 1
    assert LINE_PATTERN.match(lines[0])
    assert lines[0].endswith("ho_so_du_an/1_phap_ly/qd.txt")


def test_inventory_hash_changes_when_content_changes(tmp_path):
    target = tmp_path / "a.txt"
    target.write_text("v1")
    before = inv.sha256_prefix(target)
    target.write_text("v2")
    assert inv.sha256_prefix(target) != before


def test_extract_docx_includes_tables(tmp_path, capsys):
    doc = Document()
    doc.add_paragraph("Hợp đồng thi công số 01/2025")
    table = doc.add_table(rows=1, cols=2)
    table.rows[0].cells[0].text, table.rows[0].cells[1].text = "Giá trị", "120.000.000.000"
    path = tmp_path / "hd.docx"
    doc.save(path)
    assert et.main([str(path)]) == 0
    out = capsys.readouterr().out
    assert "Hợp đồng thi công số 01/2025" in out and "Giá trị | 120.000.000.000" in out


def test_extract_xlsx_reads_values(tmp_path, capsys):
    wb = Workbook()
    wb.active.append(["Nhà thầu", "Còn nợ"])
    wb.active.append(["ABC", 5_000_000_000])
    path = tmp_path / "cong_no.xlsx"
    wb.save(path)
    assert et.main([str(path)]) == 0
    assert "ABC | 5000000000" in capsys.readouterr().out


def test_extract_pdf_without_text_layer_returns_need_ocr(tmp_path, capsys):
    writer = PdfWriter()
    writer.add_blank_page(width=595, height=842)
    path = tmp_path / "scan.pdf"
    with path.open("wb") as handle:
        writer.write(handle)
    assert et.main([str(path)]) == et.EXIT_NO_TEXT
    assert "cần OCR" in capsys.readouterr().err


def test_extract_unsupported_format_returns_1(tmp_path, capsys):
    path = tmp_path / "ban_ve.dwg"
    path.write_bytes(b"\x00")
    assert et.main([str(path)]) == 1
    assert "chưa hỗ trợ" in capsys.readouterr().err


def test_extract_truncates_long_text(tmp_path, capsys):
    path = tmp_path / "dai.txt"
    path.write_text("x" * 50)
    assert et.main([str(path), "--max-chars", "10"]) == 0
    captured = capsys.readouterr()
    assert captured.out.strip() == "x" * 10
    assert "ĐÃ CẮT" in captured.err

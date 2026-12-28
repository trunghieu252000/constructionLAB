import io
import sys
import zipfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ma_nguon import check, cli, congbao, effects, readers, scan, store  # noqa: E402

W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'


def row(name, value):
    return '<span class="name"> %s </span> <div class="value"> <span class="child-value"> %s </span> </div>' % (name, value)


def item(doc_id, number, date, kind="Nghị định", title="về giá đất", effective="01/01/1900"):
    return ('<div class="item--vb event--btn" data-id="1"><a href="/van-ban/x-%s.htm" class="sapo">x</a>'
            '<a class="item-open" href="https://g7.cdnchinhphu.vn/api/download/stream?Url=a&amp;file_name=b" '
            'data-file="b.docx">b</a>' % doc_id
            + row("Loại văn bản", kind) + row("Số, ký hiệu", number) + row("Ngày ban hành", date)
            + row("Trích yếu", title) + row("Ngày hiệu lực", effective) + "</div>")


def page(*items, total=1):
    return "".join(items) + "<script>var totalPageSodo = %d;</script>" % total


def docx(*paragraphs, sep="\\", table=""):
    body = "".join("<w:p><w:r><w:t>%s</w:t></w:r></w:p>" % p for p in paragraphs) + table
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("word%sdocument.xml" % sep, "<w:document %s><w:body>%s</w:body></w:document>" % (W, body))
    return buf.getvalue()


def doc(number, date, kind="Nghị định", title="về giá đất", doc_id=None):
    return {"id": doc_id or number, "so_hieu": number, "loai": kind, "co_quan": "", "trich_yeu": title, "ban_hanh": date,
            "hieu_luc": "", "cong_bao": "", "url": "u", "files": {"docx": ["f"]}, "first_seen": "2026-01-01"}


def test_parse_list_reads_fields_and_drops_placeholder_date():
    parsed = congbao.parse_list(page(item("42", "71/2024/n&#x111;-cp", "27/06/2024")))
    assert parsed[0]["so_hieu"] == "71/2024/NĐ-CP"
    assert (parsed[0]["ban_hanh"], parsed[0]["hieu_luc"]) == ("2024-06-27", "")
    assert parsed[0]["files"]["docx"][0].endswith("Url=a&file_name=b")


def test_client_refuses_foreign_host():
    with pytest.raises(congbao.FetchError):
        congbao.Client().get("https://example.com/x")


def kinds(*texts):
    return [(e["so_hieu"], e["kieu"]) for e in effects.find_effects(list(texts))]


@pytest.mark.parametrize("text,expected", [
    ("Căn cứ Luật sửa đổi, bổ sung số 03/2022/QH15;", []),
    ("Luật Đất đai số 31/2024/QH15 (sửa đổi bởi Luật số 76/2025/QH15)", []),
    ("Nghị định số 58/2020/NĐ-CP được sửa đổi, bổ sung bởi Nghị định số 109/2025/NĐ-CP hết hiệu lực",
     [("58/2020/NĐ-CP", effects.REPLACED)]),
    ("Thay thế Phụ lục II ban hành kèm theo Nghị định số 181/2025/NĐ-CP", [("181/2025/NĐ-CP", effects.PARTLY)]),
    ("Sửa đổi điểm k khoản 1 Điều 39 Nghị định số 103/2024/NĐ-CP", [("103/2024/NĐ-CP", effects.AMENDED)]),
    ("Hồ sơ theo Nghị định số 103/2024/NĐ-CP", []),
])
def test_find_effects(text, expected):
    assert kinds(text) == expected


def test_find_effects_list_after_heading():
    assert kinds("2. Các văn bản sau đây hết hiệu lực:", "a) Nghị định số 44/2014/NĐ-CP;", "Điều 9. Theo 10/2020/NĐ-CP") == [
        ("44/2014/NĐ-CP", effects.REPLACED)]


@pytest.mark.parametrize("sep", ["\\", "/"])
def test_docx_both_path_styles(sep):
    assert readers.paragraphs(docx("Điều 1. A", sep=sep)) == ["Điều 1. A"]


ENTRY = {"so_hieu": "103/2024/NĐ-CP", "ten": "Nghị định về tiền sử dụng đất", "nhom": "Đất đai", "agent": ["x"], "hop_nhat": ""}


def assess(docs, found, kb=(), entry=ENTRY):
    return check.assess(entry, docs, found, list(kb), ["đất"])


def test_assess_missing_then_ok_then_stale():
    base, change = doc("103/2024/NĐ-CP", "2024-07-30"), doc("291/2025/NĐ-CP", "2025-11-06")
    held = [{"so_hieu": base["so_hieu"], "ngay": base["ban_hanh"], "goc": [], "path": None}]
    found = {change["id"]: [{"so_hieu": base["so_hieu"], "kieu": effects.AMENDED, "cau": "c"}]}
    assert assess([base], {})["status"] == check.MISSING
    assert assess([base], {}, held)["status"] == check.OK
    result = assess([base, change], found, held)
    assert (result["status"], result["todo"]) == (check.STALE, [change])


def test_side_amendment_reported_but_not_queued():
    base, side = doc("103/2024/NĐ-CP", "2024-07-30"), doc("404/2026/NĐ-CP", "2026-11-11", title="về doanh nghiệp quốc phòng")
    result = assess([base, side], {side["id"]: [{"so_hieu": base["so_hieu"], "kieu": effects.AMENDED, "cau": "c"}]})
    assert result["later"][0]["sua_le"] and result["todo"] == [base]


def test_lower_rank_cannot_amend_higher():
    base, lower = doc("103/2024/NĐ-CP", "2024-07-30"), doc("1/2025/TT-BTC", "2025-01-01", "Thông tư")
    assert not assess([base, lower], {lower["id"]: [{"so_hieu": base["so_hieu"], "kieu": effects.AMENDED, "cau": "c"}]})["changes"]


def test_latest_merged_text_wins_and_mislabelled_law_is_ignored():
    entry = dict(ENTRY, so_hieu="31/2024/QH15", ten="Luật Đất đai", hop_nhat="Luật Đất đai")
    docs = [doc("31/2024/QH15", "2024-07-31", "Nghị quyết", "quy định kỹ thuật"),
            doc("44/VBHN-VPQH", "2023-12-27", "Văn bản hợp nhất", "hợp nhất Luật Đầu tư", "a"),
            doc("45/VBHN-VPQH", "2025-02-28", "Văn bản hợp nhất", "hợp nhất Luật Đất đai.", "b"),
            doc("44/VBHN-VPQH", "2026-03-16", "Văn bản hợp nhất", "Hợp nhất Luật Đất đai", "c")]
    result = assess(docs, {}, entry=entry)
    assert result["base"] is None and result["todo"][0]["id"] == "c"


def test_absent_from_gazette_is_flagged():
    assert assess([], {})["status"] == check.UNKNOWN


class FakeClient:
    def __init__(self, pages):
        self.pages = pages

    def get(self, url):
        for key, value in self.pages.items():
            if key in url:
                return value if isinstance(value, bytes) else value.encode()
        return page(item("1", "1/2026/TT-BTC", "01/12/2026")).encode()


def test_scan_marks_only_later_documents_as_new_and_reports_failures():
    catalog, quiet = {}, lambda *_: None
    assert scan.scan(FakeClient({}), catalog, quiet) == ([], {})
    new, errors = scan.scan(FakeClient({"chinh-phu-c1": page(item("9", "500/2026/NĐ-CP", "20/12/2026")),
                                        "bo-cong-an": "<html>đổi giao diện</html>"}), catalog, quiet)
    assert new == ["9"] and list(errors) == ["Bộ Công an"]


def test_failed_scan_does_not_advance_last_report(tmp_path, monkeypatch):
    monkeypatch.setattr(cli, "CACHE", tmp_path)
    monkeypatch.setattr(cli, "KB", tmp_path / "kb")
    monkeypatch.setattr(cli, "REPORTS", tmp_path / "bao-cao")
    store.save(tmp_path / "kb" / "3_nhan" / "danh_muc.json", {"van_ban": [], "tu_khoa_moi": []})
    monkeypatch.setattr(cli, "Client", lambda delay: FakeClient({"bo-cong-an": "hỏng", "f": docx("Điều 1.")}))
    assert cli.main(["ra-soat"]) == 3
    assert "last_report" not in store.load(tmp_path / "cong_bao" / "catalog.json", {})
    assert "KHÔNG đầy đủ" in next((tmp_path / "bao-cao").glob("*.md")).read_text(encoding="utf-8")


def test_split_documents_keep_every_part_in_gazette_order():
    html = item("1", "102/2024/NĐ-CP", "30/07/2024").replace("file_name=b", "file_name=2024_933+x.docx")
    html = html.replace("</div>", '<a href="https://g7.cdnchinhphu.vn/api/download/stream?Url=c&amp;file_name=2024_931+x.docx" data-file="a.docx">a</a></div>', 1)
    files = congbao.parse_list(page(html))[0]["files"]["docx"]
    assert [congbao.part_order(u) for u in files] == [(2024, 931), (2024, 933)]

"""Kho ba lớp: đọc, tách Điều, bản đồ sửa đổi, tìm kiếm, kiểm trích dẫn."""

import json
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ma_nguon import articles, cli, effects, kho as kho_mod, kiem, readers, store, sua_doi, tim  # noqa: E402
from test_cong_bao import docx  # noqa: E402

LONG = "Nội dung quy định chi tiết về việc này. " * 45
LABEL = {"so_hieu": "1/2024/NĐ-CP", "ten": "Nghị định thử", "loai": "Nghị định", "co_quan": "", "ngay_ban_hanh": "2024-01-01",
         "hieu_luc_cong_bao": "2024-02-01", "vai_tro": "gốc", "van_ban_goc": [], "nhom": "Đất đai", "agent": [], "nguon": "u",
         "ngay_nap": "2026-01-01"}


@pytest.fixture
def kho(tmp_path):
    k = kho_mod.Kho(tmp_path / "kb")
    k.add([("docx", docx("Điều 1. Phạm vi", LONG, "Điều 2. Điều kiện chuyển nhượng dự án",
                         "1. Bên bán phải nộp đủ “tiền sử dụng đất” trước khi chuyển nhượng dự án.", "Điều 3. Hiệu lực", LONG))], LABEL)
    store.save(k.nhan / "sua_doi.json", {"1/2024/NĐ-CP": [
        {"boi": "9/2025/NĐ-CP", "ngay": "2025-01-01", "hieu_luc": "", "nguon": "", "dieu": ["3"], "cau": "Sửa Điều 3", "kieu": effects.AMENDED}]})
    return k


@pytest.fixture
def db(kho, tmp_path):
    connection = tim.connect(kho, tmp_path / "c.sqlite")
    yield connection
    connection.close()


def names(*paras):
    return [a["dieu"] for a in articles.split("\n\n".join(paras))]


def test_restore_numbers_takes_labels_from_pdf_but_not_from_previous_sentence():
    pdf = ["Điều 1. Phạm vi điều chỉnh", "1. Nghị định này quy định về đất, theo khoản", "2.", "Tổ chức được giao đất ở phải nộp tiền"]
    paras = ["Phạm vi điều chỉnh", "Nghị định này quy định về đất, theo khoản 2.", "Tổ chức được giao đất ở phải nộp tiền"]
    out, restored, ratio = readers.restore_numbers(paras, pdf)
    assert out == ["Điều 1. " + paras[0], "1. " + paras[1], paras[2]]
    assert (restored, ratio) == (2, 1)


def test_articles_in_template_annex_are_not_mixed_with_main_articles():
    assert names("Điều 1. A", "Điều 2. B", "Nơi nhận:", "PHỤ LỤC", "Điều 1. Bên bán", "Điều 3. Bên mua") == ["1", "2", "PL1"]


def test_inserted_article_and_quoted_article():
    assert names("Điều 1. A", "“Điều 9. Nội dung mới", "Điều 1a. B", "Điều 2. C") == ["1", "1a", "2"]


def test_footnotes_follow_their_article():
    out = articles.split("Điều 1. A[^3]\n\nĐiều 2. B\n\n[^3]: Được sửa đổi theo Luật X")
    assert [a["chu_thich"] for a in out] == ["[^3]: Được sửa đổi theo Luật X", ""]


@pytest.mark.parametrize("text,reason", [
    ("Điều 1. A\n\n" + LONG + "\n\nĐiều 3. C", "thiếu Điều 2"),
    ("Mở đầu\n\n" + LONG + "\n\nNơi nhận:\n\nĐiều 1. Mẫu quyết định", "phần ký"),
    ("Điều 1. A\n\n" + LONG + "\n\n(Xem tiếp Công báo số 5 + 6)", "số Công báo khác"),
])
def test_incomplete_text_is_refused(text, reason):
    assert reason in kho_mod.incomplete(text, {})


def test_join_parts_drops_cover_and_moves_notes_to_the_end():
    assert kho_mod.join_parts(["A\n\n(Xem tiếp Công báo số 2)\n\nghi chú", "BÌA\n\n(Tiếp theo Công báo số 1)\n\nB"]) == "A\n\nB\n\nghi chú\n"


def test_amended_articles_maps_each_instruction():
    texts = ["Điều 1. Sửa đổi, bổ sung một số điều của Nghị định số 1/2024/NĐ-CP", "1. Sửa đổi khoản 2 Điều 5 như sau:",
             "“2. Theo Điều 77 thì", "a) nội dung.”.", "2. Bãi bỏ Điều 6, khoản 1 Điều 7.", "Điều 2. Sửa đổi Nghị định số 2/2024/NĐ-CP",
             "1. Sửa đổi Điều 8 như sau:"]
    assert [a for a, _ in effects.amended_articles(texts, "1/2024/NĐ-CP") if a] == [["5"], ["6", "7"]]


def test_context_does_not_leak_to_the_next_item_or_to_other_laws():
    texts = ["Điều 44. Sửa đổi, bổ sung một số nghị định", "3. Sửa đổi một số điều của Nghị định số 1/2024/NĐ-CP:", "a) Sửa đổi Điều 5 như sau:",
             "b) Thay cụm từ tại Điều 60 Luật Nhà ở năm 2023;", "4. Bãi bỏ Điều 17 Nghị định số 34/2024/NĐ-CP.", "a) Bãi bỏ Điều 9;",
             "5. Bãi bỏ Điều 10;"]
    assert [a for a, _ in effects.amended_articles(texts, "1/2024/NĐ-CP") if a] == [["5"]]


@pytest.mark.parametrize("sentence,whole", [
    ("2. Nghị định số 1/2024/NĐ-CP ngày 30 tháng 12 năm 2024 của Chính phủ quy định chi tiết một số điều của Luật X hết hiệu lực", True),
    ("Bãi bỏ Nghị định số 8/2020/NĐ-CP và Nghị định số 1/2024/NĐ-CP.", True),
    ("a) Nghị định số 1/2024/NĐ-CP;", True),
    ("2. Nghị định số 37/2019/NĐ-CP ngày 7 tháng 5 của Chính phủ đã được sửa đổi, bổ sung một số điều theo Nghị định số 58/2023/NĐ-CP"
     " của Chính phủ, Nghị định số 1/2024/NĐ-CP ngày 30 tháng 7 của Chính phủ hết hiệu lực", False),
    ("Nghị định 1/2024/NĐ-CP Điểm a khoản 2 Điều 8 (dẫn chiếu)", False),
    ("b) Khoản 3 Điều 18 của Nghị định số 1/2024/NĐ-CP;", False),
    ("Thay thế Phụ lục I ban hành kèm theo Nghị định số 1/2024/NĐ-CP", False),
])
def test_only_whole_documents_count_as_replaced(sentence, whole):
    assert sua_doi.replaces_whole(sentence, "1/2024/NĐ-CP") is whole


def test_replaced_document_warns_on_every_article(kho):
    docs = [{"id": "a", "so_hieu": "7/2026/NĐ-CP", "ban_hanh": "2026-05-01", "hieu_luc": "", "url": "u", "loai": "Nghị định", "trich_yeu": "x"}]
    texts = ["Điều 8. Sửa đổi khoản 1 Điều 2 Nghị định số 1/2024/NĐ-CP", "Điều 9. Nghị định số 1/2024/NĐ-CP hết hiệu lực thi hành"]
    (kho.root / "a.txt").write_text("\n".join(texts), encoding="utf-8")
    sua_doi.build(kho, docs, {"a": effects.find_effects(texts, "7/2026/NĐ-CP")}, kho.root)
    for dieu in "123":
        assert any("CẢ VĂN BẢN" in w for w in tim.warnings(kho, "1-2024-nd-cp_2024-01-01", dieu, "2026-12-01")[0])


def test_instructions_pick_only_the_wanted_item():
    body = "Điều 1. Sửa đổi\n\n1. Sửa đổi Điều 5 như sau:\n\n“1. Theo Điều 50 thì\n\n2. hết.”.\n\n2. Sửa đổi Điều 50 như sau:\n\n“mới”"
    assert articles.instructions(body, "Điều 50") == ["2. Sửa đổi Điều 50 như sau:\n\n“mới”"]


def test_originals_are_read_only_and_tampering_is_detected(kho):
    assert kho.problems() == []
    with pytest.raises(ValueError):
        kho.add([("docx", b"x")], LABEL)
    original = next(kho.goc.iterdir())
    if os.name == "posix":
        assert original.stat().st_mode & 0o222 == 0
    original.chmod(0o644)
    original.write_bytes(b"x")
    copy = next(kho.ban_doc.iterdir())
    copy.write_text("sửa", encoding="utf-8")
    assert len(kho.problems()) == 2


def test_labels_never_enter_the_reading_copy(kho):
    assert "Nghị định thử" not in kho.text("1-2024-nd-cp_2024-01-01")


def test_search_by_accent_free_text_and_synonym(kho, db):
    store.save(kho.nhan / "tu_dong_nghia.json", {"mua lại dự án": ["chuyển nhượng dự án"]})
    for query in ("mua lại dự án cần gì", "dieu kien chuyen nhuong"):
        assert tim.search(kho, db, query)[0]["dieu"] == "2"


@pytest.mark.parametrize("answer,errors,good", [
    ('“Bên bán phải nộp đủ "tiền sử dụng đất"” (1/2024/NĐ-CP, Điều 2 khoản 1)', 0, 1),
    ("“phải nộp đủ [...] trước khi chuyển nhượng dự án” (1/2024/NĐ-CP, Điều 2 khoản 1)", 0, 1),
    ("“Bên bán không phải nộp đủ tiền” (1/2024/NĐ-CP, Điều 2 khoản 1)", 1, 0),
    ('“Bên bán không phải nộp "tiền sử dụng đất"” (1/2024/NĐ-CP, Điều 2)', 1, 0),
    ("“Bên bán phải nộp đủ” (1/2024/NĐ-CP, khoản 1 Điều 2)", 0, 1),
    ("“Bên bán phải nộp đủ” (1/2024/NĐ-CP, Điều 2 khoản 7)", 1, 0),
    ("theo (1/2024/NĐ-CP, Điều 8)", 1, 0),
    ("theo (5/2020/NĐ-CP, Điều 1)", 1, 0),
    ("theo (1/2024/NĐ-CP, Điều 3)", 1, 1),
    ("theo (1/2024/NĐ-CP, Điều 3), đã được 9/2025/NĐ-CP sửa", 0, 1),
])
def test_citation_check(kho, db, answer, errors, good):
    found, _, passed = kiem.check(kho, db, answer, "2026-01-01")
    assert (len(found), passed) == (errors, good), found


def test_project_file_quotes_are_checked(kho, db):
    read = lambda name, page: "Diện tích 5.000 m2 đất ở" if page == "3" else None  # noqa: E731
    ok = "“Diện tích 5.000 m2” (ho_so_du_an/a.pdf, tr. 3)"
    assert kiem.check(kho, db, ok, "2026-01-01", read)[0] == []
    assert len(kiem.check(kho, db, ok.replace("5.000", "9.000"), "2026-01-01", read)[0]) == 1
    assert len(kiem.check(kho, db, ok.replace("tr. 3", "tr. 4"), "2026-01-01", read)[0]) == 1


def test_mixing_projects_is_flagged(kho, db):
    cite = "“đất ở” (ho_so_du_an/%s/01/a.pdf, tr. 1)"
    read = lambda name, page: "đất ở"  # noqa: E731
    assert kiem.check(kho, db, cite % "du-an-a" + "\n" + cite % "du-an-a", "2026-01-01", read)[1] == []
    assert "nhiều dự án" in kiem.check(kho, db, cite % "du-an-a" + "\n" + cite % "du-an-b", "2026-01-01", read)[1][0]


REAL = kho_mod.Kho(cli.KB)


@pytest.mark.skipif(not REAL.labels(), reason="kho chưa có văn bản")
def test_real_store_is_intact_and_answers_sample_questions():
    assert REAL.problems() == []
    questions = json.loads((Path(__file__).parent / "cau_hoi_mau.json").read_text(encoding="utf-8"))
    connection, missed = cli.database(REAL), []
    for q in questions:
        want = {(ma, dieu) for so, dieu in q["dap"] for ma in tim.resolve(REAL, so)}
        if not want & {(r["ma"], r["dieu"]) for r in tim.search(REAL, connection, q["hoi"], 10)}:
            missed.append(q["hoi"])
    connection.close()
    assert len(missed) <= 3, missed  # mức hiện tại 20/23 khi hỏi thô một lần; tụt xuống là đã làm hỏng tìm kiếm

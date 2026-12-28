# KHO LUẬT — 3 LỚP

| Lớp | Thư mục | Quy tắc |
|---|---|---|
| 1. Bản gốc | `1_ban_goc/` | File DOC/DOCX/PDF tải từ Công báo Chính phủ. **Không bao giờ sửa** (để chế độ chỉ đọc, có mã băm SHA-256). |
| 2. Bản đọc | `2_ban_doc/` | Chữ trích từ bản gốc, máy sinh ra. Không sửa tay, không chứa nhãn. Sinh lại: `cong_cu/kho.py sinh-lai`. |
| 3. Nhãn | `3_nhan/` | Thông tin để tìm và cảnh báo. **Không phải căn cứ** để trả lời. |

Trong `3_nhan/`:

- `danh_muc.json`: danh sách văn bản cần theo dõi. **Sửa tay được**: thêm văn bản muốn theo dõi vào đây.
- `tu_dong_nghia.json`: "sổ đỏ" → "giấy chứng nhận quyền sử dụng đất"... **Sửa tay được.**
- `van_ban.json`: nhãn và mã băm từng văn bản. Máy ghi.
- `sua_doi.json`: Điều nào bị văn bản nào tác động, kèm câu gốc. Máy ghi, máy dò nên có thể sót hoặc thừa. Báo nhầm thì thêm khoá `"<bị sửa><-<văn bản sửa>"` kèm lý do vào `bo_qua.json`.

## Vì sao có cả DOC và PDF

Nhiều file Word để số "Điều 1.", "1.", "a)" ở dạng tự động nên bị mất khi trích chữ. Bộ đọc lấy lại số từ PDF của cùng văn bản và đối chiếu từng tiêu đề Điều với PDF. Văn bản không khớp thì không được nạp.

## Còn thiếu (Công báo không có, cần nạp tay bằng `cong_cu/kho.py nap`)

- **254/2025/QH15**: nghị quyết tháo gỡ thi hành Luật Đất đai. Ảnh hưởng trực tiếp tới tiền sử dụng đất. **Ưu tiên cao nhất.**
- **29/2026/QH16**: nghị quyết về dự án tồn đọng, kéo dài.
- **91/2015/QH13** (Bộ luật Dân sự), **21/2021/NĐ-CP** (bảo đảm nghĩa vụ), **08/2022/NĐ-CP** (môi trường).
- QCVN, TCVN (nhất là QCVN 06 về an toàn cháy) và **bảng giá đất của tỉnh có dự án**.
- Luật, nghị định cũ đã hết hiệu lực: cần khi xét thủ tục mà Bên bán làm trước 2024–2026.

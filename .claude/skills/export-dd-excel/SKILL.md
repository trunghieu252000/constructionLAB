---
name: export-dd-excel
description: Xuất kết quả thẩm định M&A BĐS (rủi ro, phán quyết, deal-breakers, phản biện giả định, điều chỉnh giá, danh mục yêu cầu tài liệu, nguồn) ra file Excel .xlsx chuyên nghiệp trong ket_qua/. Dùng ở bước cuối pipeline, sau khi project-director đã ra phán quyết. Không dùng khi chưa qua Cổng thông tin.
---

# Xuất báo cáo thẩm định ra Excel

## Điều kiện trước khi chạy
- Đã qua **Cổng thông tin** (User đã trả lời câu hỏi làm rõ) → `clarification_status: "clarified"`, HOẶC User đã ra lệnh *"Hãy chạy ngay với giả định rủi ro cao nhất"* → `"worst_case_ordered"`. Script **từ chối** chạy nếu thiếu trường này.
- Đã có phán quyết của `project-director`.

## Cách chạy
```bash
.venv/bin/python .claude/skills/export-dd-excel/generate_report.py ket_qua/<ten-du-an>/<YYYY-MM-DD>/<ten-du-an>_<YYYY-MM-DD>.json ket_qua/<ten-du-an>/<YYYY-MM-DD>/<ten-du-an>_<YYYY-MM-DD>.xlsx
```
- Exit 0: thành công, in JSON tóm tắt (phán quyết, số rủi ro theo mức, tổng phơi nhiễm).
- Exit 2: JSON sai schema — stderr liệt kê **tất cả** lỗi. Sửa cấu trúc, không sửa nội dung nhận định.
- Exit 1: lỗi đọc/ghi file.
- Mẫu đầy đủ: `example_input.json` (dữ liệu giả lập). Test: `.venv/bin/python -m pytest .claude/skills/export-dd-excel -q`.

## Schema JSON

| Khối | Trường bắt buộc | Trường tuỳ chọn |
|------|-----------------|-----------------|
| `meta` | `project_name`, `issue`, `report_date` (YYYY-MM-DD), `clarification_status` (`clarified`\|`worst_case_ordered`) | `deal_structure`, `seller`, `asking_price_vnd` (int) |
| `verdict` | `decision` (`NO-GO`\|`CONDITIONAL GO`\|`GO`), `confidence` (`Thấp`\|`Trung bình`\|`Cao`), `summary` | `conditions` (list string — điều kiện tiên quyết) |
| `risks[]` (≥1) | `id` (duy nhất), `domain` (`Pháp lý`\|`Kỹ thuật`\|`Tài chính`\|`Triển khai`), `title`, `description`, `evidence`, `likelihood` (1–5), `impact` (1–5), `worst_case`, `mitigation` | `legal_basis`, `financial_exposure_vnd` (int ≥0), `deal_protection`, `owner`, `status` (mặc định "Mở") |
| `deal_breakers[]` | `item`, `reason`, `condition_to_clear` | |
| `assumptions_challenged[]` | `assumption`, `challenge`, `worst_case` | `agent` |
| `price_adjustments[]` | `item`, `amount_vnd` (int, **âm = giảm giá trị**), `basis` | |
| `data_requests[]` | `document`, `reason`, `priority` (`Cao`\|`Trung bình`\|`Thấp`) | `status` |
| `sources[]` | `ref`, `location` | `verified` (bool; false → "CẦN XÁC MINH") |
| `open_issues[]` | list string — mâu thuẫn/thiếu sót excel-assistant phát hiện | |

## Cấu trúc file Excel

1. **Tổng quan** — thông tin giao dịch, phán quyết (tô màu), điều kiện tiên quyết, KPI đếm rủi ro theo mức (công thức COUNTIF), tổng phơi nhiễm (SUM), vấn đề mở. Có băng cảnh báo đỏ nếu chạy chế độ worst-case.
2. **Ma trận rủi ro** — sắp xếp theo Điểm giảm dần; `Điểm = Khả năng × Tác động` và `Mức độ` là **công thức sống** (sửa 1–5 là tự cập nhật); tô màu có điều kiện; validation 1–5; autofilter.
3. **Bản đồ nhiệt** 5×5 (COUNTIFS).
4. **Điểm chặn giao dịch**. 5. **Phản biện giả định**. 6. **Điều chỉnh giá** (Price bridge: giá chào + tổng điều chỉnh = giá trị worst-case). 7. **Yêu cầu tài liệu** (theo dõi trạng thái). 8. **Nguồn tham chiếu**. 9. **Chuyên gia review**.

## Chuyên gia review
- Báo cáo là **BẢN NHÁP** cho tới khi mọi dòng ở sheet 9 "ĐÃ DUYỆT" và không có rủi ro bỏ sót. Mỗi người chỉ duyệt đúng chuyên môn; ngoài chuyên môn không được tính. **Không điền thay chuyên gia.**
- User gửi lại file đã điền → `.venv/bin/python .claude/skills/export-dd-excel/expert_review.py <file.xlsx>` in ý kiến dạng JSON. Mục "PHẢI SỬA" / "CẦN BỔ SUNG" / rủi ro bỏ sót: trả về đúng agent phụ trách kèm lý do của chuyên gia, mở lại nguyên văn căn cứ, rồi xuất file mới và để chuyên gia duyệt lại. Không đồng ý với chuyên gia thì nêu căn cứ cho User quyết, không tự bỏ qua.
- Script từ chối ghi đè file đã có ý kiến chuyên gia (exit 1): xuất sang thư mục `<YYYY-MM-DD>-2`.

Người đọc chỉ thấy chữ tiếng Việt: script tự đổi mã `NO-GO` / `CONDITIONAL GO` / `GO` và tên agent. Nội dung trong JSON cũng viết tiếng Việt: điều kiện tiên quyết (không viết CP), ký quỹ (escrow), hợp đồng mua bán (SPA), kịch bản xấu nhất (worst-case), điểm chặn giao dịch (deal-breaker), bên mua (User).

Thang mức độ: ≥15 NGHIÊM TRỌNG · 8–14 CAO · 4–7 TRUNG BÌNH · ≤3 THẤP (hằng số đầu file `generate_report.py`).

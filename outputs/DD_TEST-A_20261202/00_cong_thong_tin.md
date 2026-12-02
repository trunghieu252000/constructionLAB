# 00 — CỔNG THÔNG TIN — Dự án TEST-A

- Ngày: 2026-12-02
- **Lưu ý:** DỮ LIỆU GIẢ ĐỊNH ĐỂ TEST QUY TRÌNH, không phải dự án thật (theo User).
- `clarification_status`: **clarified**

## Vấn đề User nêu

Thẩm định dự án TEST-A trước khi mua lại.

## Câu hỏi bắt buộc (CLAUDE.md, Luật 2) và câu trả lời của User — nguyên văn

1. **Cấu trúc giao dịch:** mua 100% phần vốn góp của Công ty TNHH Dự án TEST-A (công ty dự án), không phải chuyển nhượng dự án.
2. **Đất:** 5 ha, Nhà nước giao đất có thu tiền sử dụng đất. Bên bán nói đã nộp 60% tiền SDĐ, còn 40% "đang chờ cơ quan thuế tính lại". Chưa có thông báo nộp tiền mới.
3. **Thế chấp:** quyền sử dụng đất đang thế chấp tại một ngân hàng để vay 200 tỷ, dư nợ hiện tại khoảng 150 tỷ.
4. **Thi công:** hạ tầng kỹ thuật xong khoảng 80%, 2 block chung cư phần thô xong 70%, chưa có biên bản nghiệm thu nào. Nhà thầu chính đã ngừng thi công 8 tháng vì bị nợ tiền.
5. **Khách hàng:** đã ký hợp đồng góp vốn với 120 khách mua căn hộ, thu khoảng 90 tỷ, nhưng dự án chưa có văn bản đủ điều kiện bán nhà ở hình thành trong tương lai.
6. **Giá & thanh toán:** 350 tỷ cho 100% vốn góp. Bên bán đòi đặt cọc 30% khi ký, 70% còn lại trong 60 ngày.

## Đánh giá của main session tại Cổng

- User đã trả lời đủ 6 nhóm câu hỏi tối thiểu → qua Cổng với trạng thái `clarified`.
- **Data Room (`project_data/`) đang TRỐNG** (kb-indexer 2026-12-02: 0 hồ sơ). Toàn bộ dữ kiện trên là **lời kể của Bên bán chuyển qua User**, chưa có bất kỳ chứng từ nào → theo Luật 1, mọi dữ kiện = *chưa được kiểm chứng*; mọi điểm chưa rõ được các agent xử lý theo hướng bất lợi cho Bên mua.
- Các dữ kiện còn thiếu (được để các agent ghi nhận là rủi ro chưa loại trừ, không chặn pipeline vì không làm thay đổi hướng kết luận ở mức giá/điều khoản hiện tại):
  - Tên ngân hàng; hợp đồng tín dụng có điều khoản thay đổi chủ sở hữu (change-of-control) không; ngân hàng đã đồng ý chưa.
  - Số tiền SDĐ tuyệt đối (tổng, đã nộp, còn lại), quyết định giá đất, thời điểm giao đất → chưa thể tính tiền chậm nộp.
  - Tổng mức đầu tư, giá trị hợp đồng & số nợ nhà thầu chính; tình trạng GPXD, PCCC, quy hoạch 1/500.
  - BCTC công ty dự án, nghĩa vụ thuế, nợ khác ngoài khoản vay ngân hàng.
  - Nội dung 120 hợp đồng góp vốn (cam kết giá, tiến độ bàn giao, phạt).
  - Có tranh chấp/khiếu nại/thanh tra nào đang có không.

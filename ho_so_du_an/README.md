# DATA ROOM — HỒ SƠ CÁC DỰ ÁN

Mỗi dự án một thư mục riêng, không để lẫn hồ sơ:

```
ho_so_du_an/
├── _mau_du_an_moi/              Thư mục mẫu: không bỏ hồ sơ vào đây
└── <ten-du-an>/       Tên không dấu, nối bằng gạch ngang, vd khu-do-thi-abc
    ├── INDEX.md       Mục lục và hồ sơ còn thiếu của riêng dự án này
    ├── 1_phap_ly/
    ├── 2_ky_thuat/
    └── 3_tai_chinh/
```

**Thêm dự án:** nhờ Claude "tạo dự án mới tên ...", hoặc tự sao chép `_mau_du_an_moi/` rồi đổi tên.

> Đặt **bản scan/bản sao hồ sơ gốc** do Bên bán cung cấp vào đúng thư mục. Đặt tên file: `<YYYYMMDD>_<loai-ho-so>_<so-van-ban>.pdf` (vd: `20230512_QD-giao-dat_1234-QD-UBND.pdf`).
> Sau mỗi lần thêm hồ sơ: gọi skill **`kb-indexer`** để cập nhật `INDEX.md` của dự án đó và danh sách hồ sơ còn thiếu.
> **Nguyên tắc:** Không sửa/xoá file gốc. Hồ sơ không có trong Data Room = **rủi ro chưa loại trừ**.

## Danh mục hồ sơ bắt buộc (cho mỗi dự án)

Ưu tiên: **Cao** = thiếu thì không thể kết luận GO · **TB** = cần trước khi ký SPA · **Thấp** = cần trước khi hoàn tất giao dịch.

### `1_phap_ly/` — Pháp lý dự án & doanh nghiệp

| # | Hồ sơ | Ưu tiên |
|---|-------|---------|
| 1.1 | Quyết định chấp thuận chủ trương đầu tư / chấp thuận nhà đầu tư (+ tất cả lần điều chỉnh) | Cao |
| 1.2 | Quyết định giao đất / cho thuê đất; hợp đồng thuê đất (nếu có) | Cao |
| 1.3 | GCN quyền sử dụng đất (tất cả thửa) — kèm trang ghi chú biến động/thế chấp | Cao |
| 1.4 | Quyết định phê duyệt giá đất, thông báo nộp tiền SDĐ/tiền thuê đất, **chứng từ đã nộp**, văn bản về khoản còn nợ/ghi nợ | Cao |
| 1.5 | Hồ sơ bồi thường, GPMB: phương án được duyệt, danh sách hộ đã/chưa bàn giao, khiếu nại | Cao |
| 1.6 | Quyết định phê duyệt quy hoạch chi tiết 1/500 / tổng mặt bằng (+ điều chỉnh); hồ sơ điều chỉnh đang trình | Cao |
| 1.7 | Hợp đồng thế chấp, hợp đồng tín dụng, hồ sơ trái phiếu liên quan đến dự án; xác nhận dư nợ của ngân hàng | Cao |
| 1.8 | **Toàn bộ hợp đồng/thoả thuận với khách hàng** (đặt cọc, giữ chỗ, góp vốn, hợp tác, mua bán) + danh sách tiền đã thu | Cao |
| 1.9 | Văn bản của Sở Xây dựng xác nhận đủ điều kiện bán nhà hình thành trong tương lai; hợp đồng bảo lãnh ngân hàng | Cao |
| 1.10 | Danh sách tranh chấp, vụ kiện, quyết định kê biên/phong toả; kết luận thanh tra, kiểm toán | Cao |
| 1.11 | Văn bản về nghĩa vụ quỹ đất nhà ở xã hội & hạ tầng phải bàn giao cho Nhà nước | TB |
| 1.12 | ĐTM / giấy phép môi trường | TB |
| 1.13 | Hồ sơ doanh nghiệp Bên bán / công ty dự án: GCN ĐKDN, điều lệ, sổ cổ đông, nghị quyết ĐHĐCĐ/HĐQT về giao dịch, hợp đồng với bên liên quan | Cao (nếu mua cổ phần) |
| 1.14 | Biên bản, quyết định xử phạt vi phạm hành chính (xây dựng, đất đai, môi trường, PCCC) | TB |

### `2_ky_thuat/` — Hồ sơ kỹ thuật & chất lượng

| # | Hồ sơ | Ưu tiên |
|---|-------|---------|
| 2.1 | Báo cáo khảo sát địa chất, địa hình | Cao |
| 2.2 | Thiết kế cơ sở + văn bản thẩm định; thiết kế kỹ thuật/bản vẽ thi công + văn bản thẩm định/phê duyệt | Cao |
| 2.3 | Giấy phép xây dựng (+ điều chỉnh) hoặc căn cứ miễn phép; thông báo khởi công | Cao |
| 2.4 | Văn bản thẩm duyệt thiết kế PCCC; biên bản/văn bản nghiệm thu PCCC (nếu có) | Cao |
| 2.5 | Biên bản thí nghiệm cọc (nén tĩnh, PDA, siêu âm/biến dạng nhỏ) | Cao |
| 2.6 | Biên bản nghiệm thu công việc, giai đoạn; kết quả thí nghiệm vật liệu (bê tông, thép) | Cao |
| 2.7 | Nhật ký thi công; bản vẽ hoàn công phần đã thi công | TB |
| 2.8 | Số liệu quan trắc lún, nghiêng (công trình & công trình lân cận) | TB |
| 2.9 | Ảnh/video hiện trạng có ngày giờ; biên bản dừng thi công (nếu có) | TB |
| 2.10 | Thoả thuận đấu nối hạ tầng (điện, nước, thoát nước, giao thông) | TB |
| 2.11 | Danh mục vật tư, thiết bị tồn kho trên công trường + chứng từ sở hữu | Thấp |

### `3_tai_chinh/` — Tài chính, thuế & công nợ

| # | Hồ sơ | Ưu tiên |
|---|-------|---------|
| 3.1 | BCTC kiểm toán 3 năm gần nhất của công ty dự án + BCTC quản trị gần nhất | Cao |
| 3.2 | Tổng mức đầu tư được duyệt; chi phí đã thực hiện luỹ kế theo hạng mục | Cao |
| 3.3 | Danh sách hợp đồng thi công/tư vấn/cung cấp: giá trị, đã nghiệm thu, đã thanh toán, **còn nợ**, bảo lãnh | Cao |
| 3.4 | Sổ chi tiết tiền thu từ khách hàng; công nợ phải trả khách hàng (phạt chậm bàn giao...) | Cao |
| 3.5 | Quyết toán thuế, biên bản thanh tra/kiểm tra thuế; xác nhận nghĩa vụ thuế của cơ quan thuế | Cao |
| 3.6 | Hợp đồng vay, trái phiếu, bảo lãnh — đặc biệt điều khoản **thay đổi chủ sở hữu** | Cao |
| 3.7 | Phương án kinh doanh/dòng tiền của Bên bán (chỉ dùng để phản biện, không dùng làm căn cứ) | TB |
| 3.8 | Chứng thư thẩm định giá (nếu có) | TB |
| 3.9 | Hợp đồng bảo hiểm công trình | Thấp |

## Lưu ý bảo mật
Data Room chứa thông tin mật của giao dịch. Không tải lên dịch vụ bên ngoài. Không đưa vào git công khai.

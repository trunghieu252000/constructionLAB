## PHÁN QUYẾT HỘI ĐỒNG — Khu dân cư Thử Nghiệm A

> Chế độ: `clarification_status = worst_case_ordered`. Data Room 0 file. Mọi dữ kiện thiếu được giả định theo hướng bất lợi nhất. Mọi số tiền là **[GIẢ ĐỊNH]** của 3 agent hoặc của Hội đồng khi chạy lại mô hình. Không có số nào là dữ liệu thật của dự án.
> Hội đồng đã chạy lại mô hình DCF của CFO (`outputs/DD_khu-dan-cu-thu-nghiem-a_20261205/models/dcf_model.py`), thay C2C 560 tỷ tạm tính bằng C2C của QC, và thêm kịch bản tiến độ thực tế. Script chạy lại nằm tạm ở `/private/tmp/claude-1708397408/s/742039027074/scratchpad/pd/rerun.py` và `/private/tmp/claude-1708397408/s/742039027074/scratchpad/pd/rerun2.py`. Main session nên chép vào `outputs/DD_khu-dan-cu-thu-nghiem-a_20261205/models/` nếu muốn giữ.

### 1. Phán quyết: NO-GO, mức tin cậy Cao (về giá và cơ cấu) / Thấp (về chất lượng thật của dự án)

**NO-GO cho giao dịch theo đúng chào giá của Bên bán: 1.200 tỷ, trả 30% khi ký, 70% sau khi sang tên vốn góp.**

Kết luận về giá đúng ở **mọi** kịch bản đã chạy. Kể cả khi mọi lời Bên bán là thật và dự án "sạch" (không nợ, đã nộp đủ tiền SDĐ, chưa bán căn nào), giá trị cũng chỉ 713–1.039 tỷ, thấp hơn 1.200 tỷ.

Khi thay C2C của QC vào mô hình CFO, giá trị hợp lý của phần vốn góp thay đổi như sau:
- Kịch bản cơ sở của CFO: 492 tỷ.
- Kịch bản cơ sở thực tế (C2C 822 tỷ, chậm 12 tháng): **208 tỷ**.
- Nếu tiền SDĐ thực tế chưa nộp: **khoảng 0**.
- Kịch bản xấu nhất: **âm 1.046 tỷ**. Mua với giá 0 đồng vẫn lỗ.

Có ba lý do không sửa được bằng điều khoản hợp đồng:
- Rủi ro thu hồi đất (L-05), kê biên/hình sự (L-01, L-08) và mua phải vỏ pháp nhân (L-07). Bên bán đang có dấu hiệu kiệt tiền, nên bồi hoàn không giới hạn mức từ họ không có giá trị.
- User chưa có bộ máy phát triển dự án (P-01).
- User chưa chứng minh được nguồn vốn đỉnh 2,2–3,2 nghìn tỷ ở kịch bản xấu nhất (P-04).

Lối mở duy nhất:
1. Không chuyển đồng nào.
2. Ký LOI không ràng buộc, 0 đồng cọc, độc quyền 90 ngày.
3. Xác minh theo mục 9.
4. Chỉ xem xét lại thành CONDITIONAL GO khi đạt toàn bộ điều kiện ở mục 2 **và** giá vốn góp theo công thức ≤ 200 tỷ.

**Phán quyết dựa trên giả định bất lợi nhất.** Các thông tin sau có thể làm thay đổi phán quyết:
- (a) Văn bản của cơ quan thuế xác nhận nghĩa vụ tiền SDĐ. Đây là biến lớn nhất: chênh 0 ↔ 208 tỷ giá trị.
- (b) Chủ trương đầu tư còn hiệu lực, tiến độ còn đủ thời gian.
- (c) Ngân hàng chấp thuận đổi chủ và xác nhận dư nợ.
- (d) 35 hợp đồng góp vốn có ngày ký và điều khoản rõ ràng.
- (e) Kết quả kiểm định móng/cọc khối TM.
- (f) Giá giao dịch thực tế khu vực. Liền kề ≥ 17–18 tỷ/căn thì giá trị lên 350–400 tỷ.
- (g) User có đối tác phát triển có kinh nghiệm và cam kết tín dụng.

**Không có thông tin nào làm 1.200 tỷ trở thành hợp lý.** Ở kịch bản cơ sở thực tế, liền kề phải bán 30,97 tỷ/căn (gấp 2,06 lần giả định) mới hoà vốn ở giá chào.

### 2. Điều kiện tiên quyết (CP)

**2a. Cổng 0: trước khi ký bất kỳ văn bản ràng buộc nào hoặc chuyển bất kỳ khoản tiền nào**
1. LOI ghi rõ: không ràng buộc, 0 đồng cọc, độc quyền ≤ 90 ngày.
2. Bên bán cho kiểm định độc lập hiện trường và chịu hoặc chia chi phí kiểm định. Đây là deal-breaker 1 của QC.
3. Bên bán nộp ≥ 80% hồ sơ ưu tiên Cao trong 30 ngày: 1.1–1.10, 1.13, 2.1–2.6, 3.1–3.6 theo `project_data/README.md`. Không đạt thì dừng. Chi phí chìm lúc đó ≤ 1 tỷ.
4. Bên bán cam kết vận hành trong thời gian độc quyền:
   - không ký hợp đồng khách hàng mới;
   - không vay thêm;
   - không chuyển tiền cho bên liên quan;
   - không di dời vật tư/thiết bị;
   - duy trì bảo vệ và bảo hiểm công trường. Khoảng trống này chưa agent nào đưa vào: C-12 nằm ở QC nhưng cam kết vận hành của CFO chỉ phủ phần tài chính.
5. HĐQT User phê duyệt nội bộ trần giá (walk-away), ngân sách thẩm định và mô hình triển khai (P-07).

**2b. Trước khi ký SPA**
| CP | Nội dung | Nguồn |
|---|---|---|
| S-1 | Đồng nhất chủ thể: chủ trương đầu tư, quyết định giao đất, GCN, GPXD đều đứng tên Công ty TNHH Dự án Thử Nghiệm A. Bên bán sở hữu 100% vốn góp, không cầm cố, không tranh chấp, không có BCC/hợp tác với bên thứ ba | L-07, L-13 |
| S-2 | Chủ trương đầu tư còn hiệu lực, tiến độ còn ≥ 36 tháng, không có quyết định xử lý chậm tiến độ/thu hồi | L-05 |
| S-3 | Tra cứu sạch: đăng ký biện pháp bảo đảm, toà án, thi hành án, ghi chú ngăn chặn tại văn phòng đăng ký đất đai, cổng trái phiếu, CIC | L-08, F-11 |
| S-4 | Báo cáo kiểm định độc lập (PDA/nén tĩnh cọc TM, khoan lõi, ăn mòn), đo đạc khối lượng, thẩm tra C2C. Giá được tính lại trên C2C đã thẩm tra | C-01, C-02, C-03 |
| S-5 | Đối chiếu nguồn và sử dụng vốn: 300 tỷ vay + 90 tỷ khách + vốn chủ so với khoảng 108 tỷ giá trị thi công (QC) và số tiền SDĐ đã nộp. Có sao kê ngân hàng | F-11, L-02 (khe hở mới, xem mục 3) |
| S-6 | User có: GĐ phát triển dự án đã bổ nhiệm; mô hình triển khai đã chọn; thư cam kết tín dụng có điều kiện; nguồn vốn ≥ peak funding Xấu + 15% | P-01, P-02, P-04, F-05 |

**2c. Trước từng đợt thanh toán**
| Đợt | Điều kiện giải ngân | % giá | Nhận tiền |
|---|---|---|---|
| Cọc | Ký SPA. Tiền vào tài khoản phong toả tại ngân hàng do User chọn. Hoàn 100% kèm phạt cọc nếu CP không đạt trước long-stop (6–9 tháng) | 2% | Escrow |
| 1 | Đạt đủ các CP sau: cơ quan thuế xác nhận nghĩa vụ đất (L-02/F-03); ngân hàng chấp thuận đổi chủ, có xác nhận dư nợ (payoff letter) và cam kết giải chấp theo căn (L-03/F-06); 35 hợp đồng khách hàng đã thanh lý hoặc chuyển đổi có xác nhận từng khách (L-01/F-04); nhà thầu cũ đã thanh lý, bàn giao hồ sơ và công trường (C-04); bring-down tra cứu ngăn chặn | 20% | **Trả thẳng** cho NSNN / ngân hàng / khách hàng thay Bên bán |
| 2 | Đăng ký thay đổi chủ sở hữu; bàn giao con dấu, tài khoản, hồ sơ gốc, công trường; ký TSA | 15% | Bên bán |
| 3 | Văn bản xác nhận đã hoàn thành nghĩa vụ đất, gồm cả NOXH | 15% | Bên bán |
| 4 | Văn bản đủ điều kiện bán nhà hình thành trong tương lai, đã giải chấp căn đầu tiên | 15% | Bên bán |
| Holdback | Giữ 36 tháng, giải toả 50% ở tháng 18 nếu không có khiếu nại. Bù trừ bồi hoàn thuế, khách hàng, nhà thầu, bên liên quan, khuyết tật móng TM | 33% | Escrow |

Mốc 3 hoặc mốc 4 trễ so với lịch cam kết thì phần giá còn lại giảm **8–10 tỷ/tháng**. Con số này lấy từ mô hình chạy lại: chậm 12 tháng làm giảm 94,9 tỷ giá trị, tức khoảng 7,9 tỷ/tháng. CFO đã đề xuất khoảng 10 tỷ/tháng.

**2d. Giá và cơ cấu hợp nhất**
- **Không đưa con số giá trước khi có dữ liệu xác minh.** Dùng công thức completion accounts của CFO (mục 7a của CFO):
  - Neo EV "sạch" theo kịch bản cơ sở thực tế: **khoảng 713 tỷ** (C2C 822 tỷ, chậm 12 tháng).
  - Trừ đồng-đổi-đồng: dư nợ thực tế, tiền SDĐ còn phải nộp kèm tiền chậm nộp, 100% tiền khách đã thu kèm chênh lệch giá khoá, nợ nhà thầu, thuế truy thu, NOXH.
- Mức minh hoạ nếu lời Bên bán đúng hoàn toàn: vốn góp **208 tỷ** (NPV = 0 ở hurdle 15%).
  - Mở đàm phán **100–150 tỷ**. Ở 150 tỷ: NPV +56,7 tỷ, peak 1.108 tỷ.
  - **Trần 200 tỷ**: ở mức này NPV +7,9 tỷ, gần như không có biên an toàn.
  - Vượt 200 tỷ chỉ khi có ≥ 20 giao dịch thực tế chứng minh liền kề ≥ 17,3 tỷ/căn (ứng với giá trị 350 tỷ).
- **Tách khối TM khỏi giá cố định, trả bằng earn-out** theo doanh thu bán TM thực tế. Đây là chỗ C-03 (móng/cọc) gặp F-12 (khó hấp thụ). Móng không đạt thì earn-out về 0, không phải tranh chấp escrow.
- Holdback 33% của giá 150–200 tỷ chỉ khoảng 50–66 tỷ, không đủ phủ nghĩa vụ ẩn. Vì vậy **bắt buộc** thêm:
  - bồi hoàn không giới hạn mức cho nhóm cốt lõi: đất, tiền SDĐ, hợp đồng khách hàng, thuế trước closing, bảo lãnh ẩn, khuyết tật móng TM 5 năm;
  - bảo lãnh của công ty mẹ hoặc cổ đông Bên bán, hoặc cầm cố tài sản khác;
  - MAC và long-stop.

### 3. Mâu thuẫn và khoảng trống giữa các báo cáo (và cách đã xử lý)

| # | Mâu thuẫn / khoảng trống | Legal | QC | CFO | Phân xử của Hội đồng | Ảnh hưởng |
|---|---|---|---|---|---|---|
| 1 | Cost-to-complete | n/a | 639 / 822 / 1.108 tỷ | 560 tỷ tạm (Xấu ×1,15 = 644; Xấu nhất ×1,30 = 728) | **Dùng số của QC.** CFO tự ghi "chờ QC thay số". Chạy lại thay `cost_mult`, không cộng thêm +15%/+30% của CFO, vì C2C của QC đã gồm dự phòng 10/15/20% và gia cố phần cũ | Giá trị: 492 → **435** (QC Cơ sở) → **303** (QC Xấu). Xấu nhất: −821 → **−1.046**. Peak ở giá chào: 1.884 → 1.953–2.114; Xấu nhất 2.870 → **3.212**. Quy tắc "100 tỷ C2C ≈ −72 tỷ" của CFO khớp với kết quả chạy lại |
| 2 | Giá trị đã thi công | n/a | 108 tỷ; hạ tầng giả định **0%** | 177,6 tỷ; hạ tầng giả định **40%** đã làm (30 tỷ) | **Dùng số của QC.** CFO ghi nhận 30 tỷ hạ tầng đã làm mà không có bằng chứng, trái nguyên tắc worst-case | Đã nằm trong C2C của QC. Làm rộng khoảng hụt nguồn/sử dụng vốn (mục 12) |
| 3 | Tiền SDĐ | 400 tỷ (25.000 m² × 16 tr) + 80 tỷ chậm nộp = 480 | n/a | 345 tỷ (12.000 m² đất ở × 25 tr + 3.000 m² TMDV × 15 tr); worst 524 | **Dùng cấu trúc của CFO, trần 524 tỷ.** 25.000 m² đất ở thương phẩm không khớp 120 lô liền kề (~208 m²/lô), trong khi 12.000 m² khớp lô 100 m². Cả hai đều là [GIẢ ĐỊNH]. Số thật chỉ có từ quyết định giá đất và xác nhận của cơ quan thuế | Exposure hợp nhất tiền SDĐ: 103,5 (lời Bên bán) / 345 (chưa nộp) / **524 tỷ** (worst). Bỏ số 480 của Legal để tránh hai số cho một rủi ro |
| 4 | NOXH và hạ tầng xã hội | NOXH 75 tỷ (20% × 25.000 m² × 15 tr) | Hạ tầng xã hội 0 / 15 / 40 tỷ | NOXH 60 tỷ (20% × 12.000 m² × 25 tr) | **Hai nghĩa vụ khác bản chất, không trùng.** NOXH là quỹ đất hoặc tiền nộp thay; hạ tầng xã hội là xây rồi bàn giao. 40 tỷ của QC **đã nằm trong C2C Xấu nhất**, không cộng lại. NOXH dùng 60 tỷ trong mô hình, trần 75 tỷ | Thay 60 bằng 75 trong Xấu nhất: giá trị −1.046,4 → −1.061,2 tỷ. Không đổi phán quyết |
| 5 | Cọc / escrow | Cọc 3–5%; holdback 20–30%, 24–36 tháng; escrow khách hàng ≥ 135 tỷ; escrow SDĐ 5 năm | Cọc ≤ 5%; escrow kỹ thuật 183 tỷ + escrow móng TM 85 tỷ | Cọc 2%; escrow 23% (92 tỷ ở giá 400) | **Cọc 2%, chỉ khi ký SPA; giai đoạn LOI 0 đồng.** Tổng các escrow ba agent đề xuất (135 + 183 + 85 + SDĐ) **lớn hơn toàn bộ giá hợp lý**, nên escrow không thể là cơ chế bảo vệ chính. Thay bằng 3 lớp: (i) biến ẩn số thành số đã xác minh trước khi ký và trừ đồng-đổi-đồng; (ii) trả thẳng cho chủ nợ; (iii) holdback 33% kèm bồi hoàn có tài sản bảo đảm. Escrow kỹ thuật 183 tỷ của QC được thay bằng việc định giá trên C2C Xấu (822 tỷ) cộng earn-out khối TM | Xem mục 2c, 2d |
| 6 | Nghĩa vụ 35 khách hàng | 135 tỷ (hoàn tiền + bồi thường); CP: Bên bán thanh lý trước closing | 20 tỷ (spec + phạt) | PV −134,9 tỷ (giao căn theo giá khoá 80%); worst 373,8 tỷ | **Hai cách xử lý loại trừ nhau, không cộng.** Hoặc hoàn tiền (khoảng 135 tỷ tiền mặt, nhưng 35 căn được bán lại theo giá thị trường), hoặc giao căn (mất doanh thu theo cách CFO mô hình). CFO mô hình theo cách "giao căn", ngược với CP "thanh lý" của Legal. **Chọn hướng của Legal làm CP**: thanh lý hoặc chuyển đổi hợp lệ có xác nhận từng khách. Công thức giá trừ 100% tiền đã thu cộng chênh lệch giá khoá | Exposure worst hợp nhất dùng 373,8 tỷ của CFO. 135 tỷ của Legal chỉ dùng để định cỡ khoản trả thẳng cho khách |
| 7 | Tiến độ | L-12, L-15: mỗi thủ tục +3–6 tháng; điều kiện bán phụ thuộc giải chấp, tiền SDĐ | Kiểm định 10–12 tuần; PCCC/thiết kế lại 6–9 tháng; Xấu nhất 36–42 tháng | Cơ sở: thi công lại Q2, mở bán liền kề Q4 (tháng 10–12) | **Lịch cơ sở của CFO không khả thi** với CĐT chưa có kinh nghiệm (xem mục 6). Kịch bản "+12 tháng" phải là **cơ sở thực tế** | Giá trị 303 → **208 tỷ**. Chậm 24 tháng: 125 tỷ |
| 8 | Nợ nhà thầu | n/a (L-06 không lượng hoá) | 54–60 tỷ, ngoài C2C | 30 / 53 / 80 tỷ | **Dùng 30 / 80 của CFO.** QC đã loại khỏi C2C, nên không tính trùng | Không đổi |
| 9 | Lãi vay | n/a | 10%/năm, 2,5 tỷ/tháng | 11%/năm | Dùng 11% (bất lợi hơn) | Không đáng kể |
| 10 | "Tổng vốn cần" | > 2.100 tỷ (giá + 990) | ≈ 2.600 tỷ (giá + C2C + nợ) | Peak 1.884 / 2.309 / 2.870 tỷ | Ba con số đo ba thứ khác nhau. **Dùng peak funding từ mô hình chạy lại**: ở giá chào, thực tế 2.159 tỷ, xấu nhất 3.212 tỷ; ở giá 200 tỷ, thực tế 1.159 tỷ, xấu nhất 2.212 tỷ | Dùng cho P-04 |
| 11 | Exposure cộng dồn | L-05, L-07, L-08 mỗi phát hiện 1.200 tỷ (= giá) | Tổng hợp = chênh C2C 469,3 tỷ | F-01 = 1.960,8 tỷ (NPV); F-05 = 2.869,8 tỷ là **nhu cầu vốn, không phải lỗ** | **Không được cộng cột `financial_exposure_vnd`.** Con số hợp nhất duy nhất cho "thiệt hại tối đa" là **NPV ở giá chào, kịch bản Xấu nhất chạy lại = −2.179,5 tỷ**. Peak funding là chỉ số riêng | Ghi chú cho excel-assistant |
| 12 | **Khe hở mới: đối chiếu nguồn và sử dụng vốn** | L-02 "đã nộp 70%" | Đã thi công khoảng 108 tỷ | F-11: huy động ≥ 390 tỷ | Không agent nào nối hai đầu. Nếu Bên bán thật sự nộp 70% × 345 = 241,5 tỷ, thì 108 + 241,5 + chi phí chung ≈ 390 tỷ, **khớp**. Nếu tiền SDĐ chưa nộp, **khoảng 280 tỷ không giải trình được**, tức đã rò sang bên liên quan. Kịch bản xấu nhất của CFO cộng **cả hai** (SDĐ chưa nộp và 90 tỷ đã tiêu). Điều đó chỉ nhất quán nếu có rò rỉ lớn | Phép thử rẻ nhất cho lời "đã nộp 70%": chỉ cần sao kê và BCTC. Nâng điểm L-08, F-11 |
| 13 | **Khe hở: giải chấp và điều kiện bán** | L-03, L-12 | n/a | Mô hình trả 50% nợ khi mở bán, mặc nhiên ngân hàng giải chấp theo căn | Lịch trả nợ trong mô hình là giả định chưa có ngân hàng đồng ý. Không có cam kết giải chấp theo căn thì không mở bán được, nên toàn bộ dòng tiền bán hàng lùi lại | Đưa vào CP đợt 1 |
| 14 | **Khe hở: Luật XD 135/2025 và đổi chủ** | L-11 | C-06, C-13 | Không có trong lịch | Đổi chủ sở hữu thường kéo theo điều chỉnh thiết kế, tức phải làm thủ tục theo luật mới và NĐ 2026. Thời gian này không có trong lịch của CFO | Đã tính trong lịch thực tế (+4–9 tháng trước khi thi công lại) |
| 15 | **Khe hở: khách hàng và cộng đồng** | L-01 (pháp lý) | C-11 (spec), C-10 (nhà lân cận) | F-04 (giá khoá, phạt) | Không ai sở hữu **quan hệ** với 35–45 khách và cư dân lân cận. Hạn bàn giao có thể đã qua, nên phạt đang chạy từng ngày | P-06 |
| 16 | **Khe hở: cấu trúc giao dịch** | L-14 (nếu phải chuyển nhượng dự án) | n/a | F-10: mua vốn góp không được nâng cơ sở thuế; premium không được khấu trừ | Chưa agent nào so sánh mua vốn góp với chuyển nhượng dự án (asset deal). Asset deal sạch nghĩa vụ ẩn và được tính giá mua vào chi phí, nhưng cần quyết định cho phép, User phải đủ điều kiện kinh doanh BĐS và vốn chủ tối thiểu, và thời gian dài hơn | Câu hỏi mở số 7. Cần tư vấn thuế và pháp lý so sánh trong 60 ngày |
| 17 | Lỗi nhỏ | | | Bảng 4d có số "−1.184.644.261,279" sai dấu phân cách. Giá trị "sạch" CFO tính 1.038,7 tỷ, Hội đồng chạy lại được 1.020,2 tỷ (khác cách loại nợ nhà thầu/khách hàng) | Không trọng yếu | Excel-assistant giữ nguyên văn, ghi chú |

**Bảng giá trị hợp lý của phần vốn góp sau khi chạy lại (tỷ VNĐ, hurdle 15%):**
| Kịch bản | C2C | Trễ | Giá trị hợp lý | NPV @1.200 | Peak @1.200 | NPV @200 | Peak @200 |
|---|---|---|---|---|---|---|---|
| CFO cơ sở (gốc) | 560 | 0 | 492,1 | −690,9 | 1.883,7 | n/a | n/a |
| C2C QC Cơ sở | 639 | 0 | 435,1 | −746,5 | 1.953,2 | n/a | n/a |
| C2C QC Xấu | 822 | 0 | 303,0 | −875,5 | 2.114,4 | n/a | n/a |
| **Cơ sở thực tế** (C2C QC Xấu, +12 tháng) | 822 | 12 | **208,1** | −968,0 | 2.158,5 | +7,9 | 1.158,5 |
| Cơ sở thực tế + SDĐ 100% chưa nộp | 822 | 12 | **≈ 0** | −1.171,2 | 2.395,2 | n/a | n/a |
| Như trên + ngân hàng đòi nợ trước hạn | 822 | 12 | −48,6 | −1.218,5 | 2.500,8 | n/a | n/a |
| CFO Xấu + C2C QC Xấu | 822 | 12 | −176,5 | −1.339,4 | 2.466,1 | n/a | n/a |
| **CFO Xấu nhất + C2C QC Xấu nhất** | 1.108 | 24 | **−1.046,4** | **−2.179,5** | **3.212,2** | −1.209,3 | 2.212,2 |

### 4. Điều chỉnh điểm rủi ro (id | điểm cũ → mới | lý do)

| id | Cũ (K×T) | Mới (K×T) | Lý do |
|---|---|---|---|
| L-04 | 20 (4×5) | **25 (5×5)** | Cùng rủi ro với F-02 (25). Cơ cấu 30/70 là dữ kiện duy nhất có thật (lời chào của Bên bán). Bên bán đã tiêu 90 tỷ tiền khách và đang nợ 300 tỷ, nên khả năng không thu hồi được 360 tỷ là gần chắc chắn |
| F-03 | 20 (4×5) | **25 (5×5)** | Thống nhất với L-02 (25), vì đây là cùng một rủi ro. Không có một chứng từ nào. Theo `worst_case_ordered` thì coi như chưa nộp |
| L-08 | 15 (3×5) | **20 (4×5)** | Khe hở số 12: nếu tiền SDĐ chưa nộp thì khoảng 280 tỷ không giải trình được. Cộng với hợp đồng góp vốn, đây là mô thức điển hình dẫn tới tố giác và kê biên |
| F-11 | 12 (3×4) | **16 (4×4)** | Giá trị thi công theo QC (108 tỷ) thấp hơn số CFO dùng (177,6 tỷ), nên khoảng hụt nguồn/sử dụng vốn tăng từ khoảng 212 lên khoảng 282 tỷ |
| L-11 | 12 (3×4) | **16 (4×4)** | Thống nhất với C-06 (16). Dừng thi công dài, đổi chủ sở hữu và chuyển tiếp Luật XD 135/2025 làm khả năng phải điều chỉnh GPXD/thiết kế cao |
| L-12 | 12 (4×3) | **16 (4×4)** | Theo lịch thực tế, mở bán chậm ≥ 9–12 tháng, mất khoảng 95 tỷ giá trị (≈ 46% giá trị cơ sở thực tế), cộng peak funding > 2.100 tỷ ở giá chào. Tác động 3 là đánh giá thấp |
| F-07 | 16 (4×4) | **20 (5×4)** | Lịch cơ sở của CFO (thi công lại Q2, mở bán Q4) không khả thi (mục 6), nên chậm so với mô hình gần như chắc chắn |
| F-05 | 20 (4×5) | **25 (5×5)** | Với C2C của QC, peak ở giá chào là 2.159–3.212 tỷ. Không có bằng chứng nào về nguồn vốn của User |
| L-14 | 9 (3×3) | **12 (3×4)** | User không đủ vốn chủ thì phương án bù đắp là liên doanh hoặc bơm vốn: pha loãng và chậm 6–12 tháng. Tác động lớn hơn mức 3 |
| F-01 | 25 | 25 (giữ) | Cập nhật `financial_exposure_vnd`: NPV ở giá chào, Xấu nhất chạy lại = 2.179.500.000.000 (thay 1.960.812.750.345) |
| C-02 | 25 | 25 (giữ) | Hội đồng chấp nhận C2C của QC làm số chuẩn |

**Không hạ điểm phát hiện nào.** Data Room 0 file nên không có bằng chứng để hạ. C-08 (15) và C-12 (9) có exposure nhỏ, nhưng giữ nguyên vì đã nằm trong C2C, không cộng thêm.

### 5. Phát hiện năng lực triển khai (YAML, mã P-xx)

> Exposure của nhóm P **chồng lấn** với F-05, F-07, C-02, nên không cộng dồn.

```yaml
- id: P-01
  domain: Triển khai
  title: "User không có bộ máy phát triển dự án: thiếu GĐ dự án, chỉ huy trưởng/owner's rep kỹ thuật, QS, pháp chế BĐS-đất đai, kế toán dự án, kinh doanh/CSKH"
  description: "User chưa từng phát triển BĐS và không cung cấp thông tin nhân sự, nên theo worst-case coi như bằng 0. Đây không phải 'làm tiếp' mà là cứu một dự án đã dừng, phải xử lý cùng lúc 6 mặt trận: 35–45 khách hàng góp vốn, đàm phán ngân hàng, quyết toán tiền SDĐ, kiểm định/gia cố móng TM, điều chỉnh GPXD và PCCC theo Luật XD 135/2025, đấu thầu lại và mở bán. Cả ba báo cáo đều giao việc cho 'User (Ban QLDA thuê ngoài)', nhưng ban đó chưa tồn tại. Thuê ngoài không thay được việc phải có người phía chủ đầu tư đủ năng lực giám sát người được thuê."
  evidence: "KHÔNG CÓ TÀI LIỆU về nhân sự/năng lực của User (outputs/DD_khu-dan-cu-thu-nghiem-a_20261205/00_cong_thong_tin.md chỉ nêu dữ kiện dự án); owner của C-01, C-12 trong 02_construction_qc.md"
  legal_basis: "Luật Xây dựng 135/2025/QH15 và NĐ 207/2026/NĐ-CP: điều kiện năng lực chủ đầu tư/ban QLDA, chỉ huy trưởng, giám sát [CẦN XÁC MINH điều khoản]; Luật KD BĐS 29/2023/QH15: điều kiện doanh nghiệp kinh doanh BĐS [CẦN XÁC MINH]"
  likelihood: 5
  impact: 5
  worst_case: "Tuyển chậm, chọn sai tư vấn/nhà thầu, ra quyết định sai ở giai đoạn kiểm định và thiết kế lại. Thủ tục kéo thêm 12–24 tháng, hết vốn và dự án dừng lần hai. Chỉ riêng chậm 24 tháng đã làm giá trị giảm 178,1 tỷ (chạy lại: 303,0 → 124,9 tỷ), chưa kể vượt chi phí."
  financial_exposure_vnd: 178100000000
  mitigation: "Trước khi ký SPA, bổ nhiệm GĐ phát triển dự án làm owner's rep, báo cáo trực tiếp HĐQT. Yêu cầu: đã bàn giao ≥ 1 dự án nhà ở thấp tầng ≥ 100 căn và ≥ 1 công trình ≥ 9 tầng có nghiệm thu PCCC. Đến closing phải đủ 6 vị trí lõi. Chi phí khoảng 12–20 tỷ/năm [GIẢ ĐỊNH]; G&A 12 tỷ/năm trong mô hình CFO chỉ vừa đủ."
  deal_protection: "Không có điều khoản SPA nào thay được năng lực. Điều kiện nội bộ: không ký SPA trước khi bổ nhiệm GĐ dự án và luật sư BĐS độc lập. Long-stop ≥ 6–9 tháng để đủ thời gian tuyển."
  owner: "HĐQT User + project-director"

- id: P-02
  domain: Triển khai
  title: "Chưa chọn mô hình triển khai; tự quản lý là phương án rủi ro nhất cho một CĐT chưa có kinh nghiệm"
  description: "Bốn phương án: (a) Tự quản lý (tự lập Ban QLDA, chia gói thầu): phí thấp nhất, khoảng 2–3% C2C, nhưng User gánh toàn bộ rủi ro phối hợp, chi phí và tiến độ. Không phù hợp. (b) Thuê tư vấn QLDA (PMC) cộng owner's rep: phí 2–4% C2C, khoảng 16–33 tỷ trên C2C 822 tỷ. PMC không chịu rủi ro chi phí và vẫn cần người của User giám sát PMC. (c) Tổng thầu Design & Build/EPC giá trọn gói cho phần xây mới (80 căn, TM tầng 4–9 và hoàn thiện, hạ tầng): phụ phí rủi ro 8–15%, khoảng 55–110 tỷ, đổi lại chốt được giá và tiến độ. Tổng thầu sẽ KHÔNG nhận trách nhiệm cho phần đã thi công, nên gói khắc phục phần cũ phải tách riêng sau kiểm định. (d) Liên doanh hoặc hợp đồng quản lý phát triển (DM) với chủ đầu tư có kinh nghiệm: phí 3–5% GDV hoặc chia 20–40% lợi nhuận. Đối tác lo pháp lý, bán hàng, quan hệ cơ quan nhà nước; User đóng vai bên vốn. Khuyến nghị: (d) + (c), tối thiểu (b) + (c)."
  evidence: "KHÔNG CÓ TÀI LIỆU về kế hoạch triển khai của User; mức phí là [GIẢ ĐỊNH] tham chiếu thị trường, chưa có nguồn trong KB"
  legal_basis: "NĐ 210/2026/NĐ-CP về hợp đồng xây dựng (EPC/D&B) [CẦN XÁC MINH]; Luật XD 135/2025/QH15 về hình thức tổ chức QLDA [CẦN XÁC MINH]"
  likelihood: 4
  impact: 4
  worst_case: "User tự quản lý. Phát sinh vượt từ C2C Cơ sở lên Xấu (+183 tỷ, theo QC), thêm tranh chấp giữa nhà thầu mới và phần kết cấu cũ không ai chịu trách nhiệm."
  financial_exposure_vnd: 183100000000
  mitigation: "Trong 60 ngày: RFP cho PMC; tiếp xúc 2–3 chủ đầu tư có kinh nghiệm để thăm dò JV/DM; xin báo giá D&B sơ bộ sau khi có kết quả kiểm định. Đưa phí mô hình được chọn vào mô hình CFO."
  deal_protection: "Định giá với C2C đã cộng phí của mô hình được chọn. Bên bán bồi hoàn khuyết tật phần cũ (C-01, C-03), vì tổng thầu mới sẽ không bảo hành phần này."
  owner: "HĐQT User + GĐ dự án (P-01)"

- id: P-03
  domain: Triển khai
  title: "Chưa có cơ chế chuyển giao từ Bên bán: hồ sơ gốc, nhân sự chủ chốt, quan hệ với cơ quan quản lý, thoả thuận dịch vụ chuyển tiếp (TSA)"
  description: "Bên bán có dấu hiệu kiệt tiền và nhận tiền xong sẽ không còn động lực hỗ trợ. Những người hiểu hồ sơ tiền SDĐ, GPMB, GPXD và từng khách hàng thường là nhân sự cũ của công ty dự án. Hồ sơ lưu trữ có thể thất lạc khi chuyển thẩm quyền sang chính quyền 2 cấp (L-15). Nhà thầu cũ có thể giữ hồ sơ hoàn công (C-04). Không có TSA thì mỗi thủ tục với cơ quan kế thừa chậm thêm 3–6 tháng."
  evidence: "KHÔNG CÓ TÀI LIỆU; L-15, C-04 trong 01_legal.md, 02_construction_qc.md"
  legal_basis: "Không áp dụng trực tiếp (thoả thuận dân sự trong SPA); Bộ luật Dân sự 91/2015/QH13 [CẦN XÁC MINH]"
  likelihood: 4
  impact: 4
  worst_case: "Thiếu hồ sơ gốc khiến tiền SDĐ, GCN, nghiệm thu phải làm lại từ đầu. Chậm khoảng 6 tháng, mất khoảng 48 tỷ giá trị (≈ 8 tỷ/tháng theo mô hình chạy lại) [GIẢ ĐỊNH]."
  financial_exposure_vnd: 48000000000
  mitigation: "Lập danh mục hồ sơ gốc phải bàn giao tại closing. Phỏng vấn nhân sự chủ chốt trong giai đoạn thẩm định. Ký thoả thuận giữ chân 2–4 người (GĐ dự án cũ, kế toán, phụ trách pháp lý) 12–18 tháng."
  deal_protection: "TSA 12–18 tháng: Bên bán có nghĩa vụ cung cấp người, tài liệu, làm việc cùng cơ quan nhà nước. Gắn giải toả holdback với việc thực hiện TSA. Bàn giao hồ sơ gốc là điều kiện của thanh toán đợt 2."
  owner: "Luật sư bên mua + GĐ dự án"

- id: P-04
  domain: Triển khai
  title: "Năng lực tài chính của User chưa được chứng minh trước peak funding 2,2–3,2 nghìn tỷ (worst-case, đã gồm chậm 24 tháng)"
  description: "Mô hình chạy lại cho peak funding như sau. Ở giá chào 1.200 tỷ: thực tế 2.158,5 tỷ (quý 11, khoảng tháng 33); Xấu nhất (C2C 1.108 tỷ, chậm 24 tháng) 3.212,2 tỷ. Ở giá đề xuất 200 tỷ: thực tế 1.158,5 tỷ; Xấu nhất 2.212,2 tỷ (quý 15, khoảng tháng 45). Cộng 15% dự phòng thì User phải chứng minh khoảng 2.544 tỷ (giá 200) hoặc khoảng 3.694 tỷ (giá chào). Ngân hàng cho vay dự án BĐS thường đòi chủ đầu tư có kinh nghiệm và vốn chủ đối ứng [CẦN XÁC MINH]. Với người mới, khả năng được cấp hạn mức đủ lớn là thấp, hoặc phải kèm bảo lãnh công ty mẹ (P-08)."
  evidence: "KHÔNG CÓ kế hoạch nguồn vốn của User; mô hình chạy lại (/private/tmp/claude-1708397408/s/742039027074/scratchpad/pd/rerun.py, rerun2.py) trên outputs/DD_khu-dan-cu-thu-nghiem-a_20261205/models/dcf_model.py"
  legal_basis: "Luật Đất đai 31/2024/QH15, NĐ 102/2024/NĐ-CP: điều kiện năng lực tài chính/vốn chủ sở hữu nhà đầu tư [CẦN XÁC MINH tỷ lệ]; Luật KD BĐS 29/2023/QH15 [CẦN XÁC MINH]"
  likelihood: 5
  impact: 5
  worst_case: "Hết vốn quanh tháng 33–45. Thi công dừng lần hai, phạt chậm bàn giao tăng, ngân hàng xử lý tài sản thế chấp, User bán tháo dự án dở dang với chiết khấu sâu."
  financial_exposure_vnd: 2212200000000
  mitigation: "Trước khi ký SPA: kế hoạch nguồn vốn theo quý cho kịch bản Xấu nhất + 15%; thư cam kết tín dụng có điều kiện; nghị quyết HĐQT/ĐHĐCĐ về mức vốn chủ đối ứng. Exposure ở đây là nhu cầu vốn, không phải lỗ."
  deal_protection: "CP tài chính của bên mua (financing condition): rút lui và hoàn cọc nếu ngân hàng không cấp tín dụng. Lịch thanh toán theo mốc (mục 2c) để giảm vốn đỉnh sớm."
  owner: "HĐQT/CFO User"

- id: P-05
  domain: Triển khai
  title: "Lộ trình ngầm định của User (trả 70% ngay sau sang tên, coi 35 khách là đầu ra sẵn) lệch xa lộ trình thực tế 42–60 tháng tới GCN"
  description: "Cơ cấu 30/70 ngầm định closing trong khoảng 1 quý. Mô hình CFO cho thi công lại ở Q2 và mở bán liền kề ở Q4. Thực tế với CĐT mới: ký SPA tháng 3–4, closing tháng 8–12, thi công lại tháng 12–18, đủ điều kiện bán liền kề tháng 15–24, bàn giao liền kề tháng 30–42, GCN cho người mua tháng 42–60 (chi tiết ở mục 6)."
  evidence: "KHÔNG CÓ lộ trình pháp lý/thi công trong project_data/; L-12, L-15, C-02 (mục 5), F-07"
  legal_basis: "Luật KD BĐS 29/2023/QH15 (điều kiện bán nhà hình thành trong tương lai); Luật XD 135/2025/QH15 (chuyển tiếp); Luật PCCC&CNCH 55/2024/QH15 [CẦN XÁC MINH toàn bộ]"
  likelihood: 5
  impact: 4
  worst_case: "Chậm 24 tháng so với mô hình: giá trị giảm 178,1 tỷ. Phạt chậm bàn giao cho 35–45 khách tiếp tục tăng. Tiến độ dự án bị xử lý theo L-05."
  financial_exposure_vnd: 178100000000
  mitigation: "Lập lộ trình thủ tục theo từng cơ quan kế thừa (sau sắp xếp 2 cấp), có thời gian thực tế tại địa phương. Định giá theo lịch thực tế, không theo lịch của Bên bán."
  deal_protection: "Giảm giá 8–10 tỷ/tháng cho phần còn lại khi mốc 3 hoặc mốc 4 trễ. Long-stop. Earn-out khối TM."
  owner: "GĐ dự án + luật sư bên mua"

- id: P-06
  domain: Triển khai
  title: "Quan hệ khách hàng và cộng đồng: 35–45 khách góp vốn, cư dân lân cận, truyền thông tiêu cực; User không có bộ phận xử lý"
  description: "Khách góp vốn có thể đã quá hạn bàn giao (C-11), có giá khoá thấp (F-04) và hợp đồng có nguy cơ vô hiệu (L-01). Khi biết dự án đổi chủ, họ thường lập nhóm, đòi tiền hoặc đòi tiến độ, gửi đơn tới cơ quan nhà nước và báo chí. Việc đó kích hoạt thanh tra và có thể dẫn tới kê biên (L-08). Nhà lân cận có thể đã nứt lún do thi công cọc (C-10). Không agent nào sở hữu mảng quan hệ này. User không có CSKH, pháp chế hay truyền thông khủng hoảng cho BĐS."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 1.8, 1.10, 2.8, 3.4); L-01, C-10, C-11, F-04"
  legal_basis: "Luật KD BĐS 29/2023/QH15; Bộ luật Dân sự 91/2015/QH13 (bồi thường) [CẦN XÁC MINH]"
  likelihood: 4
  impact: 4
  worst_case: "Khách chặn công trường, gửi đơn tập thể. Báo chí đưa tin 'dự án đổi chủ, khách mất tiền'. Cơ quan chức năng tạm dừng thủ tục. Phạt chậm bàn giao 55,5 tỷ (worst của CFO), cộng thêm chậm tiến độ chưa lượng hoá."
  financial_exposure_vnd: 55500000000
  mitigation: "Trong thẩm định: gửi thư xác nhận độc lập tới từng khách; khảo sát và chụp ảnh hiện trạng nhà lân cận; đọc báo chí và mạng xã hội. Sau closing: kịch bản truyền thông, một đầu mối CSKH, gặp khách hàng có luật sư tham dự."
  deal_protection: "CP: thanh lý/chuyển đổi hợp đồng có xác nhận từng khách (L-01). Bồi hoàn không giới hạn mức cho khiếu nại phát sinh trước closing. Bên bán phối hợp đối thoại khách hàng theo TSA."
  owner: "GĐ dự án + luật sư bên mua + bộ phận kinh doanh/CSKH (chưa có)"

- id: P-07
  domain: Triển khai
  title: "Quy trình ra quyết định của User dễ bị khai thác: Data Room trống, 30% trả khi ký, áp lực thời gian; chưa có trần giá và cơ chế phê duyệt nội bộ"
  description: "Bên bán chào 1.200 tỷ và đòi 360 tỷ khi ký mà không mở Data Room. Đây là kỹ thuật tạo áp lực nhắm vào bên mua thiếu kinh nghiệm. User là công ty cổ phần, nên giao dịch cỡ này có thể cần ĐHĐCĐ phê duyệt (ngưỡng tỷ lệ trên tổng tài sản theo Luật DN) và phải công bố thông tin nếu là công ty đại chúng [CẦN XÁC MINH]. Chưa có trần giá được HĐQT duyệt. Chưa có người nội bộ đủ chuyên môn để phản biện tư vấn. Báo cáo của Hội đồng này dựa hoàn toàn trên giả định, nên không được dùng làm số đàm phán."
  evidence: "outputs/DD_khu-dan-cu-thu-nghiem-a_20261205/00_cong_thong_tin.md (cơ cấu 30/70, Data Room trống)"
  legal_basis: "Luật Doanh nghiệp 59/2020/QH14: thẩm quyền HĐQT/ĐHĐCĐ phê duyệt giao dịch, giao dịch với người có liên quan [CẦN XÁC MINH điều khoản và ngưỡng]"
  likelihood: 4
  impact: 5
  worst_case: "Lãnh đạo User ký LOI ràng buộc hoặc chuyển cọc 30% (360 tỷ) dưới áp lực 'có người mua khác', trước khi có bất kỳ xác minh nào."
  financial_exposure_vnd: 360000000000
  mitigation: "Nghị quyết HĐQT: trần giá, ngân sách thẩm định, cổng quyết định ở ngày 30/60/90, nguyên tắc 0 đồng trước khi có Data Room. Mọi tư vấn do User chọn, không nhận tư vấn do Bên bán giới thiệu."
  deal_protection: "LOI không ràng buộc, 0 đồng cọc. SPA chỉ ký sau Cổng 0 (mục 2a)."
  owner: "HĐQT User"

- id: P-08
  domain: Triển khai
  title: "Rủi ro lây lan sang hoạt động kinh doanh chính của User qua bảo lãnh công ty mẹ và vỡ nợ chéo"
  description: "Ngân hàng cho vay dự án đối với một CĐT mới gần như chắc chắn đòi bảo lãnh của công ty mẹ (User), thế chấp tài sản khác hoặc điều khoản vỡ nợ chéo. Khi dự án thiếu vốn (P-04), rủi ro không dừng ở công ty dự án mà kéo cả bảng cân đối và hạn mức tín dụng của mảng kinh doanh chính."
  evidence: "KHÔNG CÓ TÀI LIỆU về BCTC và hạn mức tín dụng của User"
  legal_basis: "Bộ luật Dân sự 91/2015/QH13 (bảo lãnh) [CẦN XÁC MINH]; quy định ngân hàng về cho vay BĐS [CẦN XÁC MINH]"
  likelihood: 4
  impact: 5
  worst_case: "Dự án vỡ dòng tiền. Ngân hàng gọi bảo lãnh của User, kích hoạt vỡ nợ chéo ở các khoản vay của mảng kinh doanh chính."
  financial_exposure_vnd: 0
  mitigation: "Giới hạn bảo lãnh của công ty mẹ bằng một trần cố định. Ưu tiên đối tác JV góp vốn (P-02 phương án d). Stress test bảng cân đối của User ở kịch bản Xấu nhất."
  deal_protection: "Không áp dụng với Bên bán. Áp dụng trong hợp đồng tín dụng: không vỡ nợ chéo, bảo lãnh có trần."
  owner: "HĐQT/CFO User"
```

### 6. Lộ trình thực tế so với giả định của User

M0 = 12/2026.

| Mốc | User (ngầm định) | Mô hình CFO cơ sở | Hội đồng (thực tế, CĐT mới) | Điểm nghẽn cơ quan / bên thứ ba |
|---|---|---|---|---|
| Data Room đầy đủ | Không đề cập | n/a | M1–M2 nếu Bên bán hợp tác; worst: không bao giờ | Bên bán |
| Kiểm định + thẩm tra C2C | Không có | n/a | M1–M3 (10–12 tuần) | Đơn vị kiểm định, quyền vào hiện trường |
| Ký SPA | Ngay (30% khi ký) | Q0 | M3–M5 | Xác nhận nghĩa vụ đất của cơ quan thuế (4–8 tuần), làm việc ba bên với ngân hàng |
| Closing (đổi chủ) | Vài tuần sau ký | Q1 | **M8–M12** | Ngân hàng chấp thuận đổi chủ; 35 khách ký thanh lý/chuyển đổi; cơ quan đăng ký kinh doanh; thủ tục đầu tư nếu có yếu tố nước ngoài |
| Thi công lại | n/a | Q2 (M4–M6) | **M12–M18**; M21–M24 nếu móng TM không đạt | Điều chỉnh GPXD/thiết kế theo Luật XD 135/2025 và NĐ 2026; thẩm duyệt PCCC; chọn tổng thầu; thanh lý nhà thầu cũ |
| Đủ điều kiện bán liền kề | Coi 35 khách là đã bán | Q4 (M10–M12) | **M15–M24** | Quyết toán tiền SDĐ; ngân hàng giải chấp theo căn; nghiệm thu móng; bảo lãnh ngân hàng; Sở Xây dựng (cơ quan kế thừa) |
| Đủ điều kiện bán TM | n/a | Q6 (M16–M18) | M24–M30 | Như trên, cộng kết quả móng/cọc |
| Bàn giao liền kề | n/a | Q8 (~M24) | **M30–M42** | Đấu nối điện trung thế, nước, thoát nước; nghiệm thu hạ tầng; hạ tầng xã hội |
| Đưa khối TM vào sử dụng | n/a | Q10 (~M30) | M42–M54 | Nghiệm thu PCCC, kiểm định thang máy, giấy phép môi trường/XLNT |
| Cấp GCN cho người mua | n/a | Không mô hình hoá | **M42–M60** (2030–2031) | Văn phòng đăng ký đất đai; hoàn thành nghĩa vụ tài chính đất |
| Peak funding | n/a | Q7 | Q11 (~M33) thực tế; Q15 (~M45) Xấu nhất | Ngân hàng tài trợ dự án |

So với lịch của CFO: mở bán chậm **+9 đến +12 tháng**, bàn giao chậm +6 đến +24 tháng. Chi phí thời gian khoảng 8 tỷ giá trị mỗi tháng (chạy lại: 303,0 → 208,1 tỷ cho 12 tháng; → 124,9 tỷ cho 24 tháng).

### 7. Top 5 rủi ro hợp nhất và deal-breakers hợp nhất

**Top 5 rủi ro toàn dự án** (xếp theo điểm, rồi theo mức không xử lý được bằng hợp đồng):
| # | Rủi ro hợp nhất | id gốc | Điểm | Exposure hợp nhất (không trùng) |
|---|---|---|---|---|
| 1 | Tiền SDĐ không chứng từ: biến lớn nhất của giá trị (208 ↔ 0 tỷ), chặn GCN và chặn mở bán | L-02, F-03 (cùng với L-10, F-13 về NOXH) | 25 | 103,5 / 345 / **524 tỷ**, cộng NOXH 60–75 tỷ |
| 2 | 35 (có thể 45) hợp đồng góp vốn: nợ thực, nguy cơ vô hiệu, hình sự, kê biên; dòng tiền huy động có thể đã rò rỉ | L-01, F-04, C-11, L-08, F-11 | 25 | 373,8 tỷ (worst); kê biên = mất dự án |
| 3 | Giá chào vượt xa giá trị sau khi dùng C2C thật: giá trị 208 tỷ (thực tế), 435 tỷ (tốt nhất), −1.046 tỷ (xấu nhất) | F-01, C-02, F-08, F-12, C-01, C-03 | 25 | NPV ở giá chào −968 tỷ (thực tế) / **−2.179,5 tỷ** (xấu nhất) |
| 4 | Năng lực triển khai và vốn đỉnh của User: không bộ máy, không mô hình triển khai, peak 2,2–3,2 nghìn tỷ chưa có nguồn | P-01, P-04, P-02, F-05, L-14, P-08 | 25 | Nhu cầu vốn 2.212–3.212 tỷ (không phải lỗ) |
| 5 | QSDĐ thế chấp 300 tỷ, change of control, giải chấp theo căn chưa được ngân hàng cam kết | L-03, F-06, L-12 | 25 | 344,3 tỷ trả ngay nếu ngân hàng đòi nợ trước hạn |

Ngay sau Top 5:
- Cơ cấu 30/70 (L-04, F-02, điểm 25). Không vào Top 5 vì xử lý được hoàn toàn bằng việc từ chối, nhưng là deal-breaker số 1 của giao dịch.
- Tiến độ/thu hồi đất (L-05, 20).

**Deal-breakers hợp nhất** (gộp 8 của Legal, 7 của QC, 6 của CFO):
| # | Deal-breaker | Nguồn | Xử lý được bằng hợp đồng? |
|---|---|---|---|
| DB-1 | Data Room trống, hoặc Bên bán từ chối kiểm định độc lập | L DB-1; QC 1 | Không. Bên bán phải hợp tác |
| DB-2 | Cơ cấu 30% khi ký / 70% sau sang tên | L DB-6; QC 7; CFO 2 | Có: thay bằng mục 2c |
| DB-3 | Giá vốn góp > giá trị hợp lý sau thẩm tra (hiện tại: > 200 tỷ ở kịch bản cơ sở thực tế) | CFO 1; QC 6 | Có: công thức giá |
| DB-4 | Chủ thể dự án / quyền sở hữu vốn góp không thống nhất, hoặc có BCC với bên thứ ba | L DB-2; L-13 | **Không** (vỏ pháp nhân) |
| DB-5 | Không có văn bản của cơ quan thuế xác nhận nghĩa vụ tiền SDĐ | L DB-3; CFO 3 | Một phần: trừ giá sau khi có số xác nhận |
| DB-6 | Ngân hàng không chấp thuận đổi chủ / không cam kết giải chấp theo căn | L DB-4; CFO 4 | Không. Phụ thuộc ngân hàng |
| DB-7 | Danh sách hợp đồng khách hàng chưa đầy đủ, chưa đối chiếu độc lập, chưa thanh lý hoặc chuyển đổi | L DB-5; CFO 5 | Một phần |
| DB-8 | Tiến độ quá hạn / có quyết định thu hồi hoặc chấm dứt dự án | L DB-7 | **Không** |
| DB-9 | Kê biên, vụ án hình sự, trái phiếu bảo đảm bằng dự án | L DB-8 | **Không** |
| DB-10 | Móng/cọc TM không đạt tải 9 tầng; PCCC buộc sửa kết cấu đã đổ | QC 2, 5 | Có nếu tách khối TM ra khỏi giá (earn-out) |
| DB-11 | Thi công sai GPXD/1/500 mà không điều chỉnh được | QC 3 | Không |
| DB-12 | Nhà thầu cũ chiếm giữ công trường/hồ sơ, không có thanh lý trước closing | QC 4 | Có: CP |
| DB-13 | User không chứng minh nguồn vốn ≥ peak Xấu + 15% và không có GĐ dự án / đối tác phát triển | CFO 6; P-01, P-04 | **Không**: điều kiện nội bộ của User |

Theo `worst_case_ordered`, DB-1, DB-4, DB-8, DB-9 và DB-13 đều phải coi là đang hiện hữu. Mỗi cái đủ để kết luận NO-GO.

### 8. Phản biện giả định của User (hợp nhất)

| Giả định | (1) Bằng chứng trong `project_data/` | (2) Sai thì thiệt bao nhiêu | (3) Bên bán được lợi gì |
|---|---|---|---|
| "1.200 tỷ là giá hợp lý" | 0 file (thiếu 3.7, 3.8) | Ở kịch bản thực tế, trả thừa khoảng 992 tỷ (1.200 − 208). Hoà vốn cần liền kề 30,97 tỷ/căn | Bán giá trị "khi hoàn thành" trong khi User gánh C2C, nợ, rủi ro |
| "Trả 30% khi ký, 70% sau sang tên là an toàn" | Không có dự thảo SPA | 360 tỷ mất ngay nếu giao dịch đổ. Sau sang tên User đã trả 100% mà mọi rủi ro còn nguyên | Cầm tiền trước mọi xác minh |
| "Đã nộp 70% tiền SDĐ" | 0 chứng từ | Thêm tới 420,6 tỷ (worst 524 so với 103,5) | Đẩy nghĩa vụ ngân sách sang User |
| "Thế chấp 300 tỷ là việc của Bên bán" | 0 hợp đồng tín dụng | 344,3 tỷ trả ngay nếu ngân hàng đòi nợ trước hạn; không mở bán được | Nhận đủ giá mà không trả nợ |
| "35 khách = đầu ra có sẵn" | 0 hợp đồng | Thực chất là nợ: tới 373,8 tỷ, kèm rủi ro hình sự/kê biên | Đã tiêu 90 tỷ, bán luôn nghĩa vụ giao nhà |
| "Đã làm khoảng 1/3 dự án" | 0 hồ sơ nghiệm thu | Theo giá trị chỉ 5–16,5%. C2C 639–1.108 tỷ | Thổi phồng giá phần dở dang |
| "Mua vốn góp nhanh gọn" | 0 tài liệu | Kế thừa mọi nghĩa vụ ẩn, không có trần. Không được tính giá mua vào chi phí khi tính thuế | Thoát nợ mà không giải trình với Nhà nước |
| (Ngầm) "Thuê nhà thầu là làm tiếp được" | Không có kế hoạch triển khai | Chậm 24 tháng: −178 tỷ. Tự quản lý: +183 tỷ C2C. Nguy cơ dừng lần hai | Bên bán đã thoát trước khi lộ ra |
| (Ngầm) "Vài tháng là bán được hàng" | Không có lộ trình pháp lý | Mở bán thực tế M15–M24, GCN M42–M60 | Giấu chi phí thời gian vào giá |
| (Ngầm) "Đủ vốn làm tiếp" | Không có kế hoạch nguồn vốn | Peak 2,2–3,2 nghìn tỷ; lây lan sang công ty mẹ (P-08) | Không liên quan, Bên bán đã thoát |
| "Data Room trống là tạm thời" | n/a | Hồ sơ không tồn tại hoặc xấu | Tạo áp lực để User ký trước khi thẩm định |

### 9. Việc cần làm (30 / 60 / 90 ngày), nếu User vẫn muốn theo đuổi

Tổng ngân sách thẩm định ước tính **6–12 tỷ [GIẢ ĐỊNH]**, khoảng 0,5–1% giá chào. Toàn bộ là chi phí chìm nếu dừng. Có cổng dừng để chặn chi tiêu.

**30 ngày (Cổng 1, chi tối đa khoảng 1–1,5 tỷ)**
| Việc | Ai làm | Chi phí ước tính |
|---|---|---|
| Nghị quyết HĐQT: trần giá, nguyên tắc 0 đồng trước khi có Data Room, ngân sách thẩm định, cổng 30/60/90 | HĐQT User | 0 |
| Thuê luật sư M&A BĐS độc lập (không qua giới thiệu của Bên bán); soạn NDA + LOI không ràng buộc, độc quyền ≤ 90 ngày, Bên bán chịu hoặc chia chi phí kiểm định | Luật sư bên mua | 0,3–0,5 tỷ (trọn gói DD + SPA 1,5–3 tỷ) |
| Gửi Bên bán danh mục hồ sơ hợp nhất (Legal mục 5, QC mục 7A, CFO mục 8), hạn 15 ngày | Luật sư + GĐ dự án | 0 |
| Thuê ngay một cố vấn / GĐ phát triển dự án (bán thời gian) làm owner's rep | HĐQT User | 0,2–0,4 tỷ/tháng |
| Tra cứu độc lập không cần Bên bán: cổng ĐKDN, đăng ký biện pháp bảo đảm, toà án/thi hành án, cổng trái phiếu, báo chí; khảo sát thực địa có ảnh, phỏng vấn cư dân lân cận | Luật sư + owner's rep | 0,1–0,2 tỷ |
| Thu thập ≥ 20 giao dịch liền kề/TM thực tế trong 12 tháng, bán kính 3 km | CFO User / môi giới độc lập | 0,05–0,1 tỷ |
| Yêu cầu sao kê tài khoản và BCTC công ty dự án để làm phép thử nguồn/sử dụng vốn (khe hở 12) | CFO User | 0 |
| Nạp toàn văn luật vào `knowledge_base/` (Luật KD BĐS 29/2023, Đất đai 31/2024, Nhà ở 27/2023, XD 135/2025, NĐ 103/2024, 102/2024, 100/2024, Luật Quản lý thuế, QCVN 06) rồi chạy `kb-indexer` để gỡ nhãn [CẦN XÁC MINH] | Main session / người vận hành | 0 |
| **Cổng 1:** Bên bán nộp < 80% hồ sơ ưu tiên Cao, hoặc từ chối kiểm định → **DỪNG** | HĐQT | n/a |

**60 ngày**
| Việc | Ai làm | Chi phí |
|---|---|---|
| Kiểm định độc lập, đo đạc khối lượng, thẩm tra C2C, rà soát PCCC và kết cấu móng TM (QC mục 7B) | Đơn vị kiểm định + tư vấn giá | 2,5–5 tỷ |
| Cơ quan thuế xác nhận nghĩa vụ đất (qua công ty dự án, với đồng ý của Bên bán) | Luật sư + Bên bán | 0,1 tỷ |
| Họp ba bên với ngân hàng: xác nhận dư nợ, điều khoản change of control, cơ chế giải chấp theo căn | CFO User + luật sư | 0 |
| Gửi thư xác nhận độc lập tới từng khách hàng; truy dòng tiền 90 tỷ | Luật sư + kiểm toán | 0,1–0,2 tỷ |
| Thẩm định tài chính và thuế độc lập; so sánh cấu trúc mua vốn góp với chuyển nhượng dự án | Hãng kiểm toán/tư vấn thuế | 1–2 tỷ |
| Thẩm định giá độc lập | Đơn vị thẩm định giá | 0,2–0,4 tỷ |
| RFP cho PMC; tiếp xúc 2–3 chủ đầu tư có kinh nghiệm cho JV/DM; xin báo giá D&B sơ bộ | Owner's rep | 0,1 tỷ |
| Kế hoạch nguồn vốn theo quý; làm việc với ngân hàng về thư cam kết tín dụng | CFO User | 0 |

**90 ngày (Cổng 2)**
| Việc | Ai làm | Chi phí |
|---|---|---|
| Chạy lại toàn bộ pipeline với dữ liệu thật (`clarification_status` bình thường) | Main session | 0 |
| Quyết định NO-GO / CONDITIONAL GO. Nếu CONDITIONAL GO: đàm phán SPA theo mục 2c–2d, TSA (P-03), earn-out TM, bảo lãnh công ty mẹ Bên bán | HĐQT + luật sư | Đã gồm trong phí luật sư |
| Bổ nhiệm GĐ dự án chính thức; chốt mô hình triển khai; thư cam kết tín dụng | HĐQT User | 12–20 tỷ/năm từ closing |
| Phê duyệt ĐHĐCĐ nếu giao dịch vượt ngưỡng [CẦN XÁC MINH] | HĐQT User | 0 |

### Câu hỏi còn mở
1. 1.200 tỷ là equity value hay enterprise value? Nếu là EV thì giá vốn góp khoảng 900 tỷ, vẫn gấp hơn 4 lần giá trị thực tế 208 tỷ.
2. Tỉnh nào? Cần để có bảng giá đất, xác định cơ quan kế thừa, có giá giao dịch.
3. Ngày ký 35 hợp đồng góp vốn so với ngày đủ điều kiện bán; hạn bàn giao đã cam kết; có hợp đồng nào ngoài danh sách không?
4. Tiến độ trong chủ trương đầu tư và số lần đã điều chỉnh?
5. Dự án dừng thi công từ khi nào, vì sao? Nhà thầu cũ còn trên công trường không?
6. Khối TM có tầng hầm không? GPXD cho bao nhiêu tầng?
7. User muốn tự làm CĐT hay sẵn sàng liên doanh/thuê DM? Có cân nhắc cấu trúc chuyển nhượng dự án thay cho mua vốn góp?
8. Vốn chủ User có thể bỏ ra, hạn mức tín dụng hiện có, User có yếu tố nước ngoài không, có phải công ty đại chúng không?
9. Bên bán là tổ chức hay cá nhân? Có công ty mẹ đủ tài sản để bảo lãnh nghĩa vụ bồi hoàn không?

### Ghi chú cho excel-assistant
- Không cộng cột `financial_exposure_vnd` giữa các phát hiện L/C/F/P, vì chúng chồng lấn. Con số "thiệt hại tối đa" hợp nhất duy nhất: **NPV ở giá chào, Xấu nhất chạy lại = −2.179.500.000.000 VNĐ**. Peak funding (3.212.200.000.000 ở giá chào; 2.212.200.000.000 ở giá 200 tỷ) là nhu cầu vốn, không phải lỗ.
- Áp các điểm đã điều chỉnh ở mục 4: L-04, F-03, L-08, F-11, L-11, L-12, F-07, F-05, L-14. F-01 cập nhật exposure thành 2.179.500.000.000.
- Bỏ con số tiền SDĐ 480 tỷ của Legal, dùng 524 tỷ của CFO làm trần (mục 3, dòng 3).
- Bảng 4d của CFO có lỗi định dạng "−1.184.644.261,279".

Status: DONE_WITH_CONCERNS
Summary: Phán quyết NO-GO cho giao dịch như chào (1.200 tỷ, 30/70). Sau khi thay C2C của QC và lịch thực tế vào mô hình CFO, giá trị vốn góp chỉ khoảng 208 tỷ (≈ 0 nếu tiền SDĐ chưa nộp, −1.046 tỷ ở kịch bản xấu nhất), User chưa có bộ máy và nguồn vốn đỉnh 2,2–3,2 nghìn tỷ. Lối mở duy nhất: LOI 0 đồng, 90 ngày xác minh, giá theo công thức với trần 200 tỷ.
Concerns/Blockers:
- (1) Data Room 0 file, mọi số là [GIẢ ĐỊNH]. Kết luận về hướng (giá chào quá cao, cơ cấu không chấp nhận được) chắc chắn; các mức giá 100–200 tỷ chỉ là minh hoạ, không được dùng làm số đàm phán.
- (2) KB không có toàn văn luật, nên các căn cứ pháp lý trong P-xx đều [CẦN XÁC MINH]; mức phí PMC/D&B/DM và chi phí nhân sự là tham chiếu thị trường, chưa có nguồn.
- (3) Script chạy lại chỉ nằm trong scratchpad tạm: /private/tmp/claude-1708397408/s/742039027074/scratchpad/pd/rerun.py và /private/tmp/claude-1708397408/s/742039027074/scratchpad/pd/rerun2.py. Main session nên chép vào outputs/DD_khu-dan-cu-thu-nghiem-a_20261205/models/.
- (4) Không có công cụ Skill trong phiên của agent này, nên không kích hoạt skill nào.

<!-- Biên bản gốc: báo cáo nguyên văn của agent `project-director`, trích tự động từ transcript (SubagentHandback), không tóm tắt, không sửa. -->

## PHÁN QUYẾT HỘI ĐỒNG: Dự án TEST-A (mua 100% phần vốn góp Công ty TNHH Dự án TEST-A)

> Agent: `project-director` · Ngày: 2026-12-02 · `clarification_status`: **clarified**. Đây là dữ liệu giả định để test quy trình, nhưng được thẩm định như thật.
> Đầu vào: tôi đã đọc toàn bộ 4 file `00_cong_thong_tin.md`, `01_legal.md` (L-01..L-16), `02_construction_qc.md` (C-01..C-12), `03_finance_cfo.md` (F-01..F-14) và mô hình `cfo_model/`. Data Room có 0 hồ sơ; KB chỉ có bản đồ văn bản. Mọi số điều luật trong báo cáo này đều **[CẦN XÁC MINH]**.
> **Đối chiếu lại mô hình:** tôi chạy lại mô hình dòng tiền của CFO, thay chi phí hoàn thành (cost-to-complete) bằng số của construction-qc. Script: `/tmp/claude-0/-home-user-constructionLAB/049ab34e-894d-57df-af2b-8f155fa9e992/scratchpad/pd/recon.py` và `recon2.py`; cả hai import `outputs/DD_TEST-A_20261202/cfo_model/model.py`, không sửa model. Main session nên sao chép 2 file này vào `outputs/DD_TEST-A_20261202/pd_recon/` nếu muốn lưu lại.

---

### 1. Phán quyết: **NO-GO**, mức tin cậy **Cao**

**Tóm tắt:**
- Giao dịch theo các điều kiện Bên bán đưa ra (giá 350 tỷ cố định, cọc 30% khi ký, 70% còn lại trong 60 ngày) bị **NO-GO**.
- **Tin hết lời Bên bán thì kết quả vẫn lỗ.** Tôi lấy kịch bản Cơ sở và dùng chi phí hoàn thành 712 tỷ của QC. Khi đó giá trị 100% vốn góp chỉ còn **âm 70,0 tỷ** (diện tích bán 40.000 m²) đến **khoảng 0** (diện tích bán 43.333 m², nếu tổng sàn thực là 65.000 m²). Mua với giá 350 tỷ thì lỗ danh nghĩa 133,7 đến 234,5 tỷ.
- **Có rủi ro mà điều khoản hợp đồng không xử lý được.** Đó là 120 hợp đồng góp vốn thu khoảng 90 tỷ khi dự án chưa đủ điều kiện bán, có nguy cơ kê biên hoặc xử lý hình sự (L-01, L-05). Khi kê biên, cơ quan tố tụng tác động lên tài sản của công ty dự án, bất kể SPA viết gì. Còn bồi hoàn từ một Bên bán đang mất thanh khoản thì gần như không đòi được.
- **User chưa đủ năng lực triển khai.** User chưa có bộ máy làm dự án (P-01). Nguồn vốn chưa được chứng minh, trong khi nhu cầu vốn đỉnh là 955 đến 2.450 tỷ (P-02).
- **Điều kiện mở lại.** Chỉ được mở **vòng thẩm định 2** (vẫn chưa phải GO) khi có đủ 3 điều: (i) Bên bán chấp nhận tái cấu trúc giá: phần cố định gần bằng 0, phần còn lại thành khoản trả sau gắn với kết quả (earn-out), mọi khoản nợ được trả thẳng cho chủ nợ; (ii) các sự kiện ở mục 2 (CP giai đoạn 0–1) được chứng minh bằng văn bản; (iii) User đã có bộ máy và vốn cam kết.

**Điều kiện thời hạn đặt cọc 30%/60 ngày phải bị từ chối ngay, bằng văn bản.**

**Vì sao tin cậy Cao dù Data Room trống:** kết luận vẫn đứng khi lấy các con số lạc quan nhất mà Bên bán đưa ra. Thông tin bổ sung gần như chỉ có thể làm kết quả xấu đi.

**Những thông tin có thể làm thay đổi đánh giá:**
- Về giá (không làm thay đổi NO-GO với điều kiện hiện tại): (a) Quy hoạch 1/500 cho thấy phần còn lại của 5 ha có sản phẩm bán được đáng kể; (b) thông báo tiền SDĐ chính thức thấp hơn khoảng 111,6 tỷ; (c) kiểm định độc lập cho thấy kết cấu đạt.
- Về khả năng mở lại thẩm định: (d) chứng minh 90 tỷ tiền khách còn trong tài khoản công ty và 100% khách ký thỏa thuận xử lý; (e) ngân hàng có văn bản chấp thuận thay đổi chủ sở hữu (CoC); (f) có văn bản của cơ quan nhà nước xác nhận dự án không bị thu hồi hay chấm dứt, và thời hạn còn lại đủ để hoàn thành.

---

### 2. Điều kiện tiên quyết (CP) trước khi ký và trước mỗi đợt thanh toán

Nguyên tắc xuyên suốt:
- **Không có đồng nào trả cho Bên bán trước khi các nghĩa vụ của công ty dự án được trả thẳng cho chủ nợ.**
- **Không dựa vào bồi hoàn của Bên bán** để thay thế cho việc giảm giá, vì Bên bán đang mất thanh khoản.

**Giai đoạn 0: trước khi ký bất kỳ văn bản ràng buộc nào (kể cả LOI hay biên bản ghi nhớ có cọc)**
1. Từ chối bằng văn bản cơ cấu cọc 30% / 60 ngày (L-03, F-02). Chỉ ký LOI không ràng buộc, độc quyền 120 ngày, không cọc. Nếu bắt buộc phải cọc thì tối đa khoảng 2 tỷ, gửi escrow tại ngân hàng do User chọn, hoàn 100% vô điều kiện.
2. Bên bán cấp quyền tiếp cận công trường cho kiểm định độc lập (QC gói 0). Đây là phép thử xem ai đang thực sự kiểm soát hiện trường (C-02).
3. Bên bán nạp đủ hồ sơ ưu tiên Cao: Legal §5 mục 1–12, CFO §8, QC §7a.
4. Tra cứu độc lập: đăng ký doanh nghiệp, đăng ký biện pháp bảo đảm (đối với quyền sử dụng đất và phần vốn góp), toà án và trọng tài, cơ quan thuế, đơn thư tố giác (L-04, L-05, L-13).
5. Nội bộ User: HĐQT thông qua (a) ngưỡng dừng lỗ, (b) bổ nhiệm đại diện chủ đầu tư (owner's representative) độc lập (P-01, P-06), (c) thư quan tâm hoặc cam kết tài trợ từ ngân hàng cho tối thiểu khoảng 1.654 tỷ, là nhu cầu vốn đỉnh kịch bản Xấu sau khi đã điều chỉnh theo số của QC (P-02).

**Giai đoạn 1: trước khi ký SPA**
6. Có báo cáo kiểm định QC gói 1–5, kết luận kết cấu, móng và PCCC có phương án xử lý, chi phí không vượt ngưỡng X (C-01, C-06, C-07).
7. Có GPXD và hồ sơ thẩm duyệt PCCC còn hiệu lực. Đo đạc xác nhận công trình thi công đúng phép (C-05, L-11).
8. Có BCTC kiểm toán, kết quả thẩm định thuế, và rà soát dòng tiền 240 tỷ đã huy động (150 tỷ vay + 90 tỷ tiền khách) (F-08, F-12).
9. Chạy lại mô hình định giá bằng CTC đã thẩm tra và quy hoạch 1/500. Giá cố định chỉ được xác định sau bước này.
10. SPA phải có: thời hạn chót hoàn tất (long-stop) 9–15 tháng; quyền rút lui khi có biến cố bất lợi trọng yếu (MAC); cơ chế chốt giá theo tài sản thuần tại ngày closing (completion accounts); cam kết của Bên bán trong giai đoạn ký đến closing (không vay thêm, không ký thêm hợp đồng với khách, không chuyển tiền cho bên liên quan, bảo quản công trường bằng chi phí của Bên bán).

**Giai đoạn 2: trước closing / trước khi giải ngân tiền giao dịch**
11. Có thông báo nộp tiền SDĐ chính thức cho phần 40% còn lại. Khoản này được nộp thẳng vào ngân sách từ tiền giao dịch (L-02, F-03).
12. Ngân hàng chấp thuận CoC bằng văn bản và xác nhận dư nợ, hoặc phát hành thư tất toán (payoff letter) kèm thỏa thuận ba bên giải chấp (L-06, F-05).
13. Thỏa thuận ba bên với nhà thầu chính: chốt công nợ, bàn giao hiện trường và hồ sơ gốc, từ bỏ khiếu nại. Khoản nợ được trả thẳng cho nhà thầu từ tiền giao dịch (C-02, L-09, F-04).
14. Có phương án xử lý 120 khách, được 100% khách ký, cộng xác minh độc lập rằng không có tố giác, điều tra hay kê biên (L-01, L-05, F-06).
15. Có văn bản của cơ quan có thẩm quyền (cơ quan kế thừa sau sắp xếp) xác nhận dự án không bị thu hồi hay chấm dứt, và tiến độ được điều chỉnh với thời hạn ≥ 36 tháng tính từ closing. Tôi đặt 36 tháng, không phải 24, vì QC ước tính cần 26–48 tháng mới hoàn thành (L-07, C-09).
16. Có chứng từ góp đủ vốn điều lệ, phần vốn góp không bị cầm cố, các thành viên đã từ bỏ quyền ưu tiên mua (L-13).
17. User đã ký hợp đồng với Giám đốc phát triển dự án, QS trưởng, pháp chế BĐS và tư vấn quản lý dự án (PMC); thỏa thuận dịch vụ chuyển tiếp (TSA) với Bên bán đã ký (P-01, P-03, P-04).

**Giai đoạn 3: sau closing (đối với earn-out và escrow)**
18. Earn-out chỉ được trả từ dòng tiền của dự án, **sau khi** đã trả xong ngân hàng và tiền SDĐ. Phải có văn bản đủ điều kiện bán và hợp đồng bảo lãnh. Mọi khoản nghĩa vụ vượt mức Cơ sở bị trừ trực tiếp vào earn-out (theo công thức CFO §7, với ngưỡng chỉnh lại ở mục 4).
19. Escrow hoặc khoản giữ lại (holdback) 24–36 tháng (thuế: theo thời hiệu truy thu [CẦN XÁC MINH]), kèm bảo đảm bằng **tài sản thật** của Bên bán. Bảo lãnh cá nhân của người có thể là đối tượng trách nhiệm hình sự (L-05) không được tính là bảo đảm.

---

### 3. Mâu thuẫn và khoảng trống giữa các báo cáo (và cách đã xử lý)

| # | Mâu thuẫn / khoảng trống | Báo cáo | Xử lý của Hội đồng |
|---|---|---|---|
| X-01 | **Cost-to-complete lệch.** QC: 712 / 988 / 1.318 tỷ (tổng sàn 65.000 m², suất 13/15/17 triệu/m², đã gồm hạ tầng, đấu nối, quản lý dự án, dự phòng). CFO, tính cùng phạm vi (xây dựng + hạ tầng + kiểm định/gia cố): 609,2 / 713,1 / 822,5 tỷ. Main session nêu mức lệch 137 tỷ, nhưng con số đó chưa cộng hạ tầng 20 tỷ và gia cố 14,3 tỷ mà CFO tách riêng. **Lệch đúng là 103 / 275 / 496 tỷ.** | C-03 ↔ F-09, F-01 | **Dùng số của QC** vì QC là bên chịu trách nhiệm về CTC. Tôi chạy lại mô hình CFO, chỉnh suất xây dựng cho tới khi CTC khớp số QC. Kết quả (VNĐ): giá trị vốn góp Cơ sở **−70.004.287.274**; Xấu **−589.079.269.786**; Xấu nhất **−1.309.392.193.127**. Nhu cầu vốn đỉnh **954.800.206.056 (T23) / 1.653.613.663.986 (T28) / 2.449.730.000.000 (T38)**. Lỗ danh nghĩa khi mua 350 tỷ: **234.507.000.000 / 710.171.000.000 / 1.364.730.000.000**. |
| X-02 | **Tổng sàn không nhất quán.** QC giả định 65.000 m²; CFO giả định 60.000 m² sàn, bán được 40.000 m². Nếu tổng sàn là 65.000 m² thì diện tích bán được cũng tăng, khoảng 43.333 m² theo cùng tỷ lệ. Dùng chi phí của 65.000 m² mà doanh thu chỉ của 40.000 m² là thiên bất lợi. | C-03 ↔ F-01 | Tôi chạy cả hai biến thể. Với 43.333 m² bán được: giá trị Cơ sở **≈ 0** (−0,0 tỷ); Xấu −530,6 tỷ; Xấu nhất −1.275,0 tỷ. Giá bán ròng cần đạt để giá trị bằng 350 tỷ là **53,1 triệu/m²** (với 40.000 m²: **58,7 triệu/m²**), cao hơn giả định thị trường 35 triệu/m² từ 52% đến 68%. **Kết luận không đổi.** Tổng sàn trong GPXD là tài liệu số 1 phải lấy. |
| X-03 | **Nợ nhà thầu lệch.** QC: 30 / 60 / 100 tỷ (QC tự ghi là giả định chung, chuyển CFO hợp nhất). CFO: 80 / 110 / 150 tỷ. | C-02 ↔ F-04, L-09 | **Dùng số của CFO** vì cao hơn, theo nguyên tắc bất lợi cho Bên mua khi không có tài liệu. Kiểm tra độ nhạy: dùng CTC của QC và nợ nhà thầu chỉ 30 tỷ, giá trị Cơ sở vẫn **−20,7 tỷ**. Mâu thuẫn này không làm thay đổi kết luận. |
| X-04 | **Các con số phơi nhiễm bị trùng lặp.** L-05 (350 tỷ), L-07 (350), F-02 (350) và L-03 (105) đều mô tả việc mất tiền mua. F-01 (869) là chỉ số kết quả, đã bao gồm phần lớn các khoản khác. F-09 (207) là phiên bản CFO của C-03 (606). C-03 đã gồm C-01, C-04, C-07, gần hết C-06 và phần hạ tầng của C-08. L-01 (120) và C-09 (30) nằm trong F-06 (144,6). L-06 (150) nằm trong F-05 (166,75). L-02 (0) và F-03 (230,08) là cùng một rủi ro. L-12 (0) và F-13 (60) cũng vậy. | Cả 3 | Lập bảng hợp nhất không trùng lặp ở mục 7.3. **Không được cộng dồn cột `financial_exposure_vnd`** trong Excel. Mỗi ID được gắn vào đúng 1 lớp. |
| X-05 | **Phần đất còn lại của 5 ha.** CFO định giá phần này bằng 0. Nhưng cả QC (hạ tầng 90–110 tỷ cho 5 ha) và CFO (tiền SDĐ giả định 200 tỷ, hạ tầng 100 tỷ) đều **tính chi phí cho toàn bộ 5 ha**, trong khi doanh thu chỉ từ 2 block (diện tích chiếm đất khoảng 0,3–0,4 ha). | F-01 ↔ C-08, L-12, L-07 | Đây vừa là **dư địa tăng giá trị chưa được định giá**, vừa là **rủi ro chưa được nêu**: (a) phần đất này có thể là đất công cộng hoặc nghĩa vụ nhà ở xã hội phải bàn giao; (b) nếu là đất ở chưa triển khai thì làm tăng nguy cơ bị thu hồi một phần vì chậm đưa đất vào sử dụng (L-07); (c) đây là lập luận Bên bán sẽ dùng để biện minh cho giá 350 tỷ. **Xử lý:** giữ giá trị bằng 0 trong phần giá cố định. Phần này chỉ được đưa vào earn-out khi có 1/500 đã duyệt và đã bán thực tế. Nâng điểm L-12 (mục 4). |
| X-06 | **Tiến độ của CFO lạc quan hơn Legal và QC.** CFO: đủ điều kiện bán ở T12, bàn giao T33 (Cơ sở) và T39 (Xấu nhất). Legal: 12–24 tháng mới bán được căn đầu tiên. QC: bàn giao sau 26–30 tháng ở Cơ sở, trên 48 tháng ở Xấu nhất. CFO cũng mặc định T0 = closing ngay sau 60 ngày. Nhưng các CP cần 9–15 tháng. | F-10 ↔ L-10, C-09 | Lấy mốc đủ điều kiện bán thực tế là **closing + 15–18 tháng**. Chạy lại (CTC QC, pháp lý +6 tháng): giá trị Cơ sở **−103,2 tỷ**, vốn đỉnh 1.052,8 tỷ. Với pháp lý +12 tháng: **−140,9 tỷ**, vốn đỉnh 1.162,6 tỷ. Nâng điểm F-10 và C-09. |
| X-07 | **Kịch bản Cơ sở của CFO giả định ngân hàng chấp thuận CoC.** Legal chấm khả năng ngân hàng đòi nợ trước hạn là 4/5. | F-05 ↔ L-06 | Chấp nhận dùng cho kịch bản Cơ sở, với điều kiện việc ngân hàng chấp thuận là **CP số 12**. Nếu không có CP này thì kịch bản Cơ sở không còn giá trị. |
| X-08 | **Khe hở chưa ai lượng hoá: 350 tỷ trả cho chủ cũ không vào công ty dự án.** Vì vậy khoản này (a) không được tính vào vốn chủ sở hữu tối thiểu của chủ đầu tư (L-15, Legal chưa lượng hoá); (b) không làm tăng giá vốn khi tính thuế (F-14); (c) không làm giảm nhu cầu vốn của dự án (F-07). | L-15 ↔ F-07 ↔ F-14 | User phải bơm **thêm** vốn chủ sở hữu vào công ty, ngoài 350 tỷ. Ngay cả khi giá mua bằng 0, nhu cầu vốn đỉnh (CTC QC) vẫn là **604,8 / 1.303,6 / 2.099,7 tỷ**. Nâng điểm L-15, tạo P-02. |
| X-09 | **Khe hở lớn nhất về cấu trúc:** Legal và CFO đề xuất "Bên bán trả hết nợ trước closing" và "bồi hoàn không giới hạn, có bảo lãnh cá nhân". Nhưng Bên bán **đang mất thanh khoản** (nợ nhà thầu, ngừng thi công 8 tháng, đã tiêu 240 tỷ vốn huy động). Bên bán chỉ trả được nợ bằng chính tiền của User. Nghĩa vụ kế thừa ở kịch bản Cơ sở khoảng **532,4 tỷ**, lớn hơn toàn bộ giá mua 350 tỷ. | L-01/L-03/L-05 ↔ F-02/F-06 | Bồi hoàn từ Bên bán chỉ là **lớp bảo vệ thứ cấp**. Bảo vệ chính phải là **giá** (giá cố định gần 0), **trả thẳng cho chủ nợ**, và **CP dựa trên sự kiện đã xảy ra** chứ không dựa trên lời cam kết. Đây là lý do chính khiến rủi ro 120 khách và kê biên được xếp là deal-breaker **không xử lý được bằng hợp đồng**. |
| X-10 | **Thời gian gia hạn tiến độ có thể ngắn hơn thời gian thi công còn lại.** Legal nêu cơ chế gia hạn đối với đất chậm đưa vào sử dụng (theo kiến thức nền, tối đa 24 tháng [CẦN XÁC MINH]). QC ước tính cần 26–48 tháng sau closing, chưa tính 9–15 tháng trước closing. Không báo cáo nào đặt hai con số này cạnh nhau. | L-07 ↔ C-09 | Nếu thời hạn đã gia hạn còn lại ít hơn khoảng 36–40 tháng tính từ hôm nay, thì **User làm đúng mọi việc vẫn có thể bị thu hồi đất**. Đưa vào CP số 15. Nếu hồ sơ xác nhận điều này, nâng L-07 lên 5×5. |
| X-11 | **Mô hình CFO chưa tính một số khoản.** Phí bảo lãnh ngân hàng cho nhà ở hình thành trong tương lai (CFO tự ghi chú). Phụ phí tổng thầu nhận công trường dở dang không có hồ sơ chất lượng. Chi phí bộ máy của User. Chi phí bảo quản và an ninh công trường trong 9–15 tháng trước closing. | F-xx ↔ C-03 ↔ P-xx | Bổ sung thành lớp D trong bảng phơi nhiễm hợp nhất (P-03, P-04, P-08). Chi phí bảo quản trước closing do Bên bán chịu (CP số 10). |
| X-12 | **Bất thường "chưa nghiệm thu nhưng đã thanh toán".** QC §3 nêu: chưa có biên bản nghiệm thu nào nhưng nhà thầu vẫn được thanh toán một phần. CFO F-12 (rò rỉ giá trị) chưa dùng chi tiết này. | C-01/C-02 ↔ F-12 | Đây là bằng chứng gián tiếp cho thấy kiểm soát nội bộ yếu hoặc hồ sơ đang bị nhà thầu giữ. Nâng điểm F-12. |
| X-13 | **Tỷ trọng phần thô khác nhau:** QC 40%, CFO 45%. | C-03 ↔ F-01 | Ảnh hưởng nhỏ, đã được hấp thụ khi chỉnh CTC theo QC (X-01). |

---

### 4. Điều chỉnh điểm rủi ro

Không có điểm nào bị hạ vì User muốn. Chỉ F-14 bị hạ, và lý do là kỹ thuật.

| id | Điểm cũ → mới (K×T) | Lý do |
|---|---|---|
| F-02 | 4×5=20 → **5×5=25** | Đồng bộ với L-03. Cơ cấu cọc 30%/60 ngày đã được Bên bán đưa ra, nên không còn là "có thể xảy ra". Bên bán mất thanh khoản nên dù có điều khoản phạt cọc cũng khó thu hồi. |
| F-07 | 4×5=20 → **5×5=25** | Sau khi điều chỉnh theo QC, nhu cầu vốn đỉnh là 954,8 / 1.653,6 / 2.449,7 tỷ. User chưa từng làm BĐS và không có bằng chứng nguồn vốn. 350 tỷ không vào công ty (X-08). |
| F-09 | 4×4=16 → **5×5=25**; phơi nhiễm: **gộp vào C-03, không cộng** | Ngay kịch bản Cơ sở của CFO đã thấp hơn kịch bản Cơ sở của QC 103 tỷ (X-01), nên gần như chắc chắn sẽ vượt. Mức vượt tới 709 tỷ so với Cơ sở của CFO, lớn hơn 30% vốn đầu tư. |
| F-10 | 4×4=16 → **5×4=20** | CFO giả định đủ điều kiện bán ở T12, là đầu lạc quan của khoảng 12–24 tháng mà Legal nêu. Bản thân việc closing cũng cách hôm nay 9–15 tháng (X-06). |
| F-12 | 3×4=12 → **4×4=16** | QC §3: chưa nghiệm thu mà đã thanh toán, cho thấy kiểm soát chi yếu (X-12). |
| F-13 | 3×3=9 → **3×4=12** | Nghĩa vụ nhà ở xã hội và hạ tầng tính trên toàn bộ 5 ha (X-05) có thể vượt 60 tỷ [CẦN XÁC MINH tỷ lệ quỹ đất NOXH]. |
| F-14 | 3×3=9 → **2×3=6** | Rủi ro này chỉ phát sinh khi dự án có lãi chịu thuế. Ở mọi kịch bản đã đối chiếu lại, mua giá 350 tỷ đều lỗ, nên rủi ro này loại trừ lẫn nhau với F-01. |
| L-11 | 3×4=12 → **4×5=20** | Đồng bộ với C-05. Có bằng chứng gián tiếp về tuân thủ yếu (huy động vốn khi chưa đủ điều kiện, không có nghiệm thu). Hậu quả có thể là phá dỡ phần sai phép, kéo theo phải sửa 120 hợp đồng. |
| L-12 | 3×4=12 → **4×4=16** | Cơ cấu sử dụng 5 ha chưa rõ. Chi phí hạ tầng và tiền SDĐ đã tính cho toàn bộ 5 ha nhưng doanh thu chỉ tính 2 block (X-05). |
| L-15 | 3×3=9 → **4×4=16** | 350 tỷ không được tính vào vốn chủ sở hữu của chủ đầu tư (X-08). Ngân hàng và cơ quan nhà nước sẽ thẩm tra chặt hơn với chủ sở hữu mới chưa có kinh nghiệm. |
| C-09 | 4×4=16 → **5×4=20** | Thời gian còn lại là 26–48 tháng sau closing, cộng 9–15 tháng trước closing. Gần như chắc chắn vượt cam kết bàn giao trong các hợp đồng ký từ trước khi ngừng thi công. Phơi nhiễm 30 tỷ gộp vào F-06. |
| L-07 | 4×5=20, **giữ nguyên** (gắn cờ) | Nâng lên 5×5 nếu hồ sơ cho thấy thời hạn gia hạn còn lại dưới khoảng 36–40 tháng (X-10). |

**Điều chỉnh con số phơi nhiễm (không đổi điểm):**
- **F-01:** từ 869.227.980.000 lên **1.364.730.000.000**. Đây là lỗ danh nghĩa kịch bản Xấu nhất sau khi dùng CTC của QC. Là chỉ số kết quả, không cộng vào tổng.
- **L-02:** từ 0 lên **230.080.000.000**, đồng bộ với F-03. Chỉ tính một lần, ở F-03.
- **L-03:** giữ 105 tỷ. Thuộc lớp A, cùng nhóm với F-02 (350 tỷ).
- **L-05 / L-07:** giữ 350 tỷ trong YAML, nhưng **không cộng**, vì đều thuộc lớp A. Lưu ý: nếu kê biên hoặc thu hồi xảy ra **sau** khi User đã bơm thêm vốn, thiệt hại thực bằng **tổng tiền User đã bỏ vào tại thời điểm đó**. Ví dụ, đến tháng 12 kịch bản Xấu nhất (CTC QC) là 1.510.314.624.697 VNĐ.

---

### 5. Phát hiện về năng lực triển khai (YAML, mã P-xx)

```yaml
- id: P-01
  domain: Triển khai
  title: "User không có bộ máy phát triển dự án: thiếu Giám đốc dự án/đại diện chủ đầu tư, chỉ huy trưởng hiện trường, QS/kỹ sư giá, pháp chế BĐS, chuyên trách PCCC–MEP, kinh doanh và chăm sóc khách hàng"
  description: >
    TEST-A là loại dự án khó nhất cho một chủ đầu tư mới: đang dở dang, không có hồ sơ chất lượng, nhà thầu đang tranh chấp, đã thu tiền khách trái điều kiện, nợ tiền đất, đất đang thế chấp.
    Ngay 12 tháng đầu, User phải đồng thời điều hành 6 luồng việc chuyên môn sâu: kiểm định và nghiệm thu bù; tất toán và thay nhà thầu;
    làm việc với cơ quan thuế về tiền SDĐ; làm việc với ngân hàng về CoC và bảo lãnh; xử lý 120 khách; điều chỉnh thủ tục theo Luật Xây dựng 135/2025.
    Không có đội nội bộ thì User không đánh giá được chính những người mình thuê: tư vấn, nhà thầu, đơn vị kiểm định.
    Khi đó "thuê ngoài" trở thành "giao trắng". Nguy cơ cao nhất là dùng lại người của Bên bán hoặc người của nhà thầu cũ ở vị trí kiểm soát.
    Những người này có xung đột lợi ích, và có thể là đối tượng của trách nhiệm cá nhân (L-05).
  evidence: "KHÔNG CÓ TÀI LIỆU về tổ chức và nhân sự của User. Bối cảnh: CLAUDE.md ('User chưa từng phát triển, thi công hay hoàn thiện dự án BĐS'). 00_cong_thong_tin.md không đề cập đội ngũ"
  legal_basis: "Luật Xây dựng 135/2025/QH15 và nghị định hướng dẫn: hình thức quản lý dự án (ban QLDA hoặc thuê tư vấn QLDA), điều kiện năng lực tổ chức và cá nhân hoạt động xây dựng [CẦN XÁC MINH điều khoản]; Luật KD BĐS 29/2023/QH15: điều kiện tổ chức kinh doanh BĐS [CẦN XÁC MINH]"
  likelihood: 5
  impact: 5
  worst_case: "Quyết định về kiểm định, tất toán nhà thầu và phương án xử lý 120 khách do người thiếu kinh nghiệm hoặc có xung đột lợi ích đưa ra. CTC trượt tới kịch bản Xấu nhất của QC (1.318 tỷ), bàn giao chậm hơn 48 tháng, dự án dừng lần hai."
  financial_exposure_vnd: 0   # thể hiện qua lớp C và F-01; không cộng, tránh trùng
  mitigation: >
    Trước khi ký SPA, bổ nhiệm: (1) Giám đốc phát triển dự án / đại diện chủ đầu tư có ≥ 10–15 năm kinh nghiệm, từng xử lý ít nhất 1 dự án dở dang, báo cáo trực tiếp HĐQT;
    (2) QS trưởng; (3) pháp chế BĐS–đất đai; (4) trưởng kinh doanh và chăm sóc khách hàng; (5) kỹ sư MEP/PCCC (có thể kiêm nhiệm qua PMC).
    Kiểm tra lý lịch, xung đột lợi ích. Không tuyển người của Bên bán hay nhà thầu cũ vào vị trí kiểm soát chi tiêu hoặc nghiệm thu.
    Chi phí bộ máy lõi 10–15 người khoảng 12–20 tỷ/năm [ƯỚC TÍNH].
  deal_protection: "CP nội bộ của User (CP số 5, 17): không ký SPA trước khi bộ máy lõi được bổ nhiệm. Long-stop date đủ dài để tuyển người, không để thời hạn 60 ngày của Bên bán quyết định."
  owner: "HĐQT và Tổng Giám đốc User"

- id: P-02
  domain: Triển khai
  title: "Năng lực tài chính chưa chứng minh: nhu cầu vốn đỉnh 955–2.450 tỷ (CTC theo QC); 350 tỷ trả cho chủ cũ không tính vào vốn chủ sở hữu của công ty dự án"
  description: >
    Theo mô hình CFO điều chỉnh bằng CTC của QC, nhu cầu vốn đỉnh khi mua 350 tỷ là:
    954.800.206.056 VNĐ (Cơ sở, T23); 1.653.613.663.986 VNĐ (Xấu, T28); 2.449.730.000.000 VNĐ (Xấu nhất, T38, đã gồm pháp lý chậm thêm 24 tháng).
    Tiền phải chi trong 60 ngày đầu: 434,1–668,4 tỷ. Ngay cả khi giá mua bằng 0, vốn đỉnh vẫn là 604,8 / 1.303,6 / 2.099,7 tỷ.
    Phép thử "chịu được kịch bản xấu nhất cộng 24 tháng chậm" đòi hỏi khoảng 2,45 nghìn tỷ vốn cam kết. User chưa cung cấp bằng chứng nào.
    350 tỷ trả cho chủ cũ đi ra ngoài công ty dự án. Vì vậy công ty vẫn phải được bơm vốn chủ sở hữu riêng để đáp ứng điều kiện vốn tối thiểu của chủ đầu tư [CẦN XÁC MINH tỷ lệ].
    Ngân hàng khó cho vay dự án khi đất còn thế chấp, chưa có GCN và có lịch sử huy động vốn sai điều kiện.
  evidence: "KHÔNG CÓ TÀI LIỆU về nguồn vốn của User. Số liệu: 03_finance_cfo.md §4.2 và đối chiếu lại của project-director (mục 3, X-01)"
  legal_basis: "Luật Đất đai 31/2024/QH15, Luật KD BĐS 29/2023/QH15, NĐ 96/2024/NĐ-CP: vốn chủ sở hữu tối thiểu của chủ đầu tư và doanh nghiệp kinh doanh BĐS [CẦN XÁC MINH tỷ lệ và điều khoản]"
  likelihood: 5
  impact: 5
  worst_case: "Đứt vốn ở tháng 12–28 khi đã chi 748–1.654 tỷ. Phải bán tháo vốn góp, hoặc ngân hàng xử lý tài sản bảo đảm. Nếu User đã ký bảo lãnh công ty mẹ, thiệt hại lan sang hoạt động kinh doanh chính của User."
  financial_exposure_vnd: 0   # rủi ro thanh khoản, xem F-07; không cộng
  mitigation: "HĐQT User phê duyệt kế hoạch vốn cam kết ≥ 1.654 tỷ (Xấu), có phương án dự phòng tới 2.450 tỷ hoặc ngưỡng dừng lỗ rõ ràng. Có thư cam kết tín dụng kèm điều kiện cụ thể. Tách bạch: phần vốn chủ bơm vào công ty dự án và phần giá trả cho Bên bán."
  deal_protection: "CP số 5: có cam kết tài trợ trước SPA. Giá cố định gần 0 và earn-out để giảm vốn đỉnh khoảng 350 tỷ. Thanh toán theo mốc."
  owner: "CFO và HĐQT User"

- id: P-03
  domain: Triển khai
  title: "Mô hình triển khai: tự quản lý không khả thi; thuê tư vấn QLDA (PMC) vẫn để rủi ro phối hợp cho User; tổng thầu thiết kế–thi công (D&B/EPC) sẽ loại trừ trách nhiệm phần cũ hoặc cộng phụ phí rủi ro"
  description: >
    So sánh 3 phương án cho một chủ đầu tư thiếu kinh nghiệm [ƯỚC TÍNH]:
    (a) Tự lập ban QLDA: chi phí trực tiếp thấp nhất (khoảng 2–3% CTC), nhưng cần 6–9 tháng để tuyển đủ người, và rủi ro phối hợp cao nhất. KHÔNG khuyến nghị.
    (b) Thuê PMC kết hợp nhiều gói thầu: thêm khoảng 2–4% CTC (14–40 tỷ). PMC không chịu trách nhiệm tài chính về chi phí vượt, rủi ro phối hợp vẫn thuộc chủ đầu tư.
    Vẫn cần đại diện chủ đầu tư để giám sát PMC.
    (c) Tổng thầu D&B/EPC trọn gói giá cố định: chuyển rủi ro phối hợp sang tổng thầu. Nhưng với công trình dở dang không có hồ sơ chất lượng, tổng thầu sẽ
    loại trừ trách nhiệm phần kết cấu cũ, hoặc cộng phụ phí rủi ro 10–15% (71–107 tỷ trên CTC Cơ sở 712 tỷ). Khoản này chưa có trong kịch bản Cơ sở của QC (QC chỉ tính 4% QLDA và tư vấn giám sát).
    Khuyến nghị: phương án lai. Kiểm định và gia cường phần cũ làm gói riêng trước. Sau đó ký D&B trọn gói cho phần hoàn thành. Có tư vấn giám sát và QS độc lập, và đại diện chủ đầu tư báo cáo HĐQT.
    Câu hỏi "ai giám sát người được thuê" phải có câu trả lời bằng tên người cụ thể.
  evidence: "KHÔNG CÓ TÀI LIỆU. Căn cứ suy luận: 02_construction_qc.md §5 (A6 quản lý dự án 4–5%), C-02 (nhà thầu mới không nhận trách nhiệm phần cũ)"
  legal_basis: "NĐ 210/2026/NĐ-CP về hợp đồng xây dựng (thay NĐ 37/2015 và 50/2021); Luật Xây dựng 135/2025/QH15: hình thức quản lý dự án [CẦN XÁC MINH]"
  likelihood: 4
  impact: 4
  worst_case: "User tự quản lý hoặc thuê PMC yếu. Phối hợp giữa các gói thầu đổ vỡ, khiếu nại phát sinh, chậm thêm 12 tháng (giá trị giảm khoảng 69–141 tỷ theo F-10 và X-06), CTC trượt sang kịch bản Xấu."
  financial_exposure_vnd: 107000000000   # phụ phí D&B chưa có trong CTC Cơ sở; là chi phí bù đắp năng lực, đưa vào lớp D
  mitigation: "Thuê tư vấn chiến lược đấu thầu. Lập yêu cầu của chủ đầu tư (employer's requirements) sau khi có kết quả kiểm định. Chọn 2–3 tổng thầu có kinh nghiệm tiếp nhận công trình dở dang để chào giá. Đưa phụ phí D&B vào định giá."
  deal_protection: "Đưa 71–107 tỷ phụ phí vào định giá, giảm giá cố định tương ứng. Không chấp nhận mức giá Bên bán tính theo giả định 'chỉ cần trả nợ là nhà thầu cũ thi công lại'."
  owner: "Giám đốc phát triển dự án (khi bổ nhiệm) + tư vấn đấu thầu + QC độc lập"

- id: P-04
  domain: Triển khai
  title: "Chuyển giao từ Bên bán: chưa có TSA, hồ sơ gốc có thể nằm trong tay nhà thầu, nhân sự chủ chốt có thể là đối tượng trách nhiệm cá nhân, quan hệ với cơ quan nhà nước phụ thuộc người cũ"
  description: >
    Sau khi nhận tiền, Bên bán không còn động cơ hỗ trợ. Hồ sơ đất, thuế, thiết kế, thư từ với cơ quan nhà nước và hợp đồng khách hàng nằm rải rác ở người cũ.
    Hồ sơ chất lượng có thể đang bị nhà thầu giữ làm đòn bẩy (QC §3).
    Nhân sự cũ là nguồn hiểu biết duy nhất về dự án, nhưng một số người có thể liên quan tới việc thu 90 tỷ (L-05). Giữ họ thì rủi ro, mất họ thì mất thông tin.
    Hồ sơ "chờ tính lại" tiền SDĐ và lịch sử làm việc với cơ quan đã sáp nhập (L-14) chỉ người cũ nắm.
  evidence: "KHÔNG CÓ TÀI LIỆU. Chưa có dự thảo SPA hay TSA. Liên quan: 02_construction_qc.md §3, C-02; 01_legal.md L-05, L-14"
  legal_basis: "Bộ luật Dân sự 91/2015/QH13: hợp đồng dịch vụ [CẦN XÁC MINH]; Luật Doanh nghiệp 59/2020/QH14: bàn giao hồ sơ, sổ sách khi chuyển nhượng vốn [CẦN XÁC MINH]"
  likelihood: 4
  impact: 4
  worst_case: "Sau closing, thiếu hồ sơ gốc về đất và khách hàng. Phải khảo sát, đo vẽ và lập lại hồ sơ, xin lại văn bản. Mất 3–6 tháng, tốn khoảng 30 tỷ. Người cũ rời đi và trở thành bên có lợi ích đối lập."
  financial_exposure_vnd: 30000000000   # khảo sát/lập lại hồ sơ khoảng 10–15 tỷ + 3–6 tháng chậm × 2–3 tỷ/tháng (QC §5) [ƯỚC TÍNH]
  mitigation: "Ký TSA 12–18 tháng: Bên bán hỗ trợ làm việc với cơ quan thuế, đất đai, xây dựng, ngân hàng và khách hàng. Phí TSA trả theo kết quả, khấu trừ vào earn-out. Lập danh mục hồ sơ gốc, bàn giao có biên bản. Kiểm tra lý lịch nhân sự chủ chốt trước khi quyết định giữ ai."
  deal_protection: "CP: bàn giao hồ sơ gốc (bao gồm phần đang ở nhà thầu, qua thỏa thuận ba bên ở CP số 13). TSA là phụ lục của SPA. Nếu Bên bán không hợp tác thì bị trừ vào earn-out hoặc escrow."
  owner: "Luật sư M&A + Giám đốc phát triển dự án"

- id: P-05
  domain: Triển khai
  title: "Quan hệ với khách hàng, cộng đồng và truyền thông: 120 khách đã chờ lâu, cư dân quanh một công trường bỏ hoang, nguy cơ khủng hoảng truyền thông lan sang thương hiệu và ngân hàng của User"
  description: >
    120 khách đã nộp khoảng 90 tỷ, dự án dừng 8 tháng. Thời điểm đổi chủ là lúc khách dễ hành động tập thể nhất (khiếu nại, tố giác, báo chí).
    Mọi lời hứa của User trước khi có phương án pháp lý có thể bị coi là xác lập nghĩa vụ mới.
    Cư dân quanh công trường chịu ảnh hưởng của công trình bỏ hoang (an toàn, lún nứt, C-06, C-11).
    User không có bộ phận chăm sóc khách hàng hay truyền thông khủng hoảng trong lĩnh vực BĐS. Thiệt hại về uy tín có thể lan sang hoạt động kinh doanh chính của User và quan hệ tín dụng của User.
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 1.8, 1.10, 3.4). Liên quan: L-01, L-05, F-06, C-06, C-11"
  legal_basis: "Luật KD BĐS 29/2023/QH15; BLDS 91/2015/QH13 [CẦN XÁC MINH], thuộc phạm vi legal-advisor"
  likelihood: 4
  impact: 4
  worst_case: "Khách hàng tố giác tập thể và báo chí đưa tin ngay sau công bố đổi chủ. Cơ quan chức năng vào cuộc, chặn cấp văn bản đủ điều kiện bán. Phải bán với chiết khấu 'dự án có vết'. Ngân hàng của User xem lại hạn mức của chính User."
  financial_exposure_vnd: 0   # gộp F-06 (khách) và kịch bản giá −10/−20% (CFO); không cộng
  mitigation: "Lập kế hoạch giao tiếp với khách hàng và cộng đồng trước khi công bố giao dịch. Chỉ đối thoại có kiểm soát (luật sư tham gia). Không hứa trước khi có phương án pháp lý. Có đường dây nóng, người phát ngôn. Khảo sát và lập biên bản hiện trạng nhà lân cận."
  deal_protection: "Bảo mật giao dịch cho tới khi đạt CP số 14. Bên bán chịu trách nhiệm và chi phí đàm phán với khách trước closing. MAC nếu xuất hiện tố giác."
  owner: "Trưởng kinh doanh và chăm sóc khách hàng (cần tuyển) + luật sư + truyền thông"

- id: P-06
  domain: Triển khai
  title: "Rủi ro quản trị quyết định: áp lực 60 ngày, sa vào vì chi phí đã bỏ ra, cố vấn do Bên bán giới thiệu, chưa có ngưỡng dừng lỗ hay phương án rút lui"
  description: >
    Thời hạn 60 ngày và khoản cọc 105 tỷ tạo áp lực khiến User bỏ qua thẩm định. Khi đã mất cọc hoặc đã trả 350 tỷ, User có xu hướng bơm tiếp để "cứu" khoản đã bỏ ra.
    HĐQT User không có thành viên kinh nghiệm BĐS để phản biện. Thường gặp: Bên bán giới thiệu đơn vị thẩm định giá, nhà thầu hay "người quen ở cơ quan nhà nước".
    Chưa có tiêu chí dừng ở từng mốc (ví dụ: CTC vượt X, thông báo tiền SDĐ vượt Y, khách không ký thì dừng).
  evidence: "00_cong_thong_tin.md câu 6 (điều kiện cọc 30%, 60 ngày); KHÔNG CÓ TÀI LIỆU về quy trình phê duyệt đầu tư của User"
  legal_basis: "Không áp dụng (quản trị)"
  likelihood: 4
  impact: 5
  worst_case: "Ký đặt cọc trong 2–3 tuần tới, mất 105 tỷ hoặc buộc trả nốt 245 tỷ. Sau đó tiếp tục bơm 600–2.100 tỷ vào một dự án không có kiểm soát."
  financial_exposure_vnd: 0   # thuộc lớp A (giá mua và cọc), không cộng
  mitigation: "HĐQT ban hành nghị quyết: (1) không ký văn bản ràng buộc trước khi có kết quả của vòng thẩm định 2; (2) ngưỡng dừng định lượng ở từng CP; (3) chỉ thuê tư vấn độc lập do User chọn; (4) lập hội đồng đầu tư có 1–2 chuyên gia BĐS độc lập."
  deal_protection: "Thanh toán theo mốc, có quyền rút lui ở mỗi mốc. Không có cọc mất trắng."
  owner: "HĐQT User"

- id: P-07
  domain: Triển khai
  title: "Lộ trình thủ tục với cơ quan nhà nước sau sắp xếp bộ máy: User không có kinh nghiệm và quan hệ làm việc; chuỗi thủ tục dài và nối tiếp nhau"
  description: >
    Chuỗi thủ tục phải đi qua: tiền SDĐ (quyết định giá đất cụ thể, thông báo thuế), xác nhận hoặc gia hạn tiến độ (điều chỉnh chủ trương đầu tư), GPXD hoặc điều chỉnh theo Luật 135/2025,
    thẩm duyệt PCCC, kiểm tra công tác nghiệm thu bù, văn bản đủ điều kiện bán, bảo lãnh ngân hàng, nghiệm thu PCCC, cấp GCN.
    Mỗi khâu đều có thể là điểm nghẽn. Sau khi sáp nhập tỉnh và chuyển sang chính quyền 2 cấp, cơ quan có thẩm quyền và người phụ trách hồ sơ đã thay đổi (L-14).
    Một chủ đầu tư mới, chưa có quan hệ làm việc, thường mất thêm 3–6 tháng mỗi khâu.
  evidence: "KHÔNG CÓ TÀI LIỆU. Liên quan L-07, L-10, L-11, L-14, C-10; knowledge_base/01_legal_laws/gxd_dau_tu_xay_dung_framework.md mục 1 (chuyển tiếp)"
  legal_basis: "Luật Xây dựng 135/2025/QH15, NĐ 217/2026, 207/2026; Luật KD BĐS 29/2023/QH15; Luật Đất đai 31/2024/QH15 [CẦN XÁC MINH toàn bộ]"
  likelihood: 4
  impact: 4
  worst_case: "Đủ điều kiện bán chậm tới closing + 24 tháng. Giá trị giảm khoảng 159 tỷ (F-10), vốn đỉnh vượt 1,18 nghìn tỷ (CFO) / khoảng 1,25 nghìn tỷ (CTC theo QC)."
  financial_exposure_vnd: 0   # gộp F-10; không cộng
  mitigation: "Thuê tư vấn thủ tục có kinh nghiệm tại địa phương, phí gắn với mốc. Lập bảng đối chiếu cơ quan cũ và cơ quan kế thừa (L-14). Gửi văn bản hỏi chính thức trước SPA về: tiền SDĐ, tiến độ, áp dụng quy chuẩn PCCC cho công trình dở dang."
  deal_protection: "Earn-out trừ theo mỗi tháng chậm so với mốc đủ điều kiện bán (CFO §7). Long-stop date gắn với văn bản của cơ quan nhà nước."
  owner: "Pháp chế BĐS + tư vấn thủ tục + Giám đốc phát triển dự án"

- id: P-08
  domain: Triển khai
  title: "Chủ đầu tư mới chưa có lịch sử dự án khó tiếp cận bảo lãnh ngân hàng cho nhà ở hình thành trong tương lai và tín dụng dự án; bảo lãnh công ty mẹ phá bỏ lá chắn trách nhiệm hữu hạn"
  description: >
    Không có bảo lãnh của ngân hàng thì không được bán nhà ở hình thành trong tương lai, nên doanh thu bị khoá.
    Ngân hàng sẽ yêu cầu giải chấp hoặc tái cấp vốn khoản 150 tỷ, yêu cầu tài sản bảo đảm bổ sung, và gần như chắc chắn yêu cầu User (công ty mẹ) bảo lãnh.
    Khi đó trách nhiệm hữu hạn của User trong công ty TNHH dự án không còn tác dụng: thiệt hại có thể vượt số vốn đã góp.
    Phí bảo lãnh chưa có trong mô hình CFO (CFO đã tự ghi nhận).
  evidence: "03_finance_cfo.md §2.2 (dòng 'Chi phí khác': chưa tính phí bảo lãnh); L-10; F-05. KHÔNG CÓ TÀI LIỆU về quan hệ tín dụng của User"
  legal_basis: "Luật KD BĐS 29/2023/QH15: bảo lãnh nghĩa vụ tài chính của chủ đầu tư khi bán nhà ở hình thành trong tương lai [CẦN XÁC MINH điều khoản]; Luật Các tổ chức tín dụng [CẦN XÁC MINH]"
  likelihood: 4
  impact: 5
  worst_case: "Không ngân hàng nào cấp bảo lãnh trong 12–18 tháng nên không bán được hàng. Hoặc có bảo lãnh nhưng phải kèm bảo lãnh công ty mẹ không giới hạn, khiến rủi ro của dự án lan sang toàn bộ bảng cân đối của User."
  financial_exposure_vnd: 20000000000   # phí bảo lãnh khoảng 1–2%/năm × dư bảo lãnh bình quân khoảng 500 tỷ × 2–2,5 năm [ƯỚC TÍNH]; lớp D
  mitigation: "Làm việc sơ bộ với 2–3 ngân hàng về bảo lãnh và tín dụng dự án trước SPA. Ưu tiên ngân hàng đang cho vay (thỏa thuận ba bên). Đặt trần cho bảo lãnh công ty mẹ."
  deal_protection: "CP số 12 (ngân hàng chấp thuận CoC hoặc tái cấp vốn). Phí bảo lãnh đưa vào định giá. Nghị quyết HĐQT giới hạn bảo lãnh công ty mẹ."
  owner: "CFO User"
```

Tóm tắt mức độ P-xx: **NGHIÊM TRỌNG** gồm P-01 (25), P-02 (25), P-06 (20), P-08 (20), P-03 (16), P-04 (16), P-05 (16), P-07 (16). Không có phát hiện P nào dưới mức NGHIÊM TRỌNG.

---

### 6. Lộ trình thực tế so với giả định của User

**Giả định ngầm của User / Bên bán:** ký trong tháng 12/2026; trả đủ 350 tỷ và coi như closing trong 60 ngày (khoảng tháng 02/2027); "dự án đã 70–80%", nên trả nợ nhà thầu xong là thi công lại ngay. Mô hình CFO cũng lấy T0 = closing sau 60 ngày: đủ điều kiện bán ở T12 (khoảng 02/2028), bàn giao T33 (khoảng 11/2029), cấp GCN T39 (khoảng 05/2030).

| Mốc | Thực tế (tính từ 02/12/2026) | Lịch dự kiến | Điểm nghẽn |
|---|---|---|---|
| LOI không ràng buộc, nạp Data Room, gói 0 khảo sát hiện trạng | 0–1 tháng | 12/2026–01/2027 | Bên bán có cho tiếp cận công trường không? Nhà thầu có chặn không? |
| Thẩm định đầy đủ: kiểm định QC 10–14 tuần; thẩm định pháp lý, tài chính, thuế | 1–4 tháng | 01–04/2027 | Phòng thí nghiệm, khoan lõi, quan trắc lún 2–3 chu kỳ |
| Ký SPA (chỉ khi vòng 2 đạt) | khoảng 4–5 tháng | 04–05/2027 | Bên bán chấp nhận tái cấu trúc giá |
| Hoàn tất CP để closing | **9–15 tháng** | **09/2027–03/2028** | Thông báo tiền SDĐ (giá đất cụ thể, cơ quan kế thừa) 3–9 tháng; ngân hàng chấp thuận 1–3 tháng; thỏa thuận với 120 khách 3–9 tháng; nhà thầu 2–6 tháng; xác nhận hoặc điều chỉnh tiến độ dự án 3–12 tháng |
| Chọn tổng thầu và PMC, tái khởi công | closing + 3–6 tháng | Q1–Q3/2028 | Tổng thầu yêu cầu kiểm định xong và hồ sơ chất lượng |
| Nghiệm thu bù phần móng, đủ điều kiện bán, có bảo lãnh ngân hàng | closing + **15–18 tháng** (CFO: T12) | Q1–Q3/2029 | Cơ quan chuyên môn chấp thuận kiểm định thay cho nghiệm thu; ngân hàng bảo lãnh cho chủ đầu tư mới (P-08) |
| Hoàn thành xây dựng | closing + 26–30 tháng (Cơ sở) / 36 (Xấu) / trên 48 (Xấu nhất) | Q4/2029–Q3/2030 / 2030–2031 / sau 2031 | Gia cường, PCCC theo quy chuẩn hiện hành, đấu nối |
| Nghiệm thu PCCC, kiểm tra công tác nghiệm thu, **bàn giao** | +3 tháng | **Q1/2030–Q4/2030** (Cơ sở) | Hồ sơ chất lượng phần cũ (C-01) |
| Cấp GCN cho người mua | bàn giao + 6–12 tháng | 2030–2031 | Phải hoàn thành nghĩa vụ tài chính về đất và hoàn công |

**So sánh với giả định:**
- Closing thực tế chậm hơn 7–13 tháng so với mốc 60 ngày.
- Bàn giao (Cơ sở) chậm hơn mốc ngầm của mô hình CFO khoảng 3–13 tháng. Ở kịch bản Xấu nhất, bàn giao rơi vào khoảng năm 2032.
- **Từ hôm nay tới khi khách nhận nhà: khoảng 38–48 tháng ở Cơ sở, 60–72 tháng ở Xấu nhất.**
- Hệ quả tài chính (đã chạy): đủ điều kiện bán chậm 6 tháng so với CFO thì giá trị Cơ sở là −103,2 tỷ; chậm 12 tháng thì −140,9 tỷ.
- **Rủi ro về thời gian (X-10):** lộ trình này có thể dài hơn thời gian gia hạn tiến độ còn lại theo pháp luật đất đai và đầu tư [CẦN XÁC MINH]. Cần kiểm tra trước khi tốn thêm chi phí thẩm định.

---

### 7. Top 5 rủi ro hợp nhất, deal-breakers hợp nhất, và phơi nhiễm hợp nhất

#### 7.1 Top 5 rủi ro hợp nhất

| # | Rủi ro hợp nhất | ID gốc | Điểm | Phơi nhiễm tính một lần (VNĐ) |
|---|---|---|---|---|
| 1 | **120 hợp đồng góp vốn (khoảng 90 tỷ) thu khi chưa đủ điều kiện: hợp đồng có thể vô hiệu, bị xử phạt, có dấu hiệu hình sự, dự án có thể bị kê biên.** User kế thừa 100%. Hợp đồng không bảo vệ được vì Bên bán mất khả năng bồi hoàn. | L-01, L-05, F-06, C-09, P-05 | 25 | 144.600.000.000 (nghĩa vụ). Nếu kê biên: mất toàn bộ tiền đã bỏ vào (lớp A + tiền đã bơm thêm) |
| 2 | **Giá 350 tỷ không có cơ sở: giá trị vốn góp âm hoặc xấp xỉ 0 ngay ở kịch bản Cơ sở khi dùng CTC của QC;** CTC 712–1.318 tỷ, gấp 2,0–3,8 lần giá mua. | F-01, C-03, F-09, C-01 | 25 | Lỗ danh nghĩa Xấu nhất 1.364.730.000.000 (chỉ số kết quả) |
| 3 | **User không có bộ máy và chưa chứng minh vốn,** trong khi vốn đỉnh là 955 / 1.654 / 2.450 tỷ. | P-01, P-02, F-07, L-15, P-08 | 25 | Thanh khoản: 434–668 tỷ trong 60 ngày; 748–1.510 tỷ đến tháng 12 |
| 4 | **Đất: 40% tiền SDĐ chưa xác định (111,6–230,1 tỷ) và nguy cơ bị thu hồi đất hoặc chấm dứt dự án vì chậm tiến độ.** Thời hạn gia hạn có thể ngắn hơn thời gian cần để hoàn thành. | L-02, F-03, L-07, L-14, X-10 | 25 / 20 | 230.080.000.000 (tiền SDĐ). Nếu bị thu hồi: thuộc lớp A |
| 5 | **Cơ cấu cọc 30% / 60 ngày đẩy toàn bộ rủi ro sang User trước khi có bất kỳ xác minh nào.** | L-03, F-02, P-06 | 25 | 105.000.000.000 cọc / 350.000.000.000 giá mua (lớp A) |

Ngay sau Top 5: ngân hàng có thể đòi nợ trước hạn 150 tỷ (L-06, F-05; 20); nhà thầu chính giữ công trường và hồ sơ, nợ 80–150 tỷ (C-02, L-09, F-04; 25); kết cấu và móng chưa kiểm chứng, có thể sai phép, PCCC chưa rõ (C-01, C-05, C-06, C-07, L-11; 20–25).

#### 7.2 Deal-breakers hợp nhất

| # | Deal-breaker | ID | Xử lý được bằng điều khoản hợp đồng? | Điều kiện để gỡ |
|---|---|---|---|---|
| DB-01 | Huy động vốn của 120 khách, nguy cơ hình sự và kê biên | L-01, L-05, F-06 | **KHÔNG.** Kê biên tác động lên tài sản công ty bất kể SPA; Bên bán mất thanh khoản | Phải là sự kiện đã xảy ra, không phải lời cam kết: truy vết được 90 tỷ; 100% khách ký thỏa thuận; xác minh độc lập không có tố giác hay điều tra (CP số 4, 14) |
| DB-02 | Giá 350 tỷ cố định, trong khi giá trị Cơ sở là −70 đến 0 tỷ | F-01, C-03 | Chỉ khi Bên bán chấp nhận giá cố định gần 0 và earn-out | Định giá lại sau kiểm định và có 1/500 (CP số 9) |
| DB-03 | Cọc 30% khi ký và 70% trong 60 ngày | L-03, F-02 | Có, bằng cách đàm phán lại | Không cọc, hoặc tối đa khoảng 2 tỷ vào escrow có hoàn trả; long-stop 9–15 tháng (CP số 1, 10) |
| DB-04 | 40% tiền SDĐ chưa xác định | L-02, F-03 | **KHÔNG**, nếu chưa có số chính thức | Thông báo nộp tiền chính thức, nộp thẳng vào ngân sách từ tiền giao dịch (CP số 11) |
| DB-05 | Nguy cơ thu hồi đất hoặc chấm dứt dự án; thời hạn còn lại không đủ | L-07, X-10 | **KHÔNG** | Văn bản của cơ quan có thẩm quyền, thời hạn ≥ 36 tháng từ closing (CP số 15) |
| DB-06 | Ngân hàng chưa chấp thuận CoC | L-06, F-05 | Không, nếu thiếu văn bản của ngân hàng | Văn bản chấp thuận hoặc thư tất toán kèm thỏa thuận ba bên (CP số 12) |
| DB-07 | Nhà thầu chính kiểm soát công trường và hồ sơ | C-02, L-09, F-04 | Không, nếu thiếu thỏa thuận ba bên | Thỏa thuận ba bên (CP số 13) |
| DB-08 | Kết cấu, móng, GPXD, PCCC chưa được kiểm chứng | C-01, C-05, C-06, C-07, L-11 | Không. Phải có kết quả kiểm định | Kiểm định gói 1–5 đạt, chi phí xử lý ≤ X (CP số 6, 7) |
| DB-09 | Data Room trống; quyền sở hữu phần vốn góp chưa xác minh | L-04, L-13, F-08 | Không | Hồ sơ đầy đủ, tra cứu độc lập (CP số 3, 4, 8, 16) |
| DB-10 | User chưa có năng lực triển khai và vốn cam kết | P-01, P-02, F-07 | Không. Đây là việc nội bộ của User | Bộ máy lõi và vốn cam kết ≥ 1.654 tỷ trước SPA (CP số 5, 17) |

#### 7.3 Phơi nhiễm hợp nhất KHÔNG TRÙNG LẶP (cho Excel; KHÔNG cộng dồn cột `financial_exposure_vnd` theo ID)

| Lớp | Nội dung | ID được tính | ID gộp vào, không cộng | Số tiền (VNĐ) |
|---|---|---|---|---|
| A | Giá mua / tiền cọc có thể mất trắng | F-02 (350) | L-03 (105), L-05, L-07, P-06 | **350.000.000.000** |
| B | Nghĩa vụ kế thừa, kịch bản xấu nhất của từng khoản (không tạo ra tài sản mới) | F-05 166,75; F-03 230,08; F-04 150; F-06 144,6; F-11 35; F-13 60 | L-06, L-02, C-02, L-09, L-01, C-09, L-08, L-16, L-12, P-05 | **786.430.000.000** |
| C | Chi phí hoàn thành vượt so với Cơ sở của QC, cộng các khoản kỹ thuật nằm ngoài CTC | C-03 606; C-05 50; C-11 15; C-12 5 | C-01, C-04, C-06, C-07, C-08 (đã nằm trong C-03 Xấu nhất); F-09 (đã thay bằng số QC) | **676.000.000.000** |
| D | Chi phí bù đắp năng lực triển khai chưa có trong mô hình | P-03 107; P-04 30; P-08 20 | P-01, P-02, P-07 | **157.000.000.000** |
| **Tổng gộp, không trùng lặp** | | | | **1.969.430.000.000** |

**Các chỉ số không cộng vào bảng trên (đọc riêng):**
- F-01: lỗ danh nghĩa sau khi đã trừ doanh thu, kịch bản Xấu nhất với CTC của QC, là **1.364.730.000.000 VNĐ**. Đây là con số "lỗ ròng" để báo cáo HĐQT.
- F-07 / P-02: thanh khoản, vốn đỉnh 954,8 / 1.653,6 / 2.449,7 tỷ.
- F-10: giá trị thời gian, đã nằm trong F-01.
- F-14: loại trừ lẫn nhau với F-01.
- L-04, L-08, L-13, L-14, L-15, F-08, F-12: chưa lượng hoá được. Các khoản này có số 0 vì chưa đo được, không có nghĩa là rủi ro bằng 0.
- Nghĩa vụ kế thừa đã biết ở kịch bản Cơ sở (CFO): khoảng 532,4 tỷ, lớn hơn giá mua 350 tỷ.

---

### 8. Phản biện các giả định của User (hợp nhất)

Mỗi giả định được kiểm tra theo 3 câu hỏi bắt buộc: (1) Có bằng chứng gì trong `project_data/`? (2) Nếu sai thì thiệt hại bao nhiêu? (3) Bên bán được lợi gì nếu User tin?

| Giả định | (1) Bằng chứng | (2) Nếu sai, thiệt hại | (3) Bên bán được lợi gì |
|---|---|---|---|
| "350 tỷ là giá hợp lý" | Không có | Trả thừa 350–420 tỷ: giá trị là −70 đến 0 tỷ (Cơ sở, CTC QC). Lỗ danh nghĩa 133,7–1.364,7 tỷ | Bán một công ty đang mất thanh khoản theo giá của công ty đã sạch nợ (CFO: kể cả khi đã sạch nợ cũng chỉ đáng khoảng 318 tỷ). Tiền vào túi chủ cũ, không vào dự án |
| "Mua vốn góp nhanh và gọn" | Không có | Kế thừa khoảng 532 tỷ (Cơ sở) đến 786 tỷ (Xấu nhất) nghĩa vụ, cộng rủi ro kê biên | Tránh việc cơ quan nhà nước xét điều kiện chuyển nhượng dự án. Rủi ro ở lại pháp nhân, chủ cũ rút tiền đi |
| "Đã xong 70% phần thô và 80% hạ tầng" | Không có biên bản nghiệm thu nào | Theo giá trị xây dựng, mới hoàn thành 22–33%. CTC 712–1.318 tỷ. Có thể phải phá dỡ (168 tỷ) | Biến "% số tầng đã lên" thành "% giá trị" để định giá |
| "40% tiền SDĐ chỉ là thủ tục chờ tính lại" | Không có thông báo nộp tiền | 111,6–230,1 tỷ, không được cấp GCN, không được bán | Chốt giá trước khi con số thật được công bố |
| "120 khách là doanh thu sẵn có" | Không có hợp đồng, không có sổ thu tiền | Là nợ 116–145 tỷ, kèm rủi ro hình sự và kê biên | 90 tỷ đã được tiêu. User là người phải giao nhà |
| "Cọc 30% / 60 ngày là thông lệ" | Không có dự thảo SPA | Mất 105 tỷ, hoặc trả nốt 245 tỷ khi chưa xác minh được gì | Khoá User lại trước khi thẩm định kịp phát hiện vấn đề |
| *(ngầm)* "Có vấn đề gì thì Bên bán bồi hoàn" | Không có thông tin nào về tài sản của Bên bán | Bồi hoàn không đòi được vì Bên bán mất thanh khoản (X-09) | Hứa những cam kết mà Bên bán biết mình không phải trả |
| *(ngầm)* "Trả nợ nhà thầu là thi công lại ngay" | Không có | Tranh chấp khối lượng, công trường tê liệt 6–18 tháng. Nhà thầu mới không bảo hành phần cũ. Phụ phí tổng thầu 71–107 tỷ (P-03) | Đẩy tranh chấp với nhà thầu sang User |
| *(ngầm)* "User thuê người là làm được" | Không có kế hoạch nhân sự | CTC trượt sang kịch bản Xấu (thêm 276 tỷ), chậm thêm 12 tháng (giá trị giảm 69–141 tỷ) | Người mua thiếu kinh nghiệm thì dễ chấp nhận giá và điều kiện hơn |
| *(ngầm)* "User đủ vốn" | Không có | Vốn đỉnh 955–2.450 tỷ. Đứt vốn dẫn tới mất toàn bộ tiền đã bỏ vào | Bên bán đã nhận đủ tiền trước khi User cạn vốn |

**Kịch bản xấu nhất theo 3 trục (hợp nhất):**
- **Pháp lý:** khách hàng tố giác, dự án bị kê biên nhiều năm; hoặc đất bị thu hồi khi đã hết thời hạn gia hạn, phần đã xây không được bồi thường.
- **Chất lượng công trình:** Block B phải phá dỡ phần thân, PCCC phải cải tạo kết cấu, CTC lên 1.318 tỷ, bàn giao sau năm 2031.
- **Dòng tiền:** vốn đỉnh 2.449,7 tỷ ở tháng 38. Lỗ danh nghĩa 1.364,7 tỷ. Nếu đã có bảo lãnh công ty mẹ, thiệt hại lan sang User.

---

### 9. Việc cần làm ngay (30 ngày tới)

| # | Việc | Ai làm | Chi phí ước tính [ƯỚC TÍNH] | Hạn |
|---|---|---|---|---|
| 1 | Gửi văn bản từ chối cơ cấu cọc 30% / 60 ngày. Đề xuất LOI không ràng buộc, độc quyền 120 ngày, không cọc (hoặc tối đa khoảng 2 tỷ vào escrow có hoàn trả), có điều khoản bảo mật | Luật sư M&A của User | 0,1–0,3 tỷ | Ngày 1–7 |
| 2 | HĐQT ra nghị quyết: không ký văn bản ràng buộc; ngưỡng dừng lỗ; chỉ dùng tư vấn độc lập do User chọn; lập hội đồng đầu tư có chuyên gia BĐS bên ngoài | HĐQT User | Nội bộ | Ngày 1–10 |
| 3 | Thuê ngay đại diện chủ đầu tư / Giám đốc phát triển dự án (dạng tư vấn cao cấp, sau chuyển thành biên chế) và QS trưởng | TGĐ User | 0,2–0,4 tỷ/tháng | Ngày 1–20 |
| 4 | Gửi danh mục hồ sơ cho Bên bán (Legal §5, CFO §8, QC §7a), hạn nộp 10–15 ngày làm việc. Mọi hồ sơ được commit vào `project_data/` | Luật sư + Bên bán | 0 | Ngày 1–20 |
| 5 | Tra cứu độc lập: đăng ký doanh nghiệp, giao dịch bảo đảm (quyền sử dụng đất và phần vốn góp), toà án và trọng tài, nợ thuế, đơn thư tố giác; kiểm tra lý lịch chủ sở hữu và người đại diện | Luật sư + dịch vụ thẩm tra | 0,1–0,3 tỷ | Ngày 5–25 |
| 6 | Gói 0 QC: khảo sát hiện trạng có định vị và thời gian, kiểm tra hầm, thép chờ, cẩu tháp. Đây cũng là phép thử quyền tiếp cận công trường | Kỹ sư kết cấu độc lập | 0,1–0,2 tỷ | Ngày 10–20 |
| 7 | Gặp trực tiếp (không qua Bên bán) nhà thầu chính và ngân hàng đang cho vay: xác nhận số nợ, điều khoản CoC, điều kiện giải chấp | Luật sư + CFO User + đại diện chủ đầu tư | 0,05 tỷ | Ngày 10–30 |
| 8 | Gửi văn bản hỏi chính thức cơ quan kế thừa về: tình trạng tiến độ dự án và thời hạn còn lại (X-10); tình trạng hồ sơ tiền SDĐ | Luật sư đất đai + tư vấn thủ tục | 0,1–0,2 tỷ | Ngày 10–30 |
| 9 | Khảo sát giá giao dịch thực trong bán kính 3–5 km (giá đã giao dịch, không phải giá chào) | Đơn vị nghiên cứu thị trường độc lập | 0,1–0,2 tỷ | Ngày 10–30 |
| 10 | CFO User lập kế hoạch vốn ≥ 1.654 tỷ (Xấu) / 2.450 tỷ (Xấu nhất); xin thư quan tâm của 2–3 ngân hàng về bảo lãnh nhà ở hình thành trong tương lai và tín dụng dự án | CFO User | Nội bộ | Ngày 10–30 |
| 11 | Nạp toàn văn văn bản luật vào `knowledge_base/` (Luật KD BĐS 29/2023, Luật Đất đai 31/2024, Luật Nhà ở 27/2023, Luật XD 135/2025 phần chuyển tiếp, NĐ 103/2024, 96/2024, BLDS, Luật DN; QCVN 06; suất vốn của BXD). Cho phép truy cập vbpl.vn / thuvienphapluat.vn rồi chạy `kb-indexer` để gỡ nhãn [CẦN XÁC MINH] | Main session / User | 0 | Ngày 1–14 |
| 12 | Khi có hồ sơ và kết quả gói 0: chạy lại toàn bộ pipeline (vòng thẩm định 2). Chỉ chi gói kiểm định 1–5 (7–13 tỷ) khi các việc 1, 5, 6, 8 không phát hiện deal-breaker mới | Main session + toàn bộ Hội đồng | Gói 1–5: 7–13 tỷ (sau ngày 30) | Sau ngày 30 |

**Ngân sách 30 ngày:** khoảng 1,0–2,0 tỷ VNĐ. **Toàn bộ vòng thẩm định 2** (kiểm định 7–13 tỷ, thẩm định pháp lý, tài chính, thuế 2–4 tỷ, thẩm định giá 0,3–0,5 tỷ): khoảng 10–17 tỷ VNĐ, khoảng 0,5–0,9% tổng phơi nhiễm hợp nhất. Đề nghị đàm phán để Bên bán chịu hoặc trừ vào giá.

---

**Ghi chú cho excel-assistant:**
- Phán quyết: **NO-GO**, tin cậy **Cao**.
- Dùng **mục 7.3** làm con số phơi nhiễm hợp nhất: **1.969.430.000.000 VNĐ** (tổng gộp, không trùng lặp). Lỗ ròng danh nghĩa xấu nhất: **1.364.730.000.000 VNĐ**.
- Áp dụng điểm mới theo **mục 4** cho F-02, F-07, F-09, F-10, F-12, F-13, F-14, L-11, L-12, L-15, C-09. Áp dụng con số phơi nhiễm mới cho F-01 và L-02.
- F-09 đánh dấu "gộp vào C-03".
- P-01..P-08 lấy theo YAML ở mục 5.

**File liên quan:**
- `/home/user/constructionLAB/outputs/DD_TEST-A_20261202/00_cong_thong_tin.md`
- `/home/user/constructionLAB/outputs/DD_TEST-A_20261202/01_legal.md`
- `/home/user/constructionLAB/outputs/DD_TEST-A_20261202/02_construction_qc.md`
- `/home/user/constructionLAB/outputs/DD_TEST-A_20261202/03_finance_cfo.md`
- `/home/user/constructionLAB/outputs/DD_TEST-A_20261202/cfo_model/model.py` (chỉ đọc, không sửa)
- Script đối chiếu của project-director (scratchpad, sẽ mất khi phiên kết thúc; nên sao chép vào `outputs/DD_TEST-A_20261202/pd_recon/`): `/tmp/claude-0/-home-user-constructionLAB/049ab34e-894d-57df-af2b-8f155fa9e992/scratchpad/pd/recon.py`, `/tmp/claude-0/-home-user-constructionLAB/049ab34e-894d-57df-af2b-8f155fa9e992/scratchpad/pd/recon2.py`

## BÁO CÁO TÀI CHÍNH: Khu dân cư Thử Nghiệm A

`clarification_status: worst_case_ordered` | Ngày: 2026-12-05 | Data Room: 0 file | KB `03_finance_tax_rules/`: trống

> **Cảnh báo phương pháp:** Data Room trống và không biết vị trí dự án. Vì vậy **mọi con số dưới đây là GIẢ ĐỊNH**, không phải dữ liệu của dự án. Mô hình DCF theo quý được chạy bằng Python thuần (`.venv` không có numpy). Script tạm nằm ở `/private/tmp/claude-1708397408/s/742039027074/scratchpad/dcf_model.py` và `/private/tmp/claude-1708397408/s/742039027074/scratchpad/run_all.py`. Thư mục scratchpad có thể bị xoá, nên main session cần chép ra nếu muốn giữ. Kết luận về **chiều hướng** (giá chào cao hơn giá trị) vẫn đúng trong mọi cấu hình giả định hợp lý đã thử. Còn **mức chênh** cụ thể phụ thuộc chủ yếu vào giá bán liền kề (xem bảng 2 chiều ở mục 4).

### Bảng giả định đầu vào (tất cả là GIẢ ĐỊNH)

| Nhóm | Giả định cơ sở | Ghi chú |
|---|---|---|
| Sản phẩm | 120 LK, lô 100 m², 320 m² sàn/căn; khối TM 9 tầng, GFA 18.000 m², sàn bán 70% = 12.600 m² | Chưa có QH 1/500 |
| Giá bán LK (độc lập, giá giao dịch, không phải giá chào) | 15 tỷ/căn | Giả định vùng ven đô thị lớn |
| Giá 35 HĐ góp vốn | Khoá ở 80% giá thị trường = 12 tỷ/căn; 90 tỷ đã thu **không còn trong công ty** | Worst: 70%, thêm 10 HĐ chưa công bố |
| Giá bán TM | 50 tr/m² sàn bán, bán lẻ trong 12 quý | Sản phẩm khó hấp thụ nhất |
| GDV cơ sở | 2.325.000.000.000 | 85×15 + 35×12 + 12.600×0,05 tỷ |
| Chi phí XD còn lại (chờ `construction-qc` thay số) | LK 8 tr/m², phần thô = 65%, 40 căn đã xong thô; TM 15 tr/m², đã làm 30%; hạ tầng 75 tỷ, đã làm 40% | Phần cứng còn lại 474.640.000.000 |
| Chi phí mềm + dự phòng | 8% + 10% phần cứng → C2C 560.075.200.000 | |
| Bán hàng / G&A | 3% doanh thu; 3 tỷ/quý | |
| Tiền SDĐ ước tính | 345 tỷ (12.000 m² đất ở × 25 tr + 3.000 m² TMDV × 15 tr) | Chưa có bảng giá đất tỉnh |
| Nợ vay | 300 tỷ, 11%/năm, trả 50% khi mở bán và 50% sau đó 1 năm | Worst: đòi nợ trước hạn ở Q1 |
| Nợ nhà thầu | 30 tỷ | Worst 80 tỷ |
| Cơ sở thuế lịch sử | 549 tỷ; TNDN 20%; giá mua vốn góp **không** được tính vào chi phí của công ty dự án | Worst 400 tỷ |
| Tiến độ | Thi công lại từ Q2, mở bán LK Q4, TM Q6; LK xây 6 quý, TM 8 quý; bán LK trong 8 quý | |
| Thu tiền | 30% khi ký HĐMB, 70% khi bàn giao | Giới hạn thu tiền trước bàn giao theo Luật KD BĐS 29/2023 [CẦN XÁC MINH] |
| Chi phí vốn chủ (hurdle) | 15%/năm | |
| Thanh toán giá mua | 30% Q0, 70% Q1 (theo đề xuất của Bên bán) | |

---

### 1. Kết luận tài chính một câu

Giá chào 1.200 tỷ **không hợp lý**. Nó cao hơn giá trị DCF cơ sở (492.098.493.881) **707.901.506.119 VNĐ (+144%)**, và cao hơn cả giá trị dự án "sạch" (không nợ, không nghĩa vụ, chưa bán căn nào: 1.038.738.684.189). Ở kịch bản Xấu nhất, giá trị vốn chủ **âm 821.017.630.028**. Mua ở 1.200 tỷ thì NPV âm trong cả 3 kịch bản (−690,9 tỷ / −1.234,0 tỷ / −1.960,8 tỷ).

### 2. Phản biện giả định của User

| Giả định ngầm của User | (1) Bằng chứng trong `project_data/`? | (2) Nếu sai thì thiệt hại | (3) Bên bán được lợi gì |
|---|---|---|---|
| "1.200 tỷ là giá thị trường" | KHÔNG CÓ: không có chứng thư thẩm định giá (3.8), không có phương án kinh doanh (3.7) | Để biện minh cho 1.200 tỷ ở hurdle 15%, LK phải bán **24,91 tỷ/căn** và TM **83 tr/m²**, tức GDV 3.583.726.261.910 (+54% so với GDV cơ sở). Trả thừa 707.901.506.119 ở ca cơ sở | Thu về giá trị "khi hoàn thành" trong khi Bên mua gánh C2C, nợ và rủi ro |
| "Đã nộp 70% tiền SDĐ" | KHÔNG CÓ chứng từ (1.4) | Nếu thực tế chưa nộp: phải nộp thêm 241,5 tỷ (70% × 345). Worst (xác định lại giá đất +30%, tiền chậm nộp): **524.055.000.000** phải nộp, cao hơn lời Bên bán 420.555.000.000 | Đẩy nghĩa vụ Nhà nước sang Bên mua sau khi đã nhận tiền |
| "35 khách đã trả ~90 tỷ = đã bán được hàng" | KHÔNG CÓ HĐ, không có sổ thu (1.8, 3.4) | Đây là **nợ**, không phải tài sản. Bên bán đã cầm 90 tỷ, công ty vẫn phải giao 35 căn với giá đã khoá. Riêng khoản này làm giá trị giảm 134.878.267.623; worst lên tới 373.757.142.857 | Đã tiêu tiền khách, nay bán luôn nghĩa vụ giao nhà cho User |
| "Thế chấp 300 tỷ là chuyện của ngân hàng" | KHÔNG CÓ HĐ tín dụng/thế chấp (1.7, 3.6) | Mua vốn góp là **kế thừa nguyên khoản nợ**. Thay đổi chủ sở hữu có thể kích hoạt đòi nợ trước hạn: 344.250.000.000 trả ngay trong Q1. Không giải chấp thì không bán được căn nào | Nhận đủ 1.200 tỷ mà không phải trả nợ 300 tỷ |
| "Trả 70% sau khi sang tên vốn góp là an toàn" | Không có | Đăng ký thay đổi thành viên là thủ tục hành chính, không chứng minh gì về tiền SDĐ, thế chấp hay khách hàng. Sau mốc đó User đã trả 100% giá mà các rủi ro vẫn còn nguyên: **1.200.000.000.000** mất đòn bẩy | Nhận tiền trước khi có bất kỳ xác minh nào |
| "Đủ vốn để làm tiếp" | Không có kế hoạch tài chính của User | Peak funding ở giá chào: **1.883.657.774.872** (quý 7); Xấu nhất **2.869.831.260.000**. Thiếu vốn giữa chừng thì dự án dừng, phạt chậm bàn giao tăng, nguy cơ thu hồi đất | Không liên quan, Bên bán đã thoát |
| "Tiến độ pháp lý vài tháng" | Không có lộ trình pháp lý | Chậm +12 tháng làm giảm giá trị 119.530.161.581; +24 tháng giảm 224.218.389.459 | Giấu chi phí thời gian vào giá |

Đây là User chưa từng vận hành dòng tiền dự án BĐS. Nhóm giả định trên là đúng cái bẫy kinh điển: định giá theo "giá thị trường × diện tích" rồi quên trừ C2C, nợ, tiền khách đã đóng và chi phí vốn.

### 3. Price bridge: Giá chào → Giá trị worst-case

Mỗi khoản là tác động lên **giá trị vốn chủ hợp lý** (PV ở hurdle 15%, đã quy đổi theo lịch trả 30/70). Các khoản được cộng dồn theo thứ tự, nên mức tác động của từng khoản phụ thuộc vị trí của nó trong chuỗi.

| # | Khoản điều chỉnh | amount_vnd | basis |
|---|---|---|---|
| 0 | **Giá chào của Bên bán** | **1.200.000.000.000** | Lời Bên bán |
| 1 | Phần giá vượt giá trị dự án "sạch" | −161.261.315.811 | DCF khi coi như không nợ, SDĐ đã nộp đủ, chưa bán căn nào = 1.038.738.684.189 |
| 2 | 35 HĐ góp vốn: 90 tỷ đã thu (Bên bán giữ) + giá khoá 80% | −134.878.267.623 | Giả định; KHÔNG CÓ HĐ |
| 3 | Nợ vay 300 tỷ + lãi 11%/năm | −294.330.849.419 | Lời Bên bán; KHÔNG CÓ HĐ tín dụng |
| 4 | Tiền SDĐ còn nợ 30% (đúng như lời Bên bán) | −87.219.976.664 | 30% × 345 tỷ (giả định) |
| 5 | Nợ nhà thầu cơ sở | −30.211.096.601 | Giả định 30 tỷ |
| = | **Giá trị hợp lý CƠ SỞ** | **492.098.493.881** | NPV = 0 tại hurdle 15% |
| 6 | Tiền SDĐ: không có chứng từ, coi 100% chưa nộp | −203.513.278.882 | worst_case_ordered |
| 7 | Tiền SDĐ: xác định lại giá đất +30% | −87.219.976.664 | Giả định; NĐ 103/2024 [CẦN XÁC MINH] |
| 8 | Tiền chậm nộp ~21,9% (0,03%/ngày × 730 ngày) | −63.670.582.965 | Mức 0,03%/ngày [CẦN XÁC MINH] (Luật Quản lý thuế, chưa có trong KB) |
| 9 | Nghĩa vụ NOXH nộp bằng tiền (20% đất ở × 25 tr/m²) | −50.562.305.312 | Luật Nhà ở 27/2023, NĐ 100/2024 [CẦN XÁC MINH] |
| 10 | Ngân hàng đòi nợ trước hạn (change of control) + lãi treo 33 tỷ | −37.264.286.463 | KHÔNG CÓ HĐ tín dụng |
| 11 | Nợ nhà thầu worst (80 tỷ) | −50.351.827.669 | Giả định |
| 12 | Thuế truy thu + phạt lịch sử (GTGT/TNDN tạm nộp trên 90 tỷ tiền khách + năm chưa thanh tra) | −29.683.355.098 | Giả định 30 tỷ |
| 13 | Thêm 10 HĐ góp vốn chưa công bố, giá khoá 70%, phạt chậm bàn giao 12%/năm | −92.971.086.774 | worst_case_ordered |
| 14 | Cơ sở tính thuế thấp hơn (chi phí lịch sử thiếu chứng từ, 400 tỷ) | −21.830.203.499 | Giả định |
| 15 | Chi phí xây dựng +30% | −121.304.813.574 | Chờ `construction-qc` |
| 16 | Giá bán −20% | −197.279.044.844 | Độ nhạy |
| 17 | Pháp lý chậm +24 tháng | −175.203.629.160 | Độ nhạy |
| 18 | Chi phí vốn / lãi suất +4 điểm | −72.350.419.103 | Độ nhạy |
| 19 | Tốc độ bán chậm 50% | −109.911.313.903 | Độ nhạy |
| = | **Giá trị WORST-CASE** | **−821.017.630.028** | Âm, tức là có trả 0 đồng thì cũng vẫn lỗ |

Tổng nghĩa vụ ẩn worst-case tính danh nghĩa, **phần tăng thêm** so với lời Bên bán (dòng 6 đến 13): **674.812.142.857** (SDĐ 420.555.000.000; NOXH 60.000.000.000; lãi treo 33.000.000.000; nhà thầu 50.000.000.000; thuế 30.000.000.000; HĐ ẩn 25.714.285.714; phạt chậm bàn giao 55.542.857.143).

### 4. Ma trận độ nhạy + NPV/IRR 3 kịch bản + peak funding

**4a. Độ nhạy từng biến, xuất phát từ ca cơ sở** (giá trị hợp lý cơ sở = 492.098.493.881; NPV tại giá 1.200 = −690.886.399.521)

| Biến | Giá trị hợp lý (VNĐ) | Δ so với cơ sở | NPV nếu trả 1.200 tỷ | Peak funding |
|---|---|---|---|---|
| Giá bán −10% | 385.029.884.400 | −107.068.609.481 | −795.381.510.022 | 1.899.779.794.537 |
| Giá bán −20% | 277.994.794.965 | −214.103.698.916 | −899.843.906.164 | 1.915.983.166.058 |
| Giá bán −30% | 171.004.741.479 | −321.093.752.402 | −1.004.262.348.841 | 1.932.295.838.090 |
| Chi phí XD +15% | 431.465.296.148 | −60.633.197.733 | −750.062.218.912 | 1.957.631.217.613 |
| Chi phí XD +30% | 370.832.098.416 | −121.266.395.465 | −809.238.038.303 | 2.031.604.660.354 |
| Pháp lý +12 tháng | 372.568.332.300 | −119.530.161.581 | −807.543.536.503 | 1.927.760.795.007 |
| Pháp lý +24 tháng | 267.880.104.422 | −224.218.389.459 | −909.715.480.206 | 1.971.863.815.141 |
| Lãi suất +2 điểm | 445.903.077.494 | −46.195.416.387 | −733.778.972.609 | 1.893.198.479.570 |
| Lãi suất +4 điểm | 402.172.390.306 | −89.926.103.575 | −774.060.812.940 | 1.902.739.184.268 |
| Tốc độ bán chậm 50% | 322.239.111.573 | −169.859.382.308 | −856.663.045.076 | 1.974.192.695.490 |

Thứ tự nhạy: **giá bán > pháp lý chậm > tốc độ bán > chi phí XD > lãi suất**. Quy tắc nhanh: mỗi 1 tỷ/căn giá LK (TM đổi cùng tỷ lệ) tương đương ~71,4 tỷ giá trị. Mỗi 100 tỷ C2C tăng thêm làm giảm ~72 tỷ giá trị.

**4b. Bảng 2 chiều: giá trị hợp lý theo giá LK × chi phí XD** (để User cắm giá giao dịch thực tế của khu vực vào)

| Giá LK (tỷ/căn), TM cùng tỷ lệ | C2C cơ sở | C2C +15% | C2C +30% |
|---|---|---|---|
| 9 | 64.077.197.157 | 3.505.831.823 | −57.065.533.511 |
| 12 | 277.994.794.965 | 217.386.160.103 | 156.777.525.241 |
| 15 (cơ sở) | 492.098.493.881 | 431.465.296.148 | 370.832.098.416 |
| 18 | 706.306.981.379 | 645.656.375.557 | 585.005.769.735 |
| 21 | 920.580.293.044 | 859.916.705.214 | 799.253.117.383 |
| **24,91** | **1.200.000.000.000** (hoà vốn ở giá chào) | | |

**4c. Ba kịch bản**

- **Cơ sở:** giả định ở bảng đầu.
- **Xấu:** giá −10%, chi phí XD +15%, pháp lý +12 tháng, lãi suất +2 điểm, tiền SDĐ 100% chưa nộp (không xác định lại giá), nhà thầu 53 tỷ, lãi treo 16,5 tỷ.
- **Xấu nhất:** giá −20%, chi phí XD +30%, pháp lý +24 tháng, lãi suất +4 điểm, bán chậm 50%, cộng toàn bộ nghĩa vụ ẩn worst (dòng 6 đến 14 của bridge).

| Chỉ số | Cơ sở | Xấu | Xấu nhất |
|---|---|---|---|
| GDV | 2.325.000.000.000 | 2.134.500.000.000 | 1.876.500.000.000 |
| C2C (cứng + mềm + dự phòng) | 560.075.200.000 | 644.086.480.000 | 728.097.760.000 |
| Tiền SDĐ + NOXH phải nộp | 103.500.000.000 | 345.000.000.000 | 584.055.000.000 |
| Thuế TNDN dự án | 187.504.960.000 | 69.845.704.000 | 0 (lỗ) |
| **Giá trị hợp lý (giá trần, NPV = 0 @15%)** | **492.098.493.881** | **−68.160.350.336** | **−821.017.630.028** |
| NPV nếu trả 1.200 tỷ | −690.886.399.521 | −1.233.991.773.738 | −1.960.812.750.345 |
| IRR vốn chủ nếu trả 1.200 tỷ | −8,2% | −14,1% | −13,6% |
| Lãi/lỗ danh nghĩa sau giá mua | −320.980.160.000 | −814.617.184.000 | −1.423.279.902.857 |
| Peak funding nếu trả 1.200 tỷ | 1.883.657.774.872 | 2.309.264.503.543 | 2.869.831.260.000 |
| Thời gian hoàn vốn | Không hoàn vốn | Không hoàn vốn | Không hoàn vốn |

Khi IRR âm thì nó không còn dùng để so sánh được nữa (chậm tiến độ có thể làm IRR âm "đỡ âm" hơn). Hãy đọc NPV và giá trị hợp lý.

**4d. Nếu đàm phán xuống thấp hơn**

| Giá mua | Cơ sở: NPV / IRR / peak | Xấu: NPV | Xấu nhất: NPV |
|---|---|---|---|
| 350 tỷ | 138.683.017.293 / 23,2% / 1.033.657.774.872 | −406.893.680.504 | −1.136.133.730.712 |
| 400 tỷ | 89.884.816.304 / 20,1% / 1.083.657.774.872 | −455.546.509.518 | −1.184.644.261,279 |
| 450 tỷ | 41.086.615.315 / 17,2% / 1.133.657.774.872 | −504.199.338.532 | −1.233.154.791.845 |

Ở giá 400 tỷ, biên an toàn chỉ là giá bán được phép giảm **8,6%** trước khi NPV về 0. Ở giá 1.200 tỷ, giá bán phải **tăng 66,1%**. Kết luận: giảm giá thôi thì không đủ. Các nghĩa vụ ẩn phải được trừ đồng-đổi-đồng qua công thức giá (mục 7), vì ca Xấu cho NPV âm ngay cả ở 350 tỷ.

### 5. Phát hiện (sắp xếp theo Điểm giảm dần)

```yaml
- id: F-01
  domain: Tài chính
  title: "Giá chào 1.200 tỷ cao hơn giá trị DCF cơ sở 707,9 tỷ, cao hơn cả giá trị dự án 'sạch'"
  description: "DCF theo quý (hurdle 15%, giả định GDV 2.325 tỷ) cho giá trị vốn chủ 492.098.493.881. Ngay cả khi coi như không có nợ vay, tiền SDĐ đã nộp đủ và chưa bán căn nào, giá trị cũng chỉ 1.038.738.684.189, vẫn thấp hơn 1.200 tỷ. Để giá 1.200 tỷ hợp lý thì LK phải bán 24,91 tỷ/căn và TM 83 tr/m² (GDV 3.583,7 tỷ, +54%). Nhiều khả năng 1.200 tỷ là giá trị khi hoàn thành do Bên bán tự vẽ, chưa trừ C2C, nợ và tiền khách đã đóng."
  evidence: "KHÔNG CÓ TÀI LIỆU. Thiếu 3.7 phương án kinh doanh, 3.8 chứng thư thẩm định giá, 3.1 BCTC (project_data/README.md). Mô hình: /private/tmp/claude-1708397408/s/742039027074/scratchpad/dcf_model.py"
  legal_basis: "Không áp dụng (định giá)"
  likelihood: 5
  impact: 5
  worst_case: "Trả 1.200 tỷ, kịch bản Xấu nhất xảy ra: NPV −1.960.812.750.345, lỗ danh nghĩa −1.423.279.902.857, mất toàn bộ vốn mua và phải bơm thêm."
  financial_exposure_vnd: 1960812750345
  mitigation: "Lấy giá giao dịch thực tế (không lấy giá chào) của LK/TM trong bán kính 3 km, 12 tháng gần nhất. Thuê thẩm định giá độc lập. Chạy lại mô hình với C2C của construction-qc."
  deal_protection: "Không đàm phán từ mốc 1.200 tỷ. Giá trần cơ sở 492 tỷ; mở đàm phán ở mức ≤ 350–400 tỷ, cộng công thức điều chỉnh giá trừ đồng-đổi-đồng mọi nghĩa vụ vượt mức đã công bố (mục 7)."
  owner: "CFO bên mua + đơn vị thẩm định giá độc lập"

- id: F-02
  domain: Tài chính
  title: "Cơ cấu 30% khi ký / 70% sau sang tên vốn góp: trả 100% giá trước khi xác minh bất kỳ rủi ro nào"
  description: "30% = 360 tỷ trả ngay khi ký, chưa có CP nào. 70% = 840 tỷ trả ngay khi đăng ký thay đổi thành viên, mà đây là thủ tục hành chính, không xác nhận gì về tiền SDĐ, giải chấp, khách hàng hay thuế. Bên bán đang có dấu hiệu thiếu tiền (đã dùng 90 tỷ tiền khách, vay 300 tỷ), nên 360 tỷ cọc gần như không đòi lại được nếu giao dịch đổ."
  evidence: "Lời Bên bán qua User (outputs/DD_khu-dan-cu-thu-nghiem-a_20261205/00_cong_thong_tin.md). KHÔNG CÓ dự thảo SPA."
  legal_basis: "Bộ luật Dân sự 91/2015/QH13 (đặt cọc) [CẦN XÁC MINH điều khoản]; Luật Doanh nghiệp 59/2020/QH14 (chuyển nhượng phần vốn góp) [CẦN XÁC MINH]"
  likelihood: 5
  impact: 5
  worst_case: "User trả đủ 1.200 tỷ ở Q1, sau đó phát hiện tiền SDĐ chưa nộp, ngân hàng đòi nợ, khách kiện. Không còn khoản giữ lại nào để bù trừ; muốn đòi Bên bán thì phải kiện một pháp nhân đã rút hết tiền."
  financial_exposure_vnd: 1200000000000
  mitigation: "Từ chối cơ cấu 30/70. Mọi khoản thanh toán phải gắn với mốc pháp lý có văn bản của cơ quan nhà nước hoặc ngân hàng."
  deal_protection: "Cọc ≤ 2% vào tài khoản phong toả; trả theo mốc CP; escrow 20–25% giá trong 24–36 tháng; cọc được hoàn kèm phạt cọc nếu CP không đạt; long-stop date (mục 7)."
  owner: "CFO + luật sư giao dịch bên mua"

- id: F-03
  domain: Tài chính
  title: "Tiền SDĐ 'đã nộp 70%' không có chứng từ: nghĩa vụ chưa xác định, worst 524 tỷ"
  description: "Ước tính tổng tiền SDĐ 345 tỷ (giả định, chưa có bảng giá đất tỉnh). Bên bán nói còn nợ 30% = 103,5 tỷ. Không có chứng từ thì phải coi 100% là chưa nộp, cộng rủi ro xác định lại giá đất theo khung pháp luật mới và tiền chậm nộp. Mua vốn góp nghĩa là công ty dự án vẫn là bên nợ Nhà nước, Bên mua kế thừa toàn bộ."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 1.4: quyết định giá đất, thông báo nộp tiền, chứng từ, xác nhận nghĩa vụ)"
  legal_basis: "Luật Đất đai 31/2024/QH15; NĐ 103/2024/NĐ-CP về tiền SDĐ, tiền thuê đất (knowledge_base/01_legal_laws/gxd_dau_tu_xay_dung_framework.md mục 3, 5) [CẦN XÁC MINH]; tiền chậm nộp 0,03%/ngày theo Luật Quản lý thuế [CẦN XÁC MINH, chưa có trong KB]"
  likelihood: 4
  impact: 5
  worst_case: "Phải nộp 345 × 1,3 = 448,5 tỷ, cộng 75,555 tỷ tiền chậm nộp, tổng 524.055.000.000 (hơn lời Bên bán 420.555.000.000). Nếu không nộp thì không được cấp GCN cho khách, không bán được, có nguy cơ bị thu hồi đất."
  financial_exposure_vnd: 524055000000
  mitigation: "Yêu cầu: quyết định phê duyệt giá đất, thông báo nộp tiền, giấy nộp tiền vào NSNN có xác nhận KBNN, văn bản xác nhận nghĩa vụ tài chính của cơ quan thuế. Tự tra bảng giá đất tỉnh và hệ số để ước tính độc lập."
  deal_protection: "CP: văn bản của cơ quan thuế xác nhận số đã nộp và số còn nợ. Công thức giá: trừ đồng-đổi-đồng mọi khoản vượt 103,5 tỷ, kể cả tiền chậm nộp. Bồi hoàn không giới hạn mức (fundamental indemnity) cho nghĩa vụ đất phát sinh từ trước ngày chuyển giao. Khoản còn nợ thì trích từ giá mua để nộp thẳng cho NSNN."
  owner: "CFO + legal-advisor"

- id: F-04
  domain: Tài chính
  title: "90 tỷ tiền 35 khách góp vốn là nợ thực sự, tiền không còn trong công ty"
  description: "Bên mua sẽ phải giao 35 căn theo giá đã khoá (giả định 80% giá thị trường), trong khi 90 tỷ đã thu không nằm trong công ty (worst_case). Như vậy User trả tiền cho Bên bán rồi lại tự bỏ tiền xây nhà cho khách của Bên bán. HĐ góp vốn có thể là huy động vốn sai luật, dẫn tới tranh chấp đòi hoàn tiền kèm lãi và phạt. Ngoài ra còn rủi ro HĐ chưa công bố, bán trùng."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 1.8 toàn bộ HĐ khách hàng, 3.4 sổ chi tiết tiền thu)"
  legal_basis: "Luật Nhà ở 27/2023/QH15; Luật KD BĐS 29/2023/QH15 (điều kiện huy động vốn, bán nhà hình thành trong tương lai) [CẦN XÁC MINH]"
  likelihood: 5
  impact: 4
  worst_case: "45 HĐ (thêm 10 chưa công bố), tiền đã thu 115.714.285.714 không còn; giá khoá 70% nên mất 202,5 tỷ so với giá thị trường; phạt chậm bàn giao 12%/năm là 55.542.857.143. Tổng 373.757.142.857."
  financial_exposure_vnd: 373757142857
  mitigation: "Đối chiếu từng HĐ với sổ ngân hàng. Gửi thư xác nhận độc lập tới từng khách (số tiền, giá, hạn bàn giao, phạt). Truy dòng tiền 90 tỷ đã đi đâu."
  deal_protection: "Bên bán cam đoan danh sách HĐ là đầy đủ. Công thức giá trừ 100% tiền khách đã thu, cộng chênh lệch giá khoá so với thị trường. Mọi HĐ ngoài danh sách do Bên bán bồi hoàn không giới hạn mức. Escrow riêng cho tranh chấp khách hàng."
  owner: "CFO + legal-advisor"

- id: F-05
  domain: Tài chính
  title: "Peak funding 1.884 tỷ ở giá chào, worst 2.870 tỷ; năng lực tài chính của User chưa được chứng minh"
  description: "Nhu cầu vốn đỉnh rơi vào quý 7 (sau ký ~21 tháng), sau khi đã trả giá mua, nộp tiền SDĐ, trả nợ để giải chấp và xây dựng, trước khi tiền bàn giao về. Ngay cả ở giá 400 tỷ, peak vẫn là 1.083.657.774.872. Lãi suất +4 điểm làm giảm giá trị 89.926.103.575. Ngoài ra, điều kiện vốn chủ sở hữu tối thiểu của nhà đầu tư dự án có sử dụng đất cũng có thể áp dụng."
  evidence: "KHÔNG CÓ kế hoạch tài chính của User; kết quả mô hình mục 4c, 4d"
  legal_basis: "Luật Đất đai 31/2024/QH15, NĐ 102/2024/NĐ-CP (điều kiện năng lực tài chính, vốn chủ sở hữu của nhà đầu tư) [CẦN XÁC MINH]"
  likelihood: 4
  impact: 5
  worst_case: "Hết vốn giữa chừng. Thi công dừng, phạt chậm bàn giao tăng, ngân hàng xử lý tài sản thế chấp, phải bán tháo dự án dưới giá trị."
  financial_exposure_vnd: 2869831260000
  mitigation: "User lập kế hoạch nguồn vốn cho peak funding Xấu nhất cộng 15% dự phòng, kèm cam kết tín dụng có điều kiện từ ngân hàng trước khi ký. Ghi chú: khoản exposure ở đây là nhu cầu vốn, không phải lỗ."
  deal_protection: "CP tài chính của bên mua (financing condition). Quyền rút lui hoàn cọc nếu ngân hàng không cấp tín dụng dự án."
  owner: "CFO + Hội đồng quản trị bên mua"

- id: F-06
  domain: Tài chính
  title: "Nợ vay 300 tỷ, QSDĐ đang thế chấp: rủi ro đòi nợ trước hạn khi đổi chủ và kẹt giải chấp"
  description: "Mua vốn góp thì khoản nợ ở lại công ty. HĐ tín dụng thường có điều khoản thay đổi chủ sở hữu. Chưa biết lãi đã trả hay còn treo, chưa biết có cam kết chéo cho khoản vay khác của Bên bán không. Không giải chấp thì không thể ký HĐMB hay cấp GCN cho khách."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 1.7, 3.6)"
  legal_basis: "Bộ luật Dân sự 91/2015/QH13 (biện pháp bảo đảm) [CẦN XÁC MINH]; điều khoản HĐ tín dụng (chưa có)"
  likelihood: 4
  impact: 4
  worst_case: "Ngân hàng đòi nợ trước hạn ở Q1: gốc 300 tỷ + lãi treo 33 tỷ + 1 quý lãi = 344.250.000.000 trả ngay, đẩy peak funding lên. Nếu có cam kết chéo cho khoản vay của nhóm Bên bán thì nợ có thể lớn hơn mức đã công bố."
  financial_exposure_vnd: 344250000000
  mitigation: "Lấy xác nhận dư nợ (gốc, lãi, phí, nợ quá hạn) do ngân hàng ký. Đọc toàn bộ HĐ tín dụng, thế chấp, bảo lãnh. Đàm phán với ngân hàng về cơ chế giải chấp theo căn."
  deal_protection: "CP: văn bản ngân hàng chấp thuận thay đổi chủ sở hữu và cam kết giải chấp theo căn (hoặc tái cấp vốn). Trả nợ trực tiếp từ giá mua cho ngân hàng. Bên bán cam đoan không có bảo lãnh hay cam kết chéo; bồi hoàn nếu sai."
  owner: "CFO"

- id: F-07
  domain: Tài chính
  title: "Thời gian chờ pháp lý chưa xác định: mỗi 12 tháng chậm mất ~110–120 tỷ giá trị"
  description: "Mô hình cơ sở giả định mở bán sau 12 tháng. Chậm +12 tháng làm giảm 119.530.161.581; +24 tháng giảm 224.218.389.459. Trong lúc chờ vẫn phải trả lãi vay, G&A, phạt chậm bàn giao cho 35 khách, và dự án có thể bị coi là chậm tiến độ sử dụng đất."
  evidence: "KHÔNG CÓ lộ trình pháp lý (thiếu 1.1, 1.6, 1.9, 2.3)"
  legal_basis: "Luật Xây dựng 135/2025/QH15 (hiệu lực 01/07/2026, chuyển tiếp); Luật KD BĐS 29/2023/QH15 (điều kiện bán nhà hình thành trong tương lai) (knowledge_base/01_legal_laws/gxd_dau_tu_xay_dung_framework.md mục 1) [CẦN XÁC MINH]"
  likelihood: 4
  impact: 4
  worst_case: "Chậm 24 tháng cộng phạt chậm bàn giao, rồi bị xử lý chậm tiến độ đất. Giá trị giảm 224.218.389.459 trước khi tính rủi ro thu hồi đất."
  financial_exposure_vnd: 224218389459
  mitigation: "legal-advisor lập lộ trình thủ tục còn thiếu kèm thời gian thực tế tại địa phương. CFO tính chi phí giữ dự án theo tháng."
  deal_protection: "Thanh toán theo mốc pháp lý. Giá giảm theo số tháng chậm so với mốc cam kết (ví dụ trừ 10 tỷ/tháng, cần chuẩn hoá theo mô hình). Long-stop date."
  owner: "CFO + legal-advisor"

- id: F-08
  domain: Tài chính
  title: "GDV chưa có căn cứ giá giao dịch; giá −30% xoá 321 tỷ giá trị"
  description: "Không có dữ liệu giá giao dịch thực tế, cơ cấu sản phẩm hay tốc độ hấp thụ. GDV cơ sở 2.325 tỷ là giả định. Giá bán là biến nhạy nhất của mô hình."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 3.7, 3.8, dữ liệu thị trường)"
  legal_basis: "Không áp dụng"
  likelihood: 3
  impact: 5
  worst_case: "Giá −30%: giá trị còn 171.004.741.479. Kết hợp giá LK 9 tỷ/căn với C2C +30% thì giá trị âm 57.065.533.511."
  financial_exposure_vnd: 321093752402
  mitigation: "Thu thập ≥ 20 giao dịch thực tế đã công chứng hoặc qua ngân hàng định giá. Khảo sát hấp thụ sàn TM. Thẩm định giá độc lập."
  deal_protection: "Giá mua neo theo GDV độc lập. Bên bán cam đoan về các HĐ đã ký; không chấp nhận phương án kinh doanh của Bên bán làm căn cứ giá."
  owner: "CFO + đơn vị thẩm định giá"

- id: F-09
  domain: Tài chính
  title: "Cost-to-complete và nợ nhà thầu chưa xác định"
  description: "C2C giả định 560.075.200.000 (chờ construction-qc thay số). Phần đã thi công có thể phải kiểm định hoặc gia cố. Nợ nhà thầu và tiền giữ lại bảo hành chưa biết; nhà thầu có thể giữ công trường cho đến khi được trả nợ."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 3.2, 3.3, 2.6)"
  legal_basis: "NĐ 210/2026/NĐ-CP về hợp đồng xây dựng; NĐ 37/2015, 50/2021 cho HĐ cũ (knowledge_base/01_legal_laws/gxd_dau_tu_xay_dung_framework.md mục 3) [CẦN XÁC MINH]"
  likelihood: 4
  impact: 3
  worst_case: "C2C +30% làm giảm 121.266.395.465; nợ nhà thầu 80 tỷ thay vì 30 tỷ thêm 50.000.000.000. Tổng 171.266.395.465."
  financial_exposure_vnd: 171266395465
  mitigation: "Đối chiếu công nợ có xác nhận ba bên (nhà thầu, công ty, tư vấn giám sát). construction-qc kiểm định độc lập. Lập C2C chi tiết theo hạng mục."
  deal_protection: "Công thức giá trừ toàn bộ nợ nhà thầu đã đối chiếu. Nợ phát sinh ngoài danh sách do Bên bán bồi hoàn. Nhà thầu ký biên bản từ bỏ quyền giữ công trường."
  owner: "construction-qc + CFO"

- id: F-10
  domain: Tài chính
  title: "Thuế: truy thu lịch sử, không được nâng cơ sở thuế (step-up), rủi ro thuế chuyển nhượng vốn của Bên bán"
  description: "(1) Tiền thu từ khách (90 tỷ) có thể chưa kê khai GTGT/TNDN tạm nộp. (2) Mua vốn góp thì giá mua 1.200 tỷ KHÔNG trở thành chi phí của công ty dự án; công ty vẫn nộp TNDN 20% trên doanh thu trừ giá vốn lịch sử (ca cơ sở: 187.504.960.000). Nói cách khác, User trả premium mà không được khấu trừ thuế. (3) Thuế trên lãi chuyển nhượng vốn là nghĩa vụ của Bên bán, nhưng có rủi ro cơ quan thuế coi giao dịch là chuyển nhượng dự án trá hình."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 3.5, 3.1, 1.13)"
  legal_basis: "Luật thuế TNDN, Luật thuế GTGT, Luật Quản lý thuế (KB 03_finance_tax_rules trống) [CẦN XÁC MINH toàn bộ]"
  likelihood: 3
  impact: 4
  worst_case: "Truy thu và phạt lịch sử 30 tỷ. Thêm vào đó, nếu Bên bán không nộp thuế chuyển nhượng vốn hoặc giao dịch bị tái định danh: giả định vốn điều lệ 200 tỷ, lãi 1.000 tỷ × 20% = 200 tỷ có thể bị truy về phía công ty hoặc người mua. Tổng 230.000.000.000."
  financial_exposure_vnd: 230000000000
  mitigation: "Tax DD độc lập cho mọi năm chưa quyết toán hoặc chưa thanh tra. Xin xác nhận nghĩa vụ thuế của cơ quan thuế. Tư vấn thuế về cấu trúc (mua vốn góp hay chuyển nhượng dự án) để so sánh lợi ích step-up với điều kiện pháp lý."
  deal_protection: "Bồi hoàn thuế cho mọi kỳ trước ngày chuyển giao, thời hạn ≥ thời hiệu truy thu [CẦN XÁC MINH]. Escrow thuế. Bên bán chứng minh đã kê khai, nộp thuế chuyển nhượng vốn trước khi nhận đợt cuối; nếu luật yêu cầu khấu trừ tại nguồn thì Bên mua giữ lại."
  owner: "CFO + tư vấn thuế"

- id: F-11
  domain: Tài chính
  title: "Không rõ dòng tiền đã huy động (300 tỷ vay + 90 tỷ khách) đi đâu; rủi ro bảo lãnh và giao dịch với bên liên quan"
  description: "Nguồn vốn đã huy động ít nhất 390 tỷ cộng vốn chủ, trong khi khối lượng thi công giả định mới khoảng 177,6 tỷ. Nếu tiền đã chuyển sang bên liên quan thì công ty dự án có thể đang mang các khoản phải thu không đòi được, bảo lãnh hoặc cam kết cho nhóm Bên bán."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 3.1, 1.13, sao kê ngân hàng)"
  legal_basis: "Luật Doanh nghiệp 59/2020/QH14 (giao dịch với người có liên quan) [CẦN XÁC MINH]"
  likelihood: 3
  impact: 4
  worst_case: "Công ty dự án là bên bảo lãnh cho khoản vay khác của nhóm Bên bán, hoặc có khoản phải trả bên liên quan bị đòi sau ngày chuyển giao. Chưa lượng hoá được."
  financial_exposure_vnd: 0
  mitigation: "Phân tích nguồn và sử dụng vốn từ BCTC kiểm toán và sao kê ngân hàng. Tra CIC. Liệt kê mọi giao dịch với bên liên quan."
  deal_protection: "Cam đoan không có bảo lãnh hay nợ bên liên quan. Tất toán mọi số dư với bên liên quan trước closing. Cam kết không rò rỉ giá trị (no leakage) kể từ ngày khoá sổ."
  owner: "CFO + kiểm toán độc lập"

- id: F-12
  domain: Tài chính
  title: "Khối thương mại 12.600 m² sàn bán là sản phẩm khó hấp thụ; bán chậm 50% mất 170 tỷ"
  description: "Khối TM chiếm ~27% GDV cơ sở (630 tỷ), mới xong móng và 3 tầng, phải đầu tư tiếp ~189 tỷ phần cứng. Sàn TM trong khu dân cư thường bán chậm hoặc phải bán sỉ với chiết khấu sâu."
  evidence: "KHÔNG CÓ nghiên cứu thị trường"
  legal_basis: "Không áp dụng"
  likelihood: 4
  impact: 3
  worst_case: "Tốc độ bán giảm 50% trên toàn dự án: giá trị giảm 169.859.382.308. Riêng khối TM, nếu không bán được thì phải giữ lại cho thuê, khoá vốn hàng trăm tỷ."
  financial_exposure_vnd: 169859382308
  mitigation: "Nghiên cứu thị trường TM. Cân nhắc phương án bán sỉ hoặc tìm đối tác vận hành. Tính riêng NPV khối TM để xem có nên tách hoặc định giá riêng."
  deal_protection: "Định giá khối TM riêng trong công thức giá. Có thể thêm earn-out: trả thêm cho Bên bán chỉ khi khối TM bán đạt mức giá X."
  owner: "CFO + bộ phận kinh doanh"

- id: F-13
  domain: Tài chính
  title: "Nghĩa vụ nhà ở xã hội có thể phải nộp bằng tiền"
  description: "Dự án nhà ở thương mại có thể phải dành quỹ đất NOXH hoặc nộp tiền thay thế, tuỳ quy mô và địa phương. Chưa có văn bản xác định nghĩa vụ."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 1.11)"
  legal_basis: "Luật Nhà ở 27/2023/QH15; NĐ 100/2024/NĐ-CP (knowledge_base/01_legal_laws/gxd_dau_tu_xay_dung_framework.md mục 3) [CẦN XÁC MINH tỷ lệ và ngưỡng áp dụng]"
  likelihood: 3
  impact: 3
  worst_case: "Nộp tiền tương đương 20% đất ở × 25 tr/m² = 60.000.000.000 (giả định)."
  financial_exposure_vnd: 60000000000
  mitigation: "legal-advisor xác định nghĩa vụ NOXH theo quyết định chủ trương và quy định của tỉnh."
  deal_protection: "Trừ vào giá nếu nghĩa vụ chưa hoàn thành. Bồi hoàn."
  owner: "legal-advisor + CFO"
```

Bảng điểm: F-01 25, F-02 25 (NGHIÊM TRỌNG); F-03 20, F-04 20, F-05 20 (NGHIÊM TRỌNG); F-06 16, F-07 16, F-08 15 (NGHIÊM TRỌNG); F-09 12, F-10 12, F-11 12, F-12 12 (CAO); F-13 9 (CAO).

### 6. Deal-breakers tài chính

Gặp bất kỳ điều nào dưới đây thì kết luận là NO-GO cho tới khi được khắc phục:

1. **Giá ≥ 1.200 tỷ.** NPV âm ở cả 3 kịch bản, kể cả khi mọi lời Bên bán là đúng (giá trị sạch 1.038,7 tỷ < 1.200 tỷ). Mọi mức giá trên 492 tỷ đều phá huỷ giá trị ở ca cơ sở.
2. **Cơ cấu 30/70 không gắn mốc pháp lý.** Không ký nếu Bên bán không chấp nhận thanh toán theo mốc và có escrow.
3. **Không có văn bản của cơ quan thuế xác nhận nghĩa vụ tiền SDĐ** (đã nộp, còn nợ, tiền chậm nộp). Khoản dao động 420,6 tỷ phụ thuộc vào đúng một tài liệu này.
4. **Ngân hàng không chấp thuận thay đổi chủ sở hữu và không cam kết giải chấp theo căn.**
5. **Không có danh sách đầy đủ, đã đối chiếu độc lập, các HĐ khách hàng** kèm cam đoan và bồi hoàn không giới hạn mức cho HĐ ngoài danh sách.
6. **User không chứng minh được nguồn vốn ≥ peak funding** của kịch bản Xấu, cộng 15% dự phòng (ở giá 400 tỷ: ≥ 1.509.264.503.543 × 1,15).

### 7. Cơ cấu thanh toán & điều khoản bảo vệ đề xuất

**7a. Giá: công thức thay cho giá cố định (completion accounts)**

```
Giá vốn góp = EV thoả thuận (trên giả định đất sạch, đã nộp đủ SDĐ, không nợ)
              − Dư nợ vay thực tế + lãi treo + phí trả trước hạn (theo xác nhận của ngân hàng)
              − Tiền SDĐ còn phải nộp + tiền chậm nộp (theo xác nhận của cơ quan thuế)
              − 100% tiền khách đã thu + chênh lệch giá khoá so với giá thị trường độc lập
              − Nợ nhà thầu/nhà cung cấp đã đối chiếu + tiền giữ lại bảo hành
              − Thuế truy thu đã xác định + nghĩa vụ NOXH bằng tiền
              ± Vốn lưu động thực tế so với mức chuẩn tại ngày chuyển giao
```

- Mức neo ca cơ sở: EV ≈ 1.039 tỷ, giá vốn góp cơ sở ≈ 492 tỷ (giá trần, chưa có biên an toàn).
- **Đề xuất mở đàm phán: 350–400 tỷ giá vốn góp**, với giả định các nghĩa vụ không vượt mức đã công bố (nợ ≤ 300 tỷ, SDĐ còn nợ ≤ 103,5 tỷ, tiền khách ≤ 90 tỷ / 35 HĐ, nhà thầu ≤ 30 tỷ). Phần vượt trừ đồng-đổi-đồng.
- Không dùng locked box cho tới khi có BCTC kiểm toán đáng tin. Nếu dùng thì phải kèm cam kết không rò rỉ giá trị (no leakage) và bồi hoàn đồng-đổi-đồng cho mọi khoản rò rỉ.

**7b. Lịch thanh toán gắn mốc** (minh hoạ ở P = 400 tỷ)

| Đợt | Điều kiện giải ngân | % | VNĐ |
|---|---|---|---|
| Cọc | Ký SPA; tiền vào tài khoản phong toả do bên mua chỉ định; hoàn 100% kèm phạt cọc nếu CP không đạt | 2% | 8.000.000.000 |
| 1 | Toàn bộ CP đạt: xác nhận tiền SDĐ của cơ quan thuế; ngân hàng chấp thuận đổi chủ và cam kết giải chấp; đối chiếu độc lập HĐ khách hàng; BCTC kiểm toán; DD hoàn tất không có phát hiện NGHIÊM TRỌNG mới. Ưu tiên trả thẳng cho NSNN/ngân hàng thay cho Bên bán | 25% | 100.000.000.000 |
| 2 | Đăng ký thay đổi thành viên; bàn giao con dấu, tài khoản, hồ sơ gốc, quyền quản lý công trường | 20% | 80.000.000.000 |
| 3 | Tiền SDĐ được quyết toán: có văn bản xác nhận không còn nợ nghĩa vụ đất (kể cả NOXH) | 15% | 60.000.000.000 |
| 4 | Có văn bản đủ điều kiện bán nhà hình thành trong tương lai, và giải chấp được căn đầu tiên | 15% | 60.000.000.000 |
| Escrow | Giữ 24–36 tháng cho bồi hoàn (thuế, khách hàng, nhà thầu, bên liên quan); giải toả theo đợt nếu không có khiếu nại | 23% | 92.000.000.000 |
| **Tổng** | | **100%** | **400.000.000.000** |

**7c. Điều khoản bảo vệ**

- **Escrow 92 tỷ không đủ** để phủ nghĩa vụ ẩn worst-case (674,8 tỷ danh nghĩa). Vì vậy bắt buộc thêm: (i) công thức giá trừ đồng-đổi-đồng; (ii) bồi hoàn **không giới hạn mức** cho nhóm nghĩa vụ cốt lõi (đất, tiền SDĐ, HĐ khách hàng, thuế trước ngày chuyển giao, bảo lãnh ẩn); (iii) **tài sản bảo đảm cho nghĩa vụ bồi hoàn**: bảo lãnh ngân hàng của Bên bán, bảo lãnh của công ty mẹ hoặc cổ đông, hoặc cầm cố tài sản khác.
- **Long-stop date** (ví dụ 6 tháng): quá hạn mà CP chưa đạt thì Bên mua được rút lui, nhận lại cọc kèm phạt cọc.
- **MAC:** có quyết định thu hồi đất, kê biên, khởi kiện của khách, hay ngân hàng đòi nợ trước closing thì được rút lui.
- **Cam kết vận hành từ ngày ký tới closing:** không ký HĐ khách mới, không vay thêm, không thanh toán cho bên liên quan, không sửa điều lệ, không giải ngân quá mức đã duyệt.
- **Điều chỉnh giá theo tiến độ pháp lý:** mốc 3 hoặc mốc 4 trễ so với lịch cam kết thì phần giá còn lại giảm theo tháng (khoảng 10 tỷ/tháng, tính từ độ nhạy +12 tháng = −119,5 tỷ; cần chuẩn hoá lại khi có mô hình thật).
- **Thuế chuyển nhượng vốn:** Bên bán nộp; nếu pháp luật yêu cầu khấu trừ thì Bên mua giữ lại từ giá [CẦN XÁC MINH].
- Cân nhắc **earn-out** cho khối TM thay cho trả trước.

### 8. Danh mục tài liệu phải yêu cầu (ưu tiên giảm dần, theo mã `project_data/README.md`)

1. **1.4** Quyết định giá đất, thông báo nộp tiền SDĐ, giấy nộp tiền có xác nhận KBNN, văn bản xác nhận nghĩa vụ của cơ quan thuế.
2. **1.7 / 3.6** HĐ tín dụng, HĐ thế chấp, xác nhận dư nợ do ngân hàng ký, điều khoản thay đổi chủ sở hữu, cam kết chéo, bảo lãnh.
3. **1.8 / 3.4** Toàn bộ HĐ khách hàng, sổ chi tiết thu tiền, sao kê ngân hàng nhận tiền, danh sách khiếu nại.
4. **3.1** BCTC kiểm toán 3 năm và BCTC quản trị gần nhất; sổ chi tiết công nợ bên liên quan; sao kê toàn bộ tài khoản.
5. **3.2 / 3.3** Tổng mức đầu tư được duyệt, chi phí luỹ kế theo hạng mục, danh sách HĐ thi công kèm giá trị đã nghiệm thu, đã trả và còn nợ.
6. **3.5** Quyết toán thuế, biên bản thanh tra, xác nhận nghĩa vụ thuế; tờ khai GTGT/TNDN đối với tiền thu từ khách.
7. **1.13** GCN ĐKDN, điều lệ, sổ đăng ký thành viên, vốn điều lệ thực góp (để xác định lãi chuyển nhượng vốn của Bên bán), nghị quyết về giao dịch.
8. **1.11** Văn bản về nghĩa vụ NOXH và hạ tầng phải bàn giao.
9. **1.9** Văn bản đủ điều kiện bán nhà hình thành trong tương lai, HĐ bảo lãnh ngân hàng.
10. **3.7 / 3.8** Phương án kinh doanh của Bên bán (chỉ để phản biện), chứng thư thẩm định giá.
11. Ngoài Data Room: ≥ 20 giao dịch LK/TM thực tế khu vực trong 12 tháng; bảng giá đất và hệ số của tỉnh (lưu vào `knowledge_base/03_finance_tax_rules/`); kế hoạch nguồn vốn của User.

### 9. Nguồn đã tham chiếu

- `knowledge_base/INDEX.md` (cập nhật 2026-12-05): KB chỉ có 1 file; `03_finance_tax_rules/` trống.
- `knowledge_base/01_legal_laws/gxd_dau_tu_xay_dung_framework.md` mục 1 (thời điểm áp dụng Luật XD 135/2025, bộ luật đất đai, nhà ở, KD BĐS), mục 2 (Luật 31/2024, 27/2023, 29/2023, 59/2020, 91/2015), mục 3 (NĐ 103/2024, 102/2024, 100/2024, 96/2024, 210/2026), mục 5 (bản đồ chủ đề). Mọi căn cứ đều ở trạng thái [CẦN XÁC MINH], chưa có toàn văn.
- `project_data/README.md`: danh mục hồ sơ 1.4, 1.7, 1.8, 1.9, 1.11, 1.13, 3.1–3.8.
- `outputs/DD_khu-dan-cu-thu-nghiem-a_20261205/00_cong_thong_tin.md`: dữ kiện User và `worst_case_ordered`.
- Mô hình tính toán (tạm, trong scratchpad): `/private/tmp/claude-1708397408/s/742039027074/scratchpad/dcf_model.py`, `/private/tmp/claude-1708397408/s/742039027074/scratchpad/run_all.py`.
- Chưa có trong KB, đều gắn [CẦN XÁC MINH]: Luật Quản lý thuế (tiền chậm nộp), Luật thuế TNDN, Luật thuế GTGT, quy định thuế chuyển nhượng vốn, bảng giá đất tỉnh.

### Câu hỏi còn mở

1. 1.200 tỷ là giá vốn góp (nợ 300 tỷ ở lại công ty), hay là giá trên cơ sở không tiền mặt, không nợ? Nếu là trường hợp sau thì giá vốn góp thực là ~900 tỷ, vẫn cao hơn giá trị cơ sở ~408 tỷ.
2. Vị trí dự án và giá giao dịch thực tế: biến quyết định toàn bộ mức chênh.
3. C2C từ `construction-qc` để thay số giả định 560 tỷ.
4. Bên bán là tổ chức hay cá nhân, trong nước hay nước ngoài (cơ chế thuế chuyển nhượng vốn)?

Status: DONE_WITH_CONCERNS
Summary: Giá chào 1.200 tỷ cao hơn giá trị DCF cơ sở 707,9 tỷ (giá trị hợp lý 492,1 tỷ) và thậm chí cao hơn giá trị dự án "sạch" 1.038,7 tỷ; kịch bản Xấu nhất cho giá trị vốn chủ âm 821,0 tỷ. Đề xuất từ chối cơ cấu 30/70, chuyển sang giá theo công thức (350–400 tỷ) trả theo mốc pháp lý, có escrow và bồi hoàn không giới hạn mức.
Concerns/Blockers: (1) Data Room trống và không biết vị trí, nên GDV, tiền SDĐ và C2C đều là giả định; mức chênh nhạy nhất với giá bán LK (~71,4 tỷ giá trị cho mỗi 1 tỷ/căn). (2) KB `03_finance_tax_rules/` trống, mọi căn cứ thuế và tiền SDĐ gắn [CẦN XÁC MINH]. (3) C2C là số tạm, cần đối chiếu với construction-qc. (4) `.venv` không có numpy, mô hình viết bằng Python thuần, script chỉ nằm trong scratchpad tạm.

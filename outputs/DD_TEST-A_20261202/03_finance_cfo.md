<!-- Biên bản gốc: báo cáo nguyên văn của agent `finance-cfo`, trích tự động từ transcript (SubagentHandback), không tóm tắt, không sửa. -->

## BÁO CÁO TÀI CHÍNH — Dự án TEST-A (mua 100% vốn góp Công ty TNHH Dự án TEST-A)

> clarification_status: **clarified**. Dữ liệu giả định để test quy trình, nhưng được thẩm định như một thương vụ thật.
> **Cảnh báo về cơ sở dữ liệu:** `project_data/` trống (0 hồ sơ) và `knowledge_base/03_finance_tax_rules/` cũng trống. Mọi dữ kiện đầu vào là lời Bên bán kể lại qua User. Mọi con số định lượng dưới đây là **GIẢ ĐỊNH CFO** (bảng 2.2), được chọn độc lập và cố ý không lạc quan. Chúng phải được thay bằng số liệu từ hồ sơ khi Data Room có tài liệu. Mô hình dòng tiền tính theo tháng bằng `.venv/bin/python`. Script nằm ở `/tmp/claude-0/-home-user-constructionLAB/049ab34e-894d-57df-af2b-8f155fa9e992/scratchpad/model.py` (kèm `np_shim.py`, `run2.py`, `bridge.py`, `extra.py`). Thư mục scratchpad sẽ mất khi phiên kết thúc; main session nên sao chép vào `outputs/DD_TEST-A_20261202/` nếu muốn lưu lại.

---

### 1. Kết luận tài chính một câu

**Giá chào 350.000.000.000 VNĐ không hợp lý.** Giả định CFO kịch bản Cơ sở như sau: chỉ tính 2 block, giá bán ròng 35 triệu/m², hurdle 18%/năm. Với giả định đó, 100% vốn góp chỉ đáng khoảng **4.837.713.901 VNĐ** (thấp hơn giá chào 345.162.286.099 VNĐ). Ở kịch bản Xấu và Xấu nhất, giá trị vốn góp **âm** lần lượt 378.586.870.063 VNĐ và 937.121.496.153 VNĐ. Muốn giá 350 tỷ đứng được thì giá bán ròng thực tế phải đạt **≥ 54,8 triệu/m²**, cao hơn giả định thị trường 56%. Ngược lại, Bên bán phải chứng minh bằng quy hoạch 1/500 rằng phần đất còn lại của 5 ha có sản phẩm bán được khác.

Một điểm định vị quan trọng khi đàm phán: nếu Bên bán **tự trả hết** nợ ngân hàng, nợ nhà thầu, 40% tiền SDĐ và thuế **trước closing**, vốn góp mới đáng khoảng **318.480.916.753 VNĐ**. Như vậy giá 350 tỷ là giá của một công ty **đã sạch nợ**, trong khi công ty TEST-A đang gánh khoảng 532 tỷ nghĩa vụ.

---

### 2. Phản biện giả định của User

#### 2.1 Trả lời 3 câu hỏi bắt buộc (Luật 1) cho từng giả định ngầm của User

| Giả định ngầm của User | (1) Bằng chứng trong `project_data/`? | (2) Nếu sai thì thiệt hại bao nhiêu? | (3) Bên bán được lợi gì nếu User tin? |
|---|---|---|---|
| "350 tỷ là giá hợp lý cho 100% vốn góp" | **KHÔNG CÓ.** Không có chứng thư thẩm định giá (3.8), BCTC (3.1) hay tổng mức đầu tư (3.2) | Trả thừa 345.162.286.099 VNĐ (Cơ sở, theo NPV). Lỗ danh nghĩa (chưa chiết khấu) 141.937.280.000 VNĐ (Cơ sở) đến 869.227.980.000 VNĐ (Xấu nhất) | Bán công ty đang mất thanh khoản theo giá của một công ty sạch nợ, rồi rút 350 tỷ ra khỏi hệ thống. **Tiền này trả cho chủ cũ, không vào dự án** |
| "Chỉ phải trả 350 tỷ" | KHÔNG CÓ | Tổng giá mua thực (EV điều chỉnh, chưa gồm cost-to-complete) là **882.367.000.000 VNĐ (Cơ sở) đến 1.158.056.000.000 VNĐ (Xấu nhất)** | Đẩy toàn bộ nợ (NH, nhà thầu, tiền SDĐ, khách hàng, thuế) sang User. Vì đây là mua vốn góp, công ty dự án vẫn mang nguyên các nghĩa vụ này |
| "Đã nộp 60% tiền SDĐ, 40% còn lại chờ tính lại" | KHÔNG CÓ (thiếu hồ sơ 1.4: quyết định giá đất, thông báo, chứng từ nộp) | Phần còn lại cộng khoản thu bổ sung: 111.552.000.000 VNĐ (Cơ sở) đến 230.080.000.000 VNĐ (Xấu nhất). Chưa nộp thì chưa có GCN, chưa đủ điều kiện bán và nguy cơ bị thu hồi đất | Con số "còn 40%" nghe nhỏ. Thực tế đơn giá đất được xác định lại theo bảng giá mới có thể làm khoản này tăng gấp 1,5–2 lần, cộng tiền chậm nộp |
| "Dư nợ vay khoảng 150 tỷ" | KHÔNG CÓ (thiếu 1.7, 3.6: hợp đồng tín dụng, xác nhận dư nợ) | Ngân hàng đòi trước hạn khi thay đổi chủ sở hữu: phải trả 150 tỷ cộng 10–15 tỷ lãi phạt ngay khi closing | Che giấu khả năng khoản vay **đã quá hạn**. Nhà thầu ngừng 8 tháng vì bị nợ là dấu hiệu mất thanh khoản |
| "90 tỷ thu của 120 khách là chuyện bình thường" | KHÔNG CÓ (thiếu 1.8, 1.9, 3.4) | Gánh nặng kinh tế 116.100.000.000 VNĐ đến 144.600.000.000 VNĐ, chưa tính phạt hành chính hoặc rủi ro hình sự (do legal-advisor đánh giá) | 90 tỷ đã được Bên bán tiêu. User phải giao căn hộ mà không thu lại được khoản đó |
| "Cọc 30%, trả 70% trong 60 ngày là chấp nhận được" | Không áp dụng | Mất cọc 105.000.000.000 VNĐ nếu User không thu xếp kịp 245 tỷ. Trả đủ 350 tỷ trước khi có bất kỳ điều kiện tiên quyết (CP) nào | Khóa User lại trước khi due diligence kịp phát hiện nợ ẩn. Thời hạn 60 ngày ngắn hơn thời gian cơ quan thuế ra thông báo tiền SDĐ và ngân hàng chấp thuận CoC |
| "User đủ vốn" (ngầm định) | KHÔNG CÓ bằng chứng nguồn vốn | Peak funding **881.378.204.023 VNĐ** (Cơ sở) đến **1.954.227.980.000 VNĐ** (Xấu nhất) | Nếu User đứt vốn giữa chừng, Bên bán đã nhận đủ tiền, còn User mất quyền kiểm soát hoặc phải bán tháo |

#### 2.2 Bộ giả định CFO, kịch bản Cơ sở (đều là GIẢ ĐỊNH, chưa có nguồn)

| Nhóm | Giả định | Thay bằng hồ sơ nào |
|---|---|---|
| Sản phẩm | 2 block: GFA 60.000 m², NSA bán được 40.000 m² (gồm thương mại khối đế). **Phần đất còn lại của 5 ha được định giá bằng 0** vì không có 1/500 | 1.6, 2.2 |
| Giá bán | 35 triệu/m² NSA, là giá giao dịch thực đã trừ VAT và phí bảo trì, không phải giá chào | Khảo sát giá giao dịch độc lập |
| 120 HĐ góp vốn | 8.400 m², giá trị HĐ 252 tỷ (30 triệu/m², thấp hơn thị trường), đã thu 90 tỷ. Phạt chậm bàn giao 5% giá trị HĐ | 1.8, 3.4 |
| Xây dựng | Suất 12 triệu/m² GFA, tổng 720 tỷ. Phần thô chiếm 45% và đã xong 70%, tức đã thi công 226,8 tỷ. Còn lại 493,2 tỷ, cộng 5% phụ phí tái huy động nhà thầu, 6% chi phí mềm, 5% dự phòng, ra **574.824.600.000 VNĐ** | 3.2, 3.3, báo cáo `construction-qc` |
| Hạ tầng | Tổng 100 tỷ, đã xong 80%, còn 20 tỷ | 3.2 |
| Kiểm định, gia cố | 5% giá trị phần thô đã làm cộng 3 tỷ kiểm định, ra 14.340.000.000 VNĐ (công trình ngừng 8 tháng, chưa nghiệm thu) | 2.5, 2.6, `construction-qc` |
| Tiền SDĐ | Tổng gốc 200 tỷ, đã nộp 60% = 120 tỷ. Phần 40% còn lại = 80 tỷ × hệ số định giá lại 1,2 × (1 + 5,4%/năm × 3 năm), ra **111.552.000.000 VNĐ**, nộp ở tháng 6 | 1.2, 1.4 |
| Ngân hàng | 150 tỷ, lãi 10%/năm. Ngân hàng chấp thuận CoC; trả gốc trong 12 tháng kể từ khi mở bán | 1.7, 3.6 |
| Nhà thầu | Nợ 80 tỷ (khoảng 26% giá trị đã thi công), trả ở tháng 1 để tái khởi công | 3.3 |
| Thuế ẩn | 10 tỷ (VAT/TNDN tạm nộp trên 90 tỷ thu của khách, cộng phạt và chậm nộp) | 3.5 |
| TNDN dự án | 20%. Giá vốn lịch sử được trừ 497 tỷ. **Khoản 350 tỷ trả cho chủ cũ không được trừ** ở cấp công ty dự án | 3.1, 3.5 |
| Tiến độ | Closing T0; tái khởi công T6; thi công 24 tháng, hoàn thành T30; đủ điều kiện bán T12; bán trong 24 tháng; bàn giao T33; cấp GCN T39 | 1.9, 2.3 |
| Thu tiền khách | 30% khi ký, 40% theo tiến độ, 25% khi bàn giao, 5% khi cấp GCN [tỷ lệ trần thanh toán theo Luật KD BĐS 29/2023 — CẦN XÁC MINH] | — |
| Vốn | Hurdle 18%/năm, gồm chi phí vốn cộng phần bù rủi ro cho dự án dở dang, vướng pháp lý và bên mua thiếu kinh nghiệm. Không có vay dự án mới, nên IRR dự án = IRR vốn chủ | Nguồn vốn của User |
| Chi phí khác | Giữ công trường 0,3 tỷ/tháng; G&A 0,5 tỷ/tháng; bán hàng và marketing 3% doanh thu mới. **Chưa tính** phí bảo lãnh ngân hàng cho nhà ở hình thành trong tương lai, nên mô hình còn thiên lạc quan ở điểm này | — |

**Kịch bản Xấu:** giá bán −10%; chi phí xây dựng +15%; pháp lý +12 tháng; lãi suất và hurdle +2 điểm %; tiền SDĐ hệ số 1,5; nợ nhà thầu 110 tỷ; 50% khách đòi hoàn tiền (lãi 10%/năm × 3 năm); thuế ẩn 20 tỷ; nghĩa vụ NOXH bằng tiền 30 tỷ; ngân hàng đòi nợ trước hạn ngay khi closing kèm 10 tỷ lãi phạt; gia cố 10%.

**Kịch bản Xấu nhất:** giá bán −20%; chi phí +30%; pháp lý +24 tháng; lãi suất +4 điểm; tốc độ bán chậm 50%; tiền SDĐ hệ số 2,0 cộng 0,03%/ngày × 4 năm [mức chậm nộp — CẦN XÁC MINH]; nợ nhà thầu 150 tỷ; 100% khách đòi hoàn tiền; thuế ẩn 35 tỷ; NOXH 60 tỷ; ngân hàng đòi trước hạn kèm 15 tỷ lãi phạt; gia cố 15% cộng 5 tỷ kiểm định.

---

### 3. Price bridge

#### 3.1 Cầu nối A: từ giá chào (equity) đến tổng giá mua thực và tổng vốn phải bỏ ra (danh nghĩa, chưa chiết khấu)

| # | Khoản mục | Cơ sở (VNĐ) | Xấu (VNĐ) | Xấu nhất (VNĐ) | Căn cứ |
|---|---|---|---|---|---|
| 1 | Giá chào 100% vốn góp | 350.000.000.000 | 350.000.000.000 | 350.000.000.000 | Câu trả lời 6 tại Cổng |
| 2 | Dư nợ vay ngân hàng | 150.000.000.000 | 150.000.000.000 | 150.000.000.000 | Câu trả lời 3 (lời kể) |
| 3 | Lãi vay; lãi phạt quá hạn nếu bị đòi trước hạn | 21.875.000.000 | 11.500.000.000 | 16.750.000.000 | GĐ 10%/năm; phạt 10–15 tỷ |
| 4 | 40% tiền SDĐ còn lại cộng thu bổ sung/chậm nộp | 111.552.000.000 | 139.440.000.000 | 230.080.000.000 | GĐ: tổng gốc 200 tỷ; hệ số 1,2 / 1,5 / 2,0 |
| 5 | Nghĩa vụ NOXH bằng tiền | 0 | 30.000.000.000 | 60.000.000.000 | GĐ [Luật Nhà ở 27/2023 — CẦN XÁC MINH] |
| 6 | Nợ nhà thầu và khiếu nại do ngừng thi công | 80.000.000.000 | 110.000.000.000 | 150.000.000.000 | GĐ |
| 7 | Nghĩa vụ kinh tế với 120 khách góp vốn | 144.600.000.000 | 116.100.000.000 | 117.000.000.000 | Cơ sở: (giá trị thị trường 8.400 m² − 162 tỷ còn thu) + phạt chậm. Xấu nhất: hoàn 90 tỷ × (1 + 10% × 3) |
| 8 | Thuế ẩn, phạt, chậm nộp | 10.000.000.000 | 20.000.000.000 | 35.000.000.000 | GĐ |
| 9 | Kiểm định và gia cố phần thô | 14.340.000.000 | 29.082.000.000 | 49.226.000.000 | GĐ |
| **=** | **TỔNG GIÁ MUA THỰC (EV điều chỉnh)** | **882.367.000.000** | **956.122.000.000** | **1.158.056.000.000** | |
| 10 | Xây dựng còn lại (gồm tái huy động, chi phí mềm, dự phòng) | 574.824.600.000 | 661.048.290.000 | 747.271.980.000 | GĐ |
| 11 | Hạ tầng còn lại | 20.000.000.000 | 23.000.000.000 | 26.000.000.000 | GĐ |
| 12 | Giữ công trường và G&A | 21.300.000.000 | 21.300.000.000 | 24.300.000.000 | GĐ |
| 13 | Bán hàng, marketing 3% | 33.180.000.000 | 33.831.000.000 | 33.600.000.000 | GĐ |
| 14 | TNDN dự án | 10.265.680.000 | 0 | 0 | 20%; không được trừ khoản 350 tỷ |
| **=** | **TỔNG VỐN PHẢI BỎ RA** | **1.541.937.280.000** | **1.695.301.290.000** | **1.989.227.980.000** | |
| | GDV 40.000 m² theo giá thị trường giả định | 1.400.000.000.000 | 1.260.000.000.000 | 1.120.000.000.000 | 35 / 31,5 / 28 triệu/m² |
| | **Lãi/(lỗ) danh nghĩa nếu mua giá 350 tỷ** | **(141.937.280.000)** | **(435.301.290.000)** | **(869.227.980.000)** | |
| | Biên lợi nhuận trên GDV | −10,1% | | | |

Ở kịch bản Cơ sở, khoản 7 cao hơn Xấu nhất. Lý do: nếu giữ hợp đồng, User phải giao 8.400 m² trị giá 294 tỷ mà chỉ thu thêm được 162 tỷ, vì 90 tỷ đã nằm trong túi Bên bán. Nếu hoàn tiền, User trả 117 tỷ nhưng được bán lại căn hộ theo giá thị trường. Cả hai cách đều cho thấy **90 tỷ này là nợ thực**.

#### 3.2 Cầu nối B: từ GDV đến giá trị hợp lý của 100% vốn góp, so với giá chào

| Khoản mục | Cơ sở (VNĐ) | Xấu (VNĐ) | Xấu nhất (VNĐ) |
|---|---|---|---|
| Dòng tiền ròng danh nghĩa trước giá mua (GDV − toàn bộ chi phí và nghĩa vụ, khoản 2–14) | 208.062.720.000 | (85.301.290.000) | (519.227.980.000) |
| (−) Chi phí vốn theo thời gian và phần bù rủi ro (hurdle 18% / 20% / 22%) | (203.225.006.099) | (293.285.580.063) | (417.893.516.153) |
| **= Giá trị hợp lý 100% vốn góp, cũng là giá tối đa** | **4.837.713.901** | **(378.586.870.063)** | **(937.121.496.153)** |
| Chênh lệch so với giá chào 350 tỷ | (345.162.286.099) | (728.586.870.063) | (1.287.121.496.153) |
| Giá bán ròng cần đạt để giá trị = 350 tỷ | 54,8 triệu/m² | 82,8 triệu/m² | 170,4 triệu/m² |

#### 3.3 Đề xuất mức giá tối đa theo kịch bản

| Kịch bản | Giá tối đa cho 100% vốn góp (VNĐ) | Diễn giải |
|---|---|---|
| Cơ sở, hurdle 18% | **4.837.713.901** | Mức trả cố định khuyến nghị (làm tròn: không quá khoảng 5 tỷ) |
| Cơ sở, hurdle 12% | 57.603.819.409 | **Trần tuyệt đối** cho phần giá cố định. Chỉ dùng nếu User chấp nhận IRR 12%, mức không xứng với rủi ro của một bên mua chưa có kinh nghiệm |
| Xấu / Xấu nhất | Âm: (378.586.870.063) / (937.121.496.153) | Không có mức giá dương nào hợp lý. Giao dịch chỉ khả thi nếu Bên bán tự xử lý nghĩa vụ trước closing, hoặc bồi hoàn có tài sản bảo đảm thật |
| Công ty sạch nợ (Bên bán tự trả ngân hàng, nhà thầu, tiền SDĐ, thuế trước closing; nghĩa vụ khách hàng vẫn còn) | 318.480.916.753 | Mức tham chiếu khi đàm phán: kể cả công ty đã sạch nợ vẫn thấp hơn 350 tỷ |

Độ nhạy của giá trị theo giá bán: mỗi **1 triệu/m²** giá bán ròng thực tế làm thay đổi giá trị vốn góp khoảng **17.452.767.292 VNĐ** (Cơ sở). Đây là hệ số dùng cho earn-out ở mục 7.

Bảng giá trị vốn góp (VNĐ) theo giá bán ròng và kịch bản nghĩa vụ:

| Giá bán ròng (triệu/m²) | Cơ sở | Xấu | Xấu nhất |
|---|---|---|---|
| 30 | (93.385.384.558) | (468.311.837.852) | (996.094.722.773) |
| 35 | 4.837.713.901 | (378.586.870.063) | (937.121.496.153) |
| 40 | 92.101.550.360 | (288.861.902.274) | (878.148.269.533) |
| 45 | 179.365.386.819 | (209.255.286.761) | (819.175.042.913) |
| 50 | 266.629.223.278 | (135.305.254.671) | (760.201.816.293) |
| 55 | 353.893.059.737 | (61.355.222.581) | (703.768.870.361) |
| 60 | 441.156.896.197 | 12.594.809.509 | (658.127.555.552) |

Ở các bảng trên, số trong ngoặc là số âm.

---

### 4. Ma trận độ nhạy, NPV/IRR, peak funding

#### 4.1 Độ nhạy một biến, lấy kịch bản Cơ sở làm gốc

Cách đọc các cột:
- Giá trị vốn góp = giá tối đa theo NPV ở hurdle 18%.
- NPV và IRR tính khi User mua giá 350 tỷ theo cơ cấu Bên bán đòi (105 tỷ ở T0, 245 tỷ ở T2).
- IRR dự án = IRR vốn chủ vì không có vay dự án mới.
- Peak funding gồm cả giá mua.
- Số trong ngoặc là số âm.

| Biến | Giá trị vốn góp (VNĐ) | NPV @350 tỷ (VNĐ) | IRR @350 | Peak funding (VNĐ, tháng) | Lãi/(lỗ) danh nghĩa @350 (VNĐ) |
|---|---|---|---|---|---|
| Cơ sở | 4.837.713.901 | (338.496.147.764) | −7,8% | 881.378.204.023 (T23) | (141.937.280.000) |
| Giá bán −10% | (62.262.870.147) | (405.596.731.811) | −13,2% | 904.943.826.121 (T23) | (238.953.600.000) |
| Giá bán −20% | (134.882.070.438) | (478.215.932.103) | −19,6% | 928.509.448.219 (T23) | (346.235.600.000) |
| Giá bán −30% | (207.501.270.730) | (550.835.132.395) | −26,2% | 952.075.070.316 (T23) | (453.517.600.000) |
| Chi phí xây dựng +15% | (60.880.091.214) | (404.213.952.879) | −11,7% | 947.154.317.773 (T23) | (222.596.290.000) |
| Chi phí xây dựng +30% | (132.116.512.573) | (475.450.374.238) | −16,1% | 1.012.930.431.523 (T23) | (313.520.980.000) |
| Pháp lý +12 tháng | (64.464.579.522) | (407.798.441.187) | −6,2% | 1.059.759.100.000 (T32) | (153.937.280.000) |
| Pháp lý +24 tháng | (153.970.991.314) | (497.304.852.978) | −4,9% | 1.183.951.600.000 (T38) | (168.337.280.000) |
| Lãi suất +2 điểm | (13.657.624.535) | (356.324.802.819) | −7,9% | 885.753.204.023 (T23) | (145.437.280.000) |
| Lãi suất +4 điểm | (31.051.483.112) | (373.064.817.016) | −8,1% | 890.128.204.023 (T23) | (148.937.280.000) |
| Tốc độ bán chậm 50% | (79.543.573.406) | (422.877.435.071) | −5,1% | 1.009.282.845.594 (T26) | (141.937.280.000) |
| Tiền SDĐ hệ số 1,5 | (17.836.869.187) | (361.170.730.852) | −8,7% | 909.266.204.023 (T23) | (164.247.680.000) |
| Tiền SDĐ hệ số 2,0 + 0,03%/ngày × 4 năm | (98.757.538.165) | (442.091.399.830) | −12,3% | 999.906.204.023 (T23) | (250.199.600.000) |
| Hoàn tiền 100% khách góp vốn | (22.976.427.426) | (366.310.289.091) | −6,0% | 996.935.411.105 (T23) | (126.913.280.000) |
| Ngân hàng đòi nợ trước hạn | (22.552.851.486) | (365.886.713.150) | −6,8% | 896.144.504.877 (T18) | (137.437.280.000) |
| Kết hợp: giá −20% và pháp lý +12 tháng | (190.174.585.981) | — | — | — | — |
| Kết hợp: chi phí +15% và bán chậm 50% | (145.261.378.521) | — | — | — | — |

Ghi chú về IRR: khi lỗ danh nghĩa, IRR âm không có ý nghĩa xếp hạng. Kịch bản kéo dài thời gian cho IRR "ít âm hơn" chỉ vì khoản lỗ được chia đều trên nhiều năm. **Hãy đọc NPV và giá trị vốn góp.** Hệ số an toàn biên lợi nhuận: ở Cơ sở, biên lợi nhuận đã âm (−10,1%), tức không còn biên an toàn. **Thời gian hoàn vốn: không hoàn vốn** ở cả 3 kịch bản nếu mua giá 350 tỷ. Không có biến số nào trong ma trận đưa được giá trị vốn góp lên gần 350 tỷ.

#### 4.2 NPV/IRR và peak funding theo 3 kịch bản (mua 350 tỷ theo cơ cấu Bên bán)

| Chỉ số | Cơ sở | Xấu | Xấu nhất |
|---|---|---|---|
| Giá trị 100% vốn góp (VNĐ) | 4.837.713.901 | (378.586.870.063) | (937.121.496.153) |
| NPV khi trả 350 tỷ (VNĐ) | (338.496.147.764) | (721.254.048.347) | (1.279.134.830.058) |
| IRR dự án = IRR vốn chủ | −7,8% | −13,5% | −12,9% |
| Tiền mặt User phải chi luỹ kế đến ngày thứ 60 (VNĐ) | 434.100.000.000 | 623.100.000.000 | 668.350.000.000 |
| Luỹ kế đến tháng 12 (VNĐ) | 720.855.650.000 | 1.072.284.072.500 | 1.365.673.995.000 |
| **Peak funding (VNĐ)** | **881.378.204.023 (T23)** | **1.405.078.503.750 (T27)** | **1.954.227.980.000 (T38)** |
| Bàn giao | T33 | T33 | T39 |

**Peak funding khi giá mua cố định giảm còn 5 tỷ:** 536.378.204.023 VNĐ (Cơ sở), 1.060.078.503.750 VNĐ (Xấu), 1.609.227.980.000 VNĐ (Xấu nhất). Ngay cả khi giá mua gần bằng 0, User vẫn cần **trên 536 tỷ vốn chủ** trước khi dự án tự nuôi được. Ngân hàng khó cho vay dự án mới khi đất còn thế chấp, chưa có GCN và chưa đủ điều kiện bán. Nguồn vốn của User **chưa được chứng minh**, nên đây là rủi ro sống còn.

---

### 5. Phát hiện (YAML, sắp xếp theo Điểm giảm dần; cùng điểm thì xếp theo mức phơi nhiễm)

```yaml
- id: F-01
  domain: Tài chính
  title: "Giá chào 350 tỷ cao hơn giá trị hợp lý 345 tỷ (Cơ sở); giá trị âm ở kịch bản Xấu và Xấu nhất"
  description: "Mô hình dòng tiền tháng với giả định CFO độc lập (mục 2.2) cho giá trị 100% vốn góp 4.837.713.901 VNĐ ở hurdle 18%, âm 378,6 tỷ (Xấu) và âm 937,1 tỷ (Xấu nhất). Mua giá 350 tỷ thì lỗ danh nghĩa 141,9 tỷ ngay ở kịch bản Cơ sở (biên −10,1% GDV). Muốn biện minh 350 tỷ cần giá bán ròng ≥ 54,8 triệu/m², hoặc phần đất còn lại của 5 ha phải có sản phẩm bán được và được chứng minh bằng 1/500. Bên mua chưa có kinh nghiệm thường tính 'giá thị trường × diện tích' mà bỏ qua nợ, cost-to-complete và chi phí vốn."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 3.1, 3.2, 3.7, 3.8). Tính toán: mô hình CFO, mục 3–4 của báo cáo này"
  legal_basis: "Không áp dụng (định giá)"
  likelihood: 5
  impact: 5
  worst_case: "Trả 350 tỷ, sau đó phải bỏ thêm khoảng 1.639 tỷ để hoàn thành và trả nợ. GDV chỉ thu về khoảng 1.120 tỷ, lỗ danh nghĩa 869.227.980.000 VNĐ."
  financial_exposure_vnd: 869227980000
  mitigation: "Yêu cầu chứng thư thẩm định giá độc lập do User chọn đơn vị; khảo sát giá giao dịch thực (không dùng giá chào); bắt buộc có 1/500 và cơ cấu sản phẩm toàn bộ 5 ha; chạy lại mô hình khi có hồ sơ."
  deal_protection: "Giá cố định ≤ 5 tỷ (trần tuyệt đối 57,6 tỷ); phần còn lại (tối đa 345 tỷ) chỉ trả qua earn-out gắn với giá bán thực tế và các mốc pháp lý (mục 7)."
  owner: "CFO User + đơn vị thẩm định giá độc lập"

- id: F-07
  domain: Tài chính
  title: "Peak funding 881 tỷ đến 1.954 tỷ; nguồn vốn của User chưa được chứng minh"
  description: "Mua theo cơ cấu Bên bán thì User phải chi 434,1 tỷ trong 60 ngày đầu (Cơ sở) và đạt đỉnh 881,4 tỷ ở tháng 23, trước khi tiền khách hàng đủ bù chi phí. Kịch bản Xấu nhất: 1.954,2 tỷ ở tháng 38. Ngân hàng khó cho vay dự án khi đất đang thế chấp, chưa đủ điều kiện bán và có 120 HĐ góp vốn trái điều kiện. User chưa từng vận hành dòng tiền dự án nên thường không lường được đỉnh nhu cầu vốn này."
  evidence: "KHÔNG CÓ TÀI LIỆU về nguồn vốn của User; mô hình CFO mục 4.2"
  legal_basis: "Điều kiện vốn chủ sở hữu tối thiểu của nhà đầu tư dự án có sử dụng đất — Luật Đất đai 31/2024/QH15, Luật KD BĐS 29/2023/QH15 [CẦN XÁC MINH điều khoản]"
  likelihood: 4
  impact: 5
  worst_case: "Đứt vốn ở tháng 6–12 khi đã chi 668–1.366 tỷ. Dự án tiếp tục đứng, phải bán tháo vốn góp hoặc bị ngân hàng xử lý tài sản bảo đảm."
  financial_exposure_vnd: 668350000000
  mitigation: "User lập kế hoạch nguồn vốn đã cam kết (thư cam kết tín dụng có điều kiện rõ, vốn chủ đã sẵn sàng) cho tối thiểu 1.405 tỷ (Xấu); đàm phán sơ bộ với ngân hàng tài trợ dự án trước khi ký."
  deal_protection: "CP: User có cam kết tài trợ; giá cố định thấp, trả theo mốc để giảm đỉnh vốn; earn-out trả từ dòng tiền dự án, không trả trước."
  owner: "CFO User / HĐQT User"

- id: F-02
  domain: Tài chính
  title: "Cơ cấu 30% cọc / 70% trong 60 ngày: rủi ro mất cọc 105 tỷ, trả đủ 350 tỷ cho chủ cũ trước mọi điều kiện tiên quyết"
  description: "Bên bán đòi 105 tỷ cọc khi ký và 245 tỷ trong 60 ngày. Trong 60 ngày không thể có thông báo tiền SDĐ chính thức, văn bản ngân hàng chấp thuận CoC, đối chiếu nợ nhà thầu, xử lý 120 HĐ góp vốn hay BCTC kiểm toán. Vì là mua vốn góp, tiền trả cho chủ sở hữu cũ, không vào công ty dự án; mọi nợ ở lại công ty. Nếu User không thu xếp đủ 245 tỷ, hoặc rút lui khi phát hiện nợ ẩn mà SPA không có CP, User mất cọc."
  evidence: "Câu trả lời 6 tại Cổng thông tin (outputs/DD_TEST-A_20261202/00_cong_thong_tin.md); chưa có dự thảo SPA"
  legal_basis: "Bộ luật Dân sự 91/2015/QH13 — quy định về đặt cọc (bên đặt cọc từ chối giao kết/thực hiện thì mất cọc) [CẦN XÁC MINH số điều]"
  likelihood: 4
  impact: 5
  worst_case: "Mất 105 tỷ cọc, hoặc trả đủ 350 tỷ rồi mới phát hiện nghĩa vụ 532–808 tỷ, trong khi Bên bán đã rút tiền và không còn tài sản để bồi hoàn."
  financial_exposure_vnd: 350000000000
  mitigation: "Từ chối cơ cấu 30/70–60 ngày; chỉ ký thoả thuận nguyên tắc/LOI không ràng buộc trong thời gian DD."
  deal_protection: "Cọc ≤ 2–5% giá cố định, gửi escrow tại ngân hàng do User chọn, hoàn 100% nếu CP không đạt; long-stop date 9–12 tháng; quyền rút lui; Bên bán vi phạm thì hoàn cọc và chịu phạt cọc."
  owner: "Luật sư M&A + CFO User"

- id: F-03
  domain: Tài chính
  title: "40% tiền SDĐ chưa xác định: 111,6 tỷ (Cơ sở) đến 230,1 tỷ (Xấu nhất), cộng khoản thu bổ sung/chậm nộp"
  description: "Bên bán nói 40% 'đang chờ cơ quan thuế tính lại', chưa có thông báo. Tính lại theo khung giá đất mới có thể làm khoản còn lại tăng 1,2–2,0 lần, cộng khoản thu bổ sung cho thời gian chưa nộp. Chưa nộp đủ thì không có GCN/không đủ điều kiện bán, có nguy cơ bị xử lý đất. Bên mua thiếu kinh nghiệm thường coi '40% của số cũ' là trần, trong khi đó mới là sàn."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 1.2, 1.4); câu trả lời 2 tại Cổng là lời kể"
  legal_basis: "Luật Đất đai 31/2024/QH15; NĐ 103/2024/NĐ-CP về tiền SDĐ, tiền thuê đất (khoản thu bổ sung cho thời gian chưa tính tiền SDĐ); Luật Quản lý thuế 38/2019/QH14 (tiền chậm nộp 0,03%/ngày) [CẦN XÁC MINH toàn bộ — KB 03_finance_tax_rules trống; tỷ lệ 5,4%/năm và 0,03%/ngày là giả định]"
  likelihood: 5
  impact: 4
  worst_case: "Thông báo tiền SDĐ 230 tỷ, chậm 12–24 tháng. Dự án không mở bán được, giá trị vốn góp giảm thêm 98,8 tỷ (độ nhạy hệ số 2,0) và peak funding vượt 1.000 tỷ."
  financial_exposure_vnd: 230080000000
  mitigation: "Thu thập quyết định giao đất, quyết định giá đất, thông báo và chứng từ nộp 60%; xin văn bản của cơ quan thuế xác nhận nghĩa vụ còn lại; thuê tư vấn định giá đất ước tính theo bảng giá đất tỉnh hiện hành."
  deal_protection: "CP: có thông báo tiền SDĐ chính thức. Khoản tiền SDĐ trừ thẳng vào giá (completion accounts). Phần vượt trần 111,6 tỷ do Bên bán bồi hoàn 100%, bảo đảm bằng escrow. Giá mua trả trực tiếp vào NSNN cho khoản này."
  owner: "CFO User + legal-advisor"

- id: F-05
  domain: Tài chính
  title: "Khoản vay 150 tỷ có thể bị đòi trước hạn khi thay đổi chủ sở hữu; có dấu hiệu đã quá hạn"
  description: "Quyền sử dụng đất đang thế chấp cho khoản vay 200 tỷ, dư nợ khoảng 150 tỷ (lời kể). Hợp đồng tín dụng thường có điều khoản change-of-control. Nhà thầu bị nợ, ngừng 8 tháng, là dấu hiệu công ty mất thanh khoản, nên khoản vay có thể đã quá hạn hoặc bị phân loại nợ xấu, chịu lãi phạt. Muốn bán nhà ở hình thành trong tương lai còn cần giải chấp hoặc ngân hàng chấp thuận, và cần bảo lãnh ngân hàng."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 1.7, 3.6); câu trả lời 3 tại Cổng"
  legal_basis: "Hợp đồng tín dụng/thế chấp (chưa có); Luật KD BĐS 29/2023/QH15 — điều kiện bán nhà hình thành trong tương lai và bảo lãnh [CẦN XÁC MINH]"
  likelihood: 4
  impact: 5
  worst_case: "Ngân hàng đòi toàn bộ 150 tỷ cộng 15 tỷ lãi phạt ngay sau closing, hoặc khởi kiện/xử lý tài sản bảo đảm là quyền sử dụng đất dự án."
  financial_exposure_vnd: 166750000000
  mitigation: "Yêu cầu hợp đồng tín dụng, lịch trả nợ, sao kê, thư xác nhận dư nợ và phân loại nợ của ngân hàng; đàm phán văn bản chấp thuận CoC hoặc payoff letter."
  deal_protection: "CP: ngân hàng chấp thuận CoC bằng văn bản, hoặc có payoff letter. Tại closing, trả nợ ngân hàng trực tiếp từ giá mua (trừ vào giá), ngân hàng giải chấp đồng thời. Bên bán cam đoan và bảo đảm không có khoản vay/bảo lãnh nào khác."
  owner: "CFO User"

- id: F-04
  domain: Tài chính
  title: "Nợ nhà thầu (80–150 tỷ) và khiếu nại ngừng thi công 8 tháng"
  description: "Nhà thầu chính ngừng thi công 8 tháng vì bị nợ. Ngoài nợ gốc còn lãi chậm thanh toán, chi phí ngừng việc, bồi thường. Nhà thầu có thể giữ công trường và hồ sơ, không bàn giao, khởi kiện. Không có biên bản nghiệm thu nên số nợ không đối chiếu được, và 2 bên sẽ tranh chấp khối lượng. Bên mua mới phải trả nợ thì mới tái khởi công được."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 3.3, 2.6); câu trả lời 4 tại Cổng"
  legal_basis: "NĐ 37/2015/NĐ-CP & 50/2021/NĐ-CP (hợp đồng cũ) / NĐ 210/2026/NĐ-CP (hợp đồng xây dựng) — theo knowledge_base/01_legal_laws/gxd_dau_tu_xay_dung_framework.md mục 3 [CẦN XÁC MINH hiệu lực & điều khoản]"
  likelihood: 5
  impact: 4
  worst_case: "Nợ và khiếu nại 150 tỷ; tranh chấp kéo dài 12–24 tháng, công trường bị phong toả."
  financial_exposure_vnd: 150000000000
  mitigation: "Đối chiếu công nợ 3 bên (Bên bán, nhà thầu, tư vấn giám sát); đối chiếu số liệu với construction-qc; yêu cầu nhà thầu xác nhận không có yêu cầu bồi thường khác."
  deal_protection: "CP: biên bản đối chiếu và thoả thuận tất toán ký với nhà thầu chính, kèm cam kết không khởi kiện. Nợ nhà thầu trừ vào giá, trả trực tiếp cho nhà thầu từ giá mua. Bên bán bồi hoàn phần vượt, có escrow."
  owner: "CFO User + construction-qc"

- id: F-06
  domain: Tài chính
  title: "90 tỷ thu của 120 khách góp vốn khi chưa đủ điều kiện bán là nợ thực: 116–145 tỷ"
  description: "Dự án chưa có văn bản đủ điều kiện bán nhà ở hình thành trong tương lai nhưng đã thu 90 tỷ qua HĐ góp vốn. Nếu giữ HĐ, User phải giao 8.400 m² (khoảng 294 tỷ theo giá thị trường giả định) mà chỉ thu thêm 162 tỷ, cộng phạt chậm bàn giao: gánh nặng 144,6 tỷ. Nếu HĐ bị tuyên vô hiệu hoặc khách đòi tiền: hoàn 90 tỷ cộng lãi, khoảng 117 tỷ, kèm phạt hành chính (chưa lượng hoá). Số khách và số tiền thực có thể lớn hơn vì có thể có HĐ ngoài sổ."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 1.8, 1.9, 3.4); câu trả lời 5 tại Cổng"
  legal_basis: "Luật KD BĐS 29/2023/QH15; Luật Nhà ở 27/2023/QH15 — điều kiện huy động vốn và bán nhà ở hình thành trong tương lai [CẦN XÁC MINH điều khoản]; BLDS 91/2015 — hậu quả giao dịch vô hiệu [CẦN XÁC MINH]"
  likelihood: 5
  impact: 4
  worst_case: "Khách đồng loạt khởi kiện hoặc tố cáo: hoàn trả 117 tỷ ngay, cộng phạt; cơ quan nhà nước đình chỉ huy động vốn, làm chậm cấp văn bản đủ điều kiện bán."
  financial_exposure_vnd: 144600000000
  mitigation: "Kiểm toán toàn bộ HĐ khách hàng và sổ thu tiền (đối chiếu sao kê); xác minh dòng tiền 90 tỷ đi đâu; xin xác nhận của từng khách về số đã nộp."
  deal_protection: "CP: Bên bán ký với 100% khách thoả thuận chuyển đổi/thanh lý, hoặc toàn bộ 90 tỷ cộng lãi được trừ vào giá. Bồi hoàn riêng không giới hạn cho các yêu cầu của khách phát sinh trước closing; escrow riêng ≥ 117 tỷ hoặc tài sản bảo đảm tương đương."
  owner: "legal-advisor + CFO User"

- id: F-08
  domain: Tài chính
  title: "Không có BCTC, sổ sách, quyết toán thuế: mọi con số của Bên bán chưa kiểm chứng"
  description: "Data Room trống 3.1–3.9. Không thể xác định giá trị sổ sách, nợ phải trả, giao dịch với bên liên quan, bảo lãnh cho bên thứ ba. Toàn bộ định giá ở báo cáo này dựa trên giả định CFO."
  evidence: "project_data/03_tai_chinh_cong_no/ — KHÔNG CÓ TÀI LIỆU; knowledge_base/INDEX.md (kiểm kê 2026-12-02: 0 hồ sơ)"
  legal_basis: "Không áp dụng"
  likelihood: 5
  impact: 4
  worst_case: "Có nợ, bảo lãnh, cam kết với bên liên quan ngoài sổ, chỉ lộ ra sau closing."
  financial_exposure_vnd: 0
  mitigation: "Financial DD và tax DD do công ty kiểm toán độc lập thực hiện; forensic review dòng tiền 240 tỷ nguồn vốn bên ngoài (vay 150 tỷ + khách 90 tỷ)."
  deal_protection: "CP: BCTC kiểm toán đến ngày gần closing; completion accounts; cam đoan và bảo đảm đầy đủ về nợ; bồi hoàn chung."
  owner: "CFO User + kiểm toán độc lập"

- id: F-09
  domain: Tài chính
  title: "Cost-to-complete và gia cố có thể vượt khoảng 207 tỷ so với Cơ sở"
  description: "Phần xây dựng còn lại khoảng 574,8 tỷ (Cơ sở) đến 747,3 tỷ (Xấu nhất), cộng kiểm định/gia cố 14,3–49,2 tỷ, do công trình ngừng 8 tháng và chưa có nghiệm thu. Mỗi 15% tăng chi phí làm giá trị vốn góp giảm khoảng 65,7 tỷ."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 3.2, 2.5, 2.6); giả định CFO, cần đối chiếu với báo cáo construction-qc"
  legal_basis: "NĐ 206/2026/NĐ-CP (chi phí), NĐ 207/2026/NĐ-CP (chất lượng) — knowledge_base/01_legal_laws/gxd_dau_tu_xay_dung_framework.md mục 3 [CẦN XÁC MINH]"
  likelihood: 4
  impact: 4
  worst_case: "Phải phá dỡ hoặc gia cố một phần kết cấu, chi phí tăng 30%, tổng cost-to-complete vượt Cơ sở 207,3 tỷ."
  financial_exposure_vnd: 207333380000
  mitigation: "Kiểm định độc lập kết cấu trước khi ký; bóc tách khối lượng còn lại; báo giá cố định từ 2–3 nhà thầu."
  deal_protection: "CP: kết quả kiểm định đạt; giảm giá theo chi phí gia cố; bồi hoàn khuyết tật ẩn kết cấu 24–36 tháng."
  owner: "construction-qc + CFO User"

- id: F-10
  domain: Tài chính
  title: "Thời gian chờ pháp lý: mỗi 12 tháng chậm làm mất khoảng 69 tỷ giá trị; +24 tháng mất khoảng 159 tỷ"
  description: "Thời điểm được bán quyết định dòng tiền. Pháp lý chậm 12 tháng làm giá trị vốn góp giảm 69,3 tỷ; chậm 24 tháng giảm 158,8 tỷ; peak funding tăng lên 1.059,8–1.184,0 tỷ. Bên mua thiếu kinh nghiệm thường đánh giá thấp thời gian chờ này."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 1.9, 2.3); mô hình CFO mục 4.1"
  legal_basis: "Luật KD BĐS 29/2023/QH15 [CẦN XÁC MINH]"
  likelihood: 4
  impact: 4
  worst_case: "Văn bản đủ điều kiện bán chậm hơn 24 tháng, kéo theo chi phí vốn và peak funding vượt 1,18 nghìn tỷ."
  financial_exposure_vnd: 158808705214
  mitigation: "Lập lộ trình pháp lý chi tiết cùng legal-advisor; xác định các điều kiện còn thiếu để đủ điều kiện bán."
  deal_protection: "Earn-out và các khoản trả chậm gắn với mốc 'có văn bản đủ điều kiện bán'; giá giảm theo công thức cho mỗi tháng chậm so với mốc cam kết."
  owner: "legal-advisor + project-director"

- id: F-11
  domain: Tài chính
  title: "Thuế ẩn của công ty dự án và thuế chuyển nhượng vốn: 10–35 tỷ"
  description: "90 tỷ thu của khách có thể chưa kê khai VAT/TNDN tạm nộp; các năm chưa quyết toán/thanh tra; phạt vi phạm hành chính. Vì là mua vốn góp, nghĩa vụ thuế quá khứ ở lại công ty. Thuế chuyển nhượng vốn là nghĩa vụ của Bên bán, nhưng nếu Bên bán là tổ chức nước ngoài hoặc cơ quan thuế ấn định lại giá chuyển nhượng, User hoặc công ty có thể phải kê khai/khấu trừ thay."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 3.5)"
  legal_basis: "Luật Quản lý thuế 38/2019/QH14; quy định thuế TNDN/TNCN về chuyển nhượng vốn [CẦN XÁC MINH — KB 03_finance_tax_rules trống]"
  likelihood: 4
  impact: 3
  worst_case: "Truy thu, phạt và chậm nộp 35 tỷ; cơ quan thuế yêu cầu công ty dự án chịu trách nhiệm liên đới với thuế chuyển nhượng vốn của Bên bán."
  financial_exposure_vnd: 35000000000
  mitigation: "Tax DD; xin xác nhận nghĩa vụ thuế của cơ quan thuế quản lý; xác định tư cách thuế của Bên bán."
  deal_protection: "Bồi hoàn thuế không giới hạn cho giai đoạn trước closing, thời hạn đến hết thời hiệu truy thu [CẦN XÁC MINH]; escrow thuế; Bên bán chứng minh đã nộp thuế chuyển nhượng vốn trước khi giải toả escrow."
  owner: "Tư vấn thuế + CFO User"

- id: F-12
  domain: Tài chính
  title: "Dấu hiệu rò rỉ giá trị: có 240 tỷ nguồn vốn bên ngoài nhưng vẫn nợ nhà thầu"
  description: "Công ty đã có 150 tỷ vay và 90 tỷ tiền khách, nhưng vẫn nợ nhà thầu và còn 40% tiền SDĐ. Cần làm rõ tiền có bị chuyển cho bên liên quan của Bên bán không (cho vay, tạm ứng, bảo lãnh chéo). Đây là tài sản có thể không thu hồi được và nghĩa vụ có thể phát sinh."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 3.1, 1.13 — hợp đồng với bên liên quan)"
  legal_basis: "Luật Doanh nghiệp 59/2020/QH14 — giao dịch với người có liên quan [CẦN XÁC MINH]"
  likelihood: 3
  impact: 4
  worst_case: "Công ty dự án đang bảo lãnh nợ cho bên liên quan của Bên bán; các khoản phải thu từ bên liên quan không thu hồi được."
  financial_exposure_vnd: 0
  mitigation: "Forensic review sao kê ngân hàng 3 năm; danh sách giao dịch với bên liên quan."
  deal_protection: "Cam đoan không có leakage; bồi hoàn theo đồng cho mọi leakage; dùng completion accounts, không dùng locked box."
  owner: "Kiểm toán độc lập + CFO User"

- id: F-13
  domain: Tài chính
  title: "Nghĩa vụ NOXH và hạ tầng phải bàn giao bằng tiền: 0–60 tỷ"
  description: "Dự án nhà ở thương mại có thể phải dành quỹ đất NOXH hoặc nộp tiền tương đương; hạ tầng phải bàn giao cho Nhà nước. Chưa có tài liệu."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 1.11)"
  legal_basis: "Luật Nhà ở 27/2023/QH15; NĐ 100/2024/NĐ-CP [CẦN XÁC MINH]"
  likelihood: 3
  impact: 3
  worst_case: "Phải nộp 60 tỷ bằng tiền trước khi được cấp văn bản đủ điều kiện bán."
  financial_exposure_vnd: 60000000000
  mitigation: "Kiểm tra quyết định chủ trương đầu tư, 1/500 và văn bản về quỹ đất NOXH."
  deal_protection: "Bồi hoàn riêng; trừ vào giá nếu có nghĩa vụ."
  owner: "legal-advisor + CFO User"

- id: F-14
  domain: Tài chính
  title: "Không được nâng cơ sở thuế: phần giá mua vượt giá trị sổ sách không được trừ khi tính TNDN dự án"
  description: "Mua vốn góp thì công ty dự án vẫn tính giá vốn theo chi phí lịch sử. Khoản 350 tỷ trả cho chủ cũ không làm tăng giá vốn đất/dự án. Giả định vốn chủ sở hữu sổ sách khoảng 177 tỷ, tức chi phí lịch sử 497 tỷ trừ đi nợ ngân hàng, nhà thầu và tiền khách. Khi đó phần chênh 173 tỷ không được trừ, tạo thêm khoảng 34,6 tỷ TNDN nếu dự án có lãi."
  evidence: "KHÔNG CÓ TÀI LIỆU (thiếu 3.1); giả định CFO"
  legal_basis: "Luật Thuế TNDN và văn bản hướng dẫn hiện hành [CẦN XÁC MINH]"
  likelihood: 3
  impact: 3
  worst_case: "Nộp TNDN trên lợi nhuận 'kế toán' trong khi lợi nhuận kinh tế của User âm."
  financial_exposure_vnd: 34600000000
  mitigation: "Tư vấn thuế mô phỏng cấu trúc (mua vốn góp hay nhận chuyển nhượng dự án) theo chi phí thuế sau giao dịch."
  deal_protection: "Tính phần thuế này vào giá; không chấp nhận định giá theo 'giá trị tài sản' khi không có step-up."
  owner: "Tư vấn thuế"
```

---

### 6. Deal-breakers tài chính

Các điểm dưới đây là NO-GO nếu không được xử lý trong SPA:
1. **Cơ cấu 30% cọc / 70% trong 60 ngày không có CP** (F-02). Không ký trong bất kỳ trường hợp nào.
2. **Giá cố định 350 tỷ** (F-01). Giá trị Cơ sở chỉ khoảng 4,8 tỷ. Mọi phần vượt trần 57,6 tỷ phải chuyển thành earn-out có điều kiện.
3. **Chưa có thông báo tiền SDĐ chính thức** (F-03). Không closing khi nghĩa vụ đất còn có thể dao động 111,6–230,1 tỷ.
4. **Chưa có văn bản ngân hàng chấp thuận CoC hoặc payoff letter** (F-05).
5. **120 HĐ góp vốn chưa có phương án xử lý được khách ký** (F-06).
6. **User chưa chứng minh được nguồn vốn ≥ 1.405 tỷ** (peak funding kịch bản Xấu) (F-07).
7. **Không có BCTC kiểm toán và tax DD** (F-08, F-11).

---

### 7. Cơ cấu thanh toán và điều khoản bảo vệ đề xuất

**Nguyên tắc:** giá vốn góp = Giá trị doanh nghiệp (EV) − Nợ ròng xác định tại closing (completion accounts). Mọi khoản nợ được trả **trực tiếp cho chủ nợ** từ tiền của giao dịch, không qua tay Bên bán.

| Mốc | Thanh toán | Điều kiện |
|---|---|---|
| Ký LOI / thoả thuận độc quyền | 0, hoặc cọc ≤ 2–5% giá cố định (≤ 2.500.000.000 VNĐ nếu giá cố định khoảng 50 tỷ) vào escrow do User chọn, hoàn 100% nếu CP không đạt | Độc quyền 90–120 ngày để làm DD |
| Ký SPA | Không thanh toán thêm | Long-stop date 9–12 tháng (không phải 60 ngày); MAC; quyền rút lui |
| CP trước closing | — | (1) Thông báo tiền SDĐ chính thức cộng xác nhận không nợ khác; (2) ngân hàng chấp thuận CoC hoặc có payoff letter; (3) thoả thuận tất toán với nhà thầu chính, cam kết không kiện; (4) phương án 120 HĐ góp vốn được 100% khách ký; (5) BCTC kiểm toán cộng xác nhận nghĩa vụ thuế; (6) kiểm định kết cấu đạt; (7) legal DD sạch; (8) User có cam kết tài trợ |
| Closing | Từ tổng tiền giao dịch: **trả thẳng ngân hàng** (payoff, giải chấp); **trả thẳng NSNN** phần tiền SDĐ đã thông báo; **trả thẳng nhà thầu** theo thoả thuận tất toán. Phần cố định cho Bên bán ≤ 5 tỷ (trần 57,6 tỷ), **giữ lại 30–50% trong escrow** | Tất cả CP đạt |
| Escrow/holdback 24–36 tháng | Giải toả từng phần khi hết thời hạn yêu cầu bồi hoàn | Trừ vào escrow mọi khoản bồi hoàn |
| Earn-out (tối đa 345 tỷ) | `17.452.767.292 VNĐ × (giá bán ròng bình quân thực tế, triệu/m² − 35)` đo trên 30% NSA đầu tiên bán theo HĐ hợp lệ; **trừ** theo đồng mọi khoản nghĩa vụ vượt mức Cơ sở ở mục 3.1 (tiền SDĐ > 111,6 tỷ, nhà thầu > 80 tỷ, thuế > 10 tỷ, khách hàng > 144,6 tỷ...), cộng khấu trừ cho mỗi tháng chậm có văn bản đủ điều kiện bán so với T12. Chỉ chi trả từ dòng tiền dự án **sau** khi đã trả xong ngân hàng và tiền SDĐ | Có văn bản đủ điều kiện bán; giá bán đo bằng HĐ và sao kê thực |

**Lựa chọn cơ chế:**
- **Completion accounts, không dùng locked box.** Locked box chỉ an toàn khi có BCTC kiểm toán đáng tin và cam kết no-leakage có thể thực thi. TEST-A không có BCTC và có dấu hiệu leakage (F-12), nên locked box không phù hợp.
- **Bồi hoàn riêng (specific indemnity), không giới hạn và không áp ngưỡng tối thiểu (de minimis)** cho các rủi ro đã biết: tiền SDĐ, thuế trước closing, 120 khách góp vốn, nợ nhà thầu, nợ ngân hàng, bảo lãnh cho bên liên quan. Bảo đảm bằng escrow, kèm **bảo lãnh của công ty mẹ/cá nhân chủ sở hữu, hoặc cầm cố tài sản khác của Bên bán**, vì escrow nhỏ không đủ phủ phơi nhiễm 500+ tỷ.
- **Bảo hiểm W&I chỉ là lớp bổ sung.** Nhà bảo hiểm W&I loại trừ rủi ro đã biết (tiền SDĐ, HĐ góp vốn trái điều kiện, nợ đã biết) và thường loại trừ khuyết tật xây dựng. Do đó W&I không thay thế được bồi hoàn riêng và escrow; chỉ cân nhắc cho cam đoan và bảo đảm chung khi giá cố định đủ lớn để chi phí phí bảo hiểm hợp lý.
- **Cam kết giai đoạn ký đến closing:** không vay thêm, không ký thêm HĐ với khách, không thanh toán cho bên liên quan, không chia lợi nhuận/rút vốn, không thay đổi hợp đồng thi công.
- **Đặt cọc** [BLDS 91/2015 — CẦN XÁC MINH số điều]: nếu Bên bán vi phạm, Bên bán hoàn cọc và chịu phạt cọc; CP không đạt thì User được hoàn 100%.

---

### 8. Danh mục tài liệu phải yêu cầu (theo `project_data/README.md`)

1. **3.1** BCTC kiểm toán 3 năm gần nhất và BCTC quản trị đến tháng gần nhất; sổ chi tiết tài khoản 131, 331, 341, 3387, 338.
2. **3.2** Tổng mức đầu tư được duyệt; chi phí luỹ kế theo hạng mục; dự toán còn lại.
3. **3.3** Danh sách hợp đồng thi công, tư vấn, cung cấp: giá trị, đã nghiệm thu, đã thanh toán, còn nợ, bảo lãnh, tiền giữ lại; thư/biên bản ngừng thi công của nhà thầu chính.
4. **3.4** Sổ thu tiền 120 khách (đối chiếu sao kê ngân hàng); mẫu và toàn bộ HĐ góp vốn (giá, tiến độ, phạt); danh sách khiếu nại.
5. **3.5** Tờ khai và quyết toán thuế, biên bản thanh tra; xác nhận nghĩa vụ thuế của cơ quan thuế.
6. **3.6 / 1.7** Hợp đồng tín dụng và thế chấp, lịch trả nợ, xác nhận dư nợ và phân loại nợ, điều khoản change-of-control, các hợp đồng bảo lãnh.
7. **1.2 / 1.4** Quyết định giao đất, quyết định giá đất, thông báo nộp tiền SDĐ, chứng từ nộp 60%, văn bản về 40% còn lại.
8. **1.6 / 1.11** Quy hoạch 1/500 (cơ cấu sản phẩm toàn bộ 5 ha), nghĩa vụ quỹ đất NOXH và hạ tầng bàn giao.
9. **1.9** Hồ sơ đủ điều kiện bán nhà ở hình thành trong tương lai; mọi văn bản đã nộp Sở Xây dựng.
10. **1.13** Điều lệ, sổ thành viên, hợp đồng và giao dịch với bên liên quan; quyết định chấp thuận giao dịch của chủ sở hữu.
11. **3.7 / 3.8** Phương án kinh doanh và chứng thư thẩm định giá của Bên bán (chỉ dùng để phản biện).
12. Từ phía User: bằng chứng nguồn vốn ≥ 1.405 tỷ (thư cam kết tín dụng, vốn chủ sẵn sàng).
13. Khảo sát giá giao dịch thực (không phải giá chào) trong bán kính 3–5 km, do đơn vị độc lập thực hiện.
14. Cho `knowledge_base/03_finance_tax_rules/`: toàn văn NĐ 103/2024, bảng giá đất tỉnh, Luật Quản lý thuế, quy định thuế chuyển nhượng vốn, để gỡ các nhãn [CẦN XÁC MINH].

---

### 9. Nguồn đã tham chiếu

- `outputs/DD_TEST-A_20261202/00_cong_thong_tin.md`: câu trả lời Cổng thông tin 1–6, là lời kể của Bên bán, chưa kiểm chứng.
- `knowledge_base/INDEX.md`: kiểm kê 2026-12-02; `knowledge_base/03_finance_tax_rules/` trống; `project_data/` có 0 hồ sơ.
- `knowledge_base/01_legal_laws/gxd_dau_tu_xay_dung_framework.md`: mục 2 (Luật Đất đai 31/2024, Luật Nhà ở 27/2023, Luật KD BĐS 29/2023, BLDS 91/2015, Luật Doanh nghiệp 59/2020), mục 3 (NĐ 103/2024, 100/2024, 206/2026, 207/2026, 210/2026, 37/2015, 50/2021). Mọi văn bản trong file này đang ở trạng thái CẦN XÁC MINH; báo cáo này không trích số điều cụ thể nào chưa được kiểm chứng.
- `project_data/README.md`: danh mục hồ sơ 1.x, 2.x, 3.x.
- Mô hình tính toán của CFO (Python thuần chạy bằng `.venv/bin/python`, vì môi trường không có numpy/scipy): các file trong `/tmp/claude-0/-home-user-constructionLAB/049ab34e-894d-57df-af2b-8f155fa9e992/scratchpad/`
  - `model.py`: dòng tiền tháng, NPV, IRR, peak funding, độ nhạy.
  - `bridge.py`: price bridge.
  - `extra.py`: phơi nhiễm gia tăng, giá trị công ty sạch nợ.
  - `run2.py`: bảng giá trị theo giá bán và hurdle.
  - `np_shim.py`: hàm thay thế numpy.
- Các tỷ lệ 5,4%/năm (thu bổ sung tiền SDĐ), 0,03%/ngày (chậm nộp), 10%/năm (lãi hoàn trả khách hàng), tỷ lệ thu tiền 30/40/25/5% và hurdle 18% đều là **giả định**, **[CẦN XÁC MINH]** với văn bản gốc.

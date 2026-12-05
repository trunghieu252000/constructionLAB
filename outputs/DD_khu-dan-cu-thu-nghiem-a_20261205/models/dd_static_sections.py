"""Các khối ngoài risks: meta, verdict, deal_breakers, assumptions, price bridge, data requests, sources, open issues.

Nội dung chép từ 00..04 trong outputs/DD_khu-dan-cu-thu-nghiem-a_20261205/. Không thêm nhận định.
"""

AGENT_PD = "project-director (hợp nhất)"


def _meta() -> dict:
    return {
        "project_name": "Khu dân cư Thử Nghiệm A (dự án GIẢ ĐỊNH, chạy thử pipeline)",
        "issue": (
            "Thẩm định dự án giả định \"Khu dân cư Thử Nghiệm A\" (5 ha, 120 căn liền kề + 1 khối thương mại 9 tầng; "
            "khối TM mới xong móng và 3 tầng, liền kề mới hoàn thiện thô 40 căn). Có nên mua 100% phần vốn góp "
            "Công ty TNHH Dự án Thử Nghiệm A với giá chào 1.200 tỷ, trả 30% khi ký, 70% sau khi sang tên phần vốn góp? "
            "Bên bán nói đã nộp 70% tiền SDĐ (chưa đưa chứng từ); QSDĐ đang thế chấp cho khoản vay 300 tỷ; đã nhận khoảng 90 tỷ "
            "của 35 khách hàng qua hợp đồng góp vốn; Data Room trống (0 file). User ra lệnh chạy ngay với giả định rủi ro cao nhất."
        ),
        "report_date": "2026-12-05",
        "clarification_status": "worst_case_ordered",
        "deal_structure": "Mua 100% phần vốn góp của Công ty TNHH Dự án Thử Nghiệm A (công ty dự án); Bên bán chào trả 30% khi ký, 70% sau khi sang tên phần vốn góp",
        "seller": "Chủ đầu tư cũ, chủ sở hữu phần vốn góp Công ty TNHH Dự án Thử Nghiệm A (chưa rõ là tổ chức hay cá nhân)",
        "asking_price_vnd": 1200000000000,
    }


def _verdict() -> dict:
    summary = (
        "NO-GO cho giao dịch theo đúng chào giá của Bên bán: 1.200 tỷ, trả 30% khi ký, 70% sau khi sang tên vốn góp. "
        "Mức tin cậy theo project-director: Cao (về giá và cơ cấu) / Thấp (về chất lượng thật của dự án). "
        "Kết luận về giá đúng ở mọi kịch bản đã chạy: kể cả khi mọi lời Bên bán là thật và dự án \"sạch\" (không nợ, đã nộp đủ tiền SDĐ, chưa bán căn nào), "
        "giá trị cũng chỉ 713–1.039 tỷ, thấp hơn 1.200 tỷ. Giá trị hợp lý phần vốn góp khi thay C2C của QC vào mô hình CFO: "
        "kịch bản cơ sở của CFO 492 tỷ; cơ sở thực tế (C2C 822 tỷ, chậm 12 tháng) 208 tỷ; nếu tiền SDĐ thực tế chưa nộp khoảng 0; "
        "xấu nhất âm 1.046 tỷ (mua với giá 0 đồng vẫn lỗ). "
        "Ba lý do không sửa được bằng điều khoản hợp đồng: (1) rủi ro thu hồi đất (L-05), kê biên/hình sự (L-01, L-08) và mua phải vỏ pháp nhân (L-07), "
        "trong khi Bên bán có dấu hiệu kiệt tiền nên bồi hoàn không giới hạn mức từ họ không có giá trị; (2) User chưa có bộ máy phát triển dự án (P-01); "
        "(3) User chưa chứng minh được nguồn vốn đỉnh 2,2–3,2 nghìn tỷ ở kịch bản xấu nhất (P-04). "
        "Lối mở duy nhất: không chuyển đồng nào; ký LOI không ràng buộc, 0 đồng cọc, độc quyền 90 ngày; xác minh theo kế hoạch 30/60/90 ngày "
        "(04_project_director.md mục 9); chỉ xem xét lại thành CONDITIONAL GO khi đạt toàn bộ điều kiện tiên quyết và giá vốn góp theo công thức ≤ 200 tỷ. "
        "Không có thông tin nào làm 1.200 tỷ trở thành hợp lý: ở kịch bản cơ sở thực tế, liền kề phải bán 30,97 tỷ/căn (gấp 2,06 lần giả định) mới hoà vốn ở giá chào. "
        "Phán quyết dựa trên giả định bất lợi nhất (worst_case_ordered, Data Room 0 file, mọi số tiền là [GIẢ ĐỊNH]). Thông tin có thể làm thay đổi phán quyết: "
        "(a) văn bản cơ quan thuế xác nhận nghĩa vụ tiền SDĐ (biến lớn nhất: chênh 0 ↔ 208 tỷ giá trị); (b) chủ trương đầu tư còn hiệu lực, tiến độ còn đủ thời gian; "
        "(c) ngân hàng chấp thuận đổi chủ và xác nhận dư nợ; (d) 35 hợp đồng góp vốn có ngày ký và điều khoản rõ ràng; (e) kết quả kiểm định móng/cọc khối TM; "
        "(f) giá giao dịch thực tế khu vực (liền kề ≥ 17–18 tỷ/căn thì giá trị lên 350–400 tỷ); (g) User có đối tác phát triển có kinh nghiệm và cam kết tín dụng.\n"
        "TOP 5 RỦI RO HỢP NHẤT (04 mục 7): "
        "1) Tiền SDĐ không chứng từ: biến lớn nhất của giá trị (208 ↔ 0 tỷ), chặn GCN và chặn mở bán [L-02, F-03, cùng L-10, F-13 về NOXH; điểm 25; 103,5 / 345 / 524 tỷ, cộng NOXH 60–75 tỷ]. "
        "2) 35 (có thể 45) hợp đồng góp vốn: nợ thực, nguy cơ vô hiệu, hình sự, kê biên; dòng tiền huy động có thể đã rò rỉ [L-01, F-04, C-11, L-08, F-11; 25; 373,8 tỷ worst; kê biên = mất dự án]. "
        "3) Giá chào vượt xa giá trị sau khi dùng C2C thật: giá trị 208 tỷ (thực tế), 435 tỷ (tốt nhất), −1.046 tỷ (xấu nhất) [F-01, C-02, F-08, F-12, C-01, C-03; 25; NPV ở giá chào −968 tỷ thực tế / −2.179,5 tỷ xấu nhất]. "
        "4) Năng lực triển khai và vốn đỉnh của User: không bộ máy, không mô hình triển khai, peak 2,2–3,2 nghìn tỷ chưa có nguồn [P-01, P-04, P-02, F-05, L-14, P-08; 25; nhu cầu vốn 2.212–3.212 tỷ, không phải lỗ]. "
        "5) QSDĐ thế chấp 300 tỷ, change of control, giải chấp theo căn chưa được ngân hàng cam kết [L-03, F-06, L-12; 25; 344,3 tỷ trả ngay nếu ngân hàng đòi nợ trước hạn]. "
        "Ngay sau Top 5: cơ cấu 30/70 (L-04, F-02, điểm 25), không vào Top 5 vì xử lý được hoàn toàn bằng việc từ chối, nhưng là deal-breaker số 1 của giao dịch; tiến độ/thu hồi đất (L-05, 20).\n"
        "THIỆT HẠI TỐI ĐA HỢP NHẤT (không cộng cột phơi nhiễm vì các phát hiện chồng lấn): NPV ở giá chào, kịch bản Xấu nhất chạy lại = −2.179.500.000.000 VNĐ. "
        "Peak funding 3.212.200.000.000 (ở giá chào) / 2.212.200.000.000 (ở giá 200 tỷ) là nhu cầu vốn, không phải lỗ."
    )
    conditions = [
        "Lối mở duy nhất: không chuyển đồng nào; ký LOI không ràng buộc, 0 đồng cọc, độc quyền 90 ngày; xác minh theo mục 9; chỉ xem xét lại thành CONDITIONAL GO khi đạt toàn bộ điều kiện dưới đây VÀ giá vốn góp theo công thức ≤ 200 tỷ.",
        "Cổng 0 (trước khi ký bất kỳ văn bản ràng buộc nào hoặc chuyển bất kỳ khoản tiền nào) - 1: LOI ghi rõ: không ràng buộc, 0 đồng cọc, độc quyền ≤ 90 ngày.",
        "Cổng 0 - 2: Bên bán cho kiểm định độc lập hiện trường và chịu hoặc chia chi phí kiểm định (deal-breaker 1 của QC).",
        "Cổng 0 - 3: Bên bán nộp ≥ 80% hồ sơ ưu tiên Cao trong 30 ngày: 1.1–1.10, 1.13, 2.1–2.6, 3.1–3.6 theo project_data/README.md. Không đạt thì dừng. Chi phí chìm lúc đó ≤ 1 tỷ.",
        "Cổng 0 - 4: Bên bán cam kết vận hành trong thời gian độc quyền: không ký hợp đồng khách hàng mới; không vay thêm; không chuyển tiền cho bên liên quan; không di dời vật tư/thiết bị; duy trì bảo vệ và bảo hiểm công trường.",
        "Cổng 0 - 5: HĐQT User phê duyệt nội bộ trần giá (walk-away), ngân sách thẩm định và mô hình triển khai (P-07).",
        "Trước khi ký SPA - S-1: Đồng nhất chủ thể: chủ trương đầu tư, quyết định giao đất, GCN, GPXD đều đứng tên Công ty TNHH Dự án Thử Nghiệm A. Bên bán sở hữu 100% vốn góp, không cầm cố, không tranh chấp, không có BCC/hợp tác với bên thứ ba (L-07, L-13).",
        "Trước khi ký SPA - S-2: Chủ trương đầu tư còn hiệu lực, tiến độ còn ≥ 36 tháng, không có quyết định xử lý chậm tiến độ/thu hồi (L-05).",
        "Trước khi ký SPA - S-3: Tra cứu sạch: đăng ký biện pháp bảo đảm, toà án, thi hành án, ghi chú ngăn chặn tại văn phòng đăng ký đất đai, cổng trái phiếu, CIC (L-08, F-11).",
        "Trước khi ký SPA - S-4: Báo cáo kiểm định độc lập (PDA/nén tĩnh cọc TM, khoan lõi, ăn mòn), đo đạc khối lượng, thẩm tra C2C. Giá được tính lại trên C2C đã thẩm tra (C-01, C-02, C-03).",
        "Trước khi ký SPA - S-5: Đối chiếu nguồn và sử dụng vốn: 300 tỷ vay + 90 tỷ khách + vốn chủ so với khoảng 108 tỷ giá trị thi công (QC) và số tiền SDĐ đã nộp. Có sao kê ngân hàng (F-11, L-02).",
        "Trước khi ký SPA - S-6: User có: GĐ phát triển dự án đã bổ nhiệm; mô hình triển khai đã chọn; thư cam kết tín dụng có điều kiện; nguồn vốn ≥ peak funding Xấu + 15% (P-01, P-02, P-04, F-05).",
        "Thanh toán theo mốc - Cọc 2%: ký SPA; tiền vào tài khoản phong toả tại ngân hàng do User chọn; hoàn 100% kèm phạt cọc nếu CP không đạt trước long-stop (6–9 tháng).",
        "Thanh toán theo mốc - Đợt 1 (20%, TRẢ THẲNG cho NSNN / ngân hàng / khách hàng thay Bên bán): cơ quan thuế xác nhận nghĩa vụ đất (L-02/F-03); ngân hàng chấp thuận đổi chủ, có xác nhận dư nợ (payoff letter) và cam kết giải chấp theo căn (L-03/F-06); 35 hợp đồng khách hàng đã thanh lý hoặc chuyển đổi có xác nhận từng khách (L-01/F-04); nhà thầu cũ đã thanh lý, bàn giao hồ sơ và công trường (C-04); bring-down tra cứu ngăn chặn.",
        "Thanh toán theo mốc - Đợt 2 (15%, Bên bán): đăng ký thay đổi chủ sở hữu; bàn giao con dấu, tài khoản, hồ sơ gốc, công trường; ký TSA.",
        "Thanh toán theo mốc - Đợt 3 (15%, Bên bán): văn bản xác nhận đã hoàn thành nghĩa vụ đất, gồm cả NOXH.",
        "Thanh toán theo mốc - Đợt 4 (15%, Bên bán): văn bản đủ điều kiện bán nhà hình thành trong tương lai, đã giải chấp căn đầu tiên.",
        "Thanh toán theo mốc - Holdback 33% (escrow): giữ 36 tháng, giải toả 50% ở tháng 18 nếu không có khiếu nại; bù trừ bồi hoàn thuế, khách hàng, nhà thầu, bên liên quan, khuyết tật móng TM. Mốc 3 hoặc mốc 4 trễ so với lịch cam kết thì phần giá còn lại giảm 8–10 tỷ/tháng.",
        "Giá: không đưa con số giá trước khi có dữ liệu xác minh. Dùng công thức completion accounts: neo EV \"sạch\" theo kịch bản cơ sở thực tế khoảng 713 tỷ (C2C 822 tỷ, chậm 12 tháng), trừ đồng-đổi-đồng dư nợ thực tế, tiền SDĐ còn phải nộp kèm tiền chậm nộp, 100% tiền khách đã thu kèm chênh lệch giá khoá, nợ nhà thầu, thuế truy thu, NOXH. Minh hoạ nếu lời Bên bán đúng hoàn toàn: vốn góp 208 tỷ (NPV = 0 ở hurdle 15%); mở đàm phán 100–150 tỷ; trần 200 tỷ; vượt 200 tỷ chỉ khi có ≥ 20 giao dịch thực tế chứng minh liền kề ≥ 17,3 tỷ/căn. Các mức 100–200 tỷ chỉ là minh hoạ, không được dùng làm số đàm phán.",
        "Tách khối TM khỏi giá cố định, trả bằng earn-out theo doanh thu bán TM thực tế; móng không đạt thì earn-out về 0 (C-03, F-12).",
        "Bắt buộc thêm (holdback 33% của giá 150–200 tỷ chỉ khoảng 50–66 tỷ, không đủ phủ nghĩa vụ ẩn): bồi hoàn không giới hạn mức cho nhóm cốt lõi (đất, tiền SDĐ, hợp đồng khách hàng, thuế trước closing, bảo lãnh ẩn, khuyết tật móng TM 5 năm); bảo lãnh của công ty mẹ hoặc cổ đông Bên bán, hoặc cầm cố tài sản khác; MAC và long-stop.",
    ]
    return {"decision": "NO-GO", "confidence": "Cao", "summary": summary, "conditions": conditions}


def _deal_breakers() -> list:
    present = "[Theo worst_case_ordered: coi là ĐANG HIỆN HỮU, tự nó đủ để kết luận NO-GO] "
    rows = [
        ("DB-1: Data Room trống, hoặc Bên bán từ chối kiểm định độc lập",
         present + "Nguồn: L DB-1; QC 1. Xử lý được bằng hợp đồng: Không, Bên bán phải hợp tác. Không có bằng chứng cho bất kỳ khẳng định nào của Bên bán.",
         "Bên bán nộp đủ hồ sơ ưu tiên Cao 1.1–1.10, 1.13, 2.1–2.6, 3.1–3.6 (bản sao có số hiệu, ngày ký, dấu cơ quan) và legal-advisor chạy lại thẩm định; Bên bán cho kiểm định độc lập hiện trường và chịu hoặc chia chi phí (Cổng 0, mục 2a)."),
        ("DB-2: Cơ cấu 30% khi ký / 70% sau sang tên",
         "Nguồn: L DB-6; QC 7; CFO 2. Xử lý được bằng hợp đồng: Có, thay bằng mục 2c. 360 tỷ trả trước không bảo đảm; trả tiền trước cho một ẩn số.",
         "Thay bằng lịch thanh toán theo mốc của Hội đồng (mục 2c): cọc 2% vào escrow chỉ khi ký SPA (giai đoạn LOI 0 đồng); đợt 1 20% trả thẳng cho chủ nợ khi đạt CP; đợt 2–4 mỗi đợt 15%; holdback 33% trong 36 tháng."),
        ("DB-3: Giá vốn góp > giá trị hợp lý sau thẩm tra (hiện tại: > 200 tỷ ở kịch bản cơ sở thực tế)",
         "Nguồn: CFO 1; QC 6. Xử lý được bằng hợp đồng: Có, công thức giá. NPV âm ở cả 3 kịch bản của CFO ở giá ≥ 1.200 tỷ, kể cả khi mọi lời Bên bán là đúng.",
         "Giá vốn góp theo công thức completion accounts (mục 2d), trần 200 tỷ ở kịch bản cơ sở thực tế; vượt 200 tỷ chỉ khi có ≥ 20 giao dịch thực tế chứng minh liền kề ≥ 17,3 tỷ/căn."),
        ("DB-4: Chủ thể dự án / quyền sở hữu vốn góp không thống nhất, hoặc có BCC với bên thứ ba",
         present + "Nguồn: L DB-2; L-13. Xử lý được bằng hợp đồng: KHÔNG (vỏ pháp nhân). Có thể mua vỏ pháp nhân.",
         "Chủ trương đầu tư, quyết định giao đất, GCN, GPXD đều đứng tên Công ty TNHH Dự án Thử Nghiệm A; Bên bán sở hữu hợp pháp 100% vốn góp, không cầm cố/tranh chấp; không có BCC/hợp tác với bên thứ ba (S-1)."),
        ("DB-5: Không có văn bản của cơ quan thuế xác nhận nghĩa vụ tiền SDĐ",
         "Nguồn: L DB-3; CFO 3. Xử lý được bằng hợp đồng: Một phần, trừ giá sau khi có số xác nhận. Nghĩa vụ ngân sách tới hàng trăm tỷ, chặn cấp GCN; khoản dao động 420,6 tỷ phụ thuộc vào đúng một tài liệu này.",
         "Văn bản cơ quan thuế xác nhận số đã nộp/còn nợ và tiền chậm nộp; phần còn nợ trừ thẳng vào giá hoặc nộp trước đóng giao dịch (trả thẳng cho NSNN ở đợt 1)."),
        ("DB-6: Ngân hàng không chấp thuận đổi chủ / không cam kết giải chấp theo căn",
         "Nguồn: L DB-4; CFO 4. Xử lý được bằng hợp đồng: Không, phụ thuộc ngân hàng. Ngân hàng có thể đòi nợ trước hạn, xử lý QSDĐ, chặn sang tên; không giải chấp thì không mở bán được.",
         "Văn bản chấp thuận của ngân hàng (hoặc giải chấp qua tài khoản phong toả tại đóng giao dịch), xác nhận dư nợ (payoff letter) và cam kết giải chấp theo căn."),
        ("DB-7: Danh sách hợp đồng khách hàng chưa đầy đủ, chưa đối chiếu độc lập, chưa thanh lý hoặc chuyển đổi",
         "Nguồn: L DB-5; CFO 5. Xử lý được bằng hợp đồng: Một phần. Nguy cơ vô hiệu, kiện tập thể, hình sự, kê biên.",
         "Danh sách và bản gốc đầy đủ, đối chiếu độc lập; 35 hợp đồng thanh lý hoặc chuyển đổi hợp lệ có xác nhận từng khách (CP đợt 1); cam đoan và bồi hoàn không giới hạn mức cho hợp đồng ngoài danh sách. (Legal đề xuất escrow ≥ 135 tỷ [GIẢ ĐỊNH]; Hội đồng thay cơ chế escrow bằng trả thẳng cho khách + holdback 33% + bồi hoàn có tài sản bảo đảm, xem 04 mục 3 dòng 5.)"),
        ("DB-8: Tiến độ quá hạn / có quyết định thu hồi hoặc chấm dứt dự án",
         present + "Nguồn: L DB-7. Xử lý được bằng hợp đồng: KHÔNG. Có thể mất toàn bộ dự án.",
         "Chủ trương đầu tư còn hiệu lực, tiến độ còn ≥ 36 tháng, không có quyết định xử lý chậm tiến độ/thu hồi (S-2)."),
        ("DB-9: Kê biên, vụ án hình sự, trái phiếu bảo đảm bằng dự án",
         present + "Nguồn: L DB-8. Xử lý được bằng hợp đồng: KHÔNG. Đóng băng dự án.",
         "Xác nhận không có biện pháp ngăn chặn tại văn phòng đăng ký đất đai và cơ quan thi hành án, cập nhật ngay trước đóng giao dịch (bring-down); không có trái phiếu bảo đảm bằng dự án (S-3)."),
        ("DB-10: Móng/cọc TM không đạt tải 9 tầng; PCCC buộc sửa kết cấu đã đổ",
         "Nguồn: QC 2, 5. Xử lý được bằng hợp đồng: Có nếu tách khối TM ra khỏi giá (earn-out). Sai móng phải gia cố hoặc phá dỡ; thiếu PCCC thì khối TM không được đưa vào sử dụng.",
         "Kết quả thí nghiệm cọc đạt tải thiết kế cho 9 tầng (C-03); văn bản thẩm duyệt PCCC hợp lệ cho thiết kế hiện tại (C-05); khối TM tách khỏi giá cố định, trả bằng earn-out."),
        ("DB-11: Thi công sai GPXD/1/500 mà không điều chỉnh được",
         "Nguồn: QC 3. Xử lý được bằng hợp đồng: Không. Bị xử phạt, buộc tháo dỡ phần sai phép, đình chỉ thi công.",
         "GPXD còn hiệu lực, khớp hiện trạng (biên bản đo vẽ độc lập), hoặc có điều chỉnh được phê duyệt (C-06)."),
        ("DB-12: Nhà thầu cũ chiếm giữ công trường/hồ sơ, không có thanh lý trước closing",
         "Nguồn: QC 4. Xử lý được bằng hợp đồng: Có, CP. Nhà thầu giữ hồ sơ hoàn công/nhật ký và mặt bằng để đòi nợ.",
         "Thanh lý toàn bộ hợp đồng thi công, nhà thầu xác nhận không còn khiếu nại, bàn giao đủ hồ sơ hoàn công/nhật ký và công trường trước closing (C-04, CP đợt 1)."),
        ("DB-13: User không chứng minh nguồn vốn ≥ peak Xấu + 15% và không có GĐ dự án / đối tác phát triển",
         present + "Nguồn: CFO 6; P-01, P-04. Xử lý được bằng hợp đồng: KHÔNG, điều kiện nội bộ của User. Peak funding 2,2–3,2 nghìn tỷ chưa có nguồn; User chưa có bộ máy phát triển dự án.",
         "User có GĐ phát triển dự án đã bổ nhiệm; mô hình triển khai đã chọn; thư cam kết tín dụng có điều kiện; nguồn vốn ≥ peak funding Xấu + 15% (S-6)."),
    ]
    return [{"item": i, "reason": r, "condition_to_clear": c} for i, r, c in rows]


def _assumptions() -> list:
    pd_rows = [
        ("\"1.200 tỷ là giá hợp lý\"", "0 file (thiếu 3.7, 3.8)",
         "Ở kịch bản thực tế, trả thừa khoảng 992 tỷ (1.200 − 208). Hoà vốn cần liền kề 30,97 tỷ/căn",
         "Bán giá trị \"khi hoàn thành\" trong khi User gánh C2C, nợ, rủi ro"),
        ("\"Trả 30% khi ký, 70% sau sang tên là an toàn\"", "Không có dự thảo SPA",
         "360 tỷ mất ngay nếu giao dịch đổ. Sau sang tên User đã trả 100% mà mọi rủi ro còn nguyên",
         "Cầm tiền trước mọi xác minh"),
        ("\"Đã nộp 70% tiền SDĐ\"", "0 chứng từ",
         "Thêm tới 420,6 tỷ (worst 524 so với 103,5)", "Đẩy nghĩa vụ ngân sách sang User"),
        ("\"Thế chấp 300 tỷ là việc của Bên bán\"", "0 hợp đồng tín dụng",
         "344,3 tỷ trả ngay nếu ngân hàng đòi nợ trước hạn; không mở bán được", "Nhận đủ giá mà không trả nợ"),
        ("\"35 khách = đầu ra có sẵn\"", "0 hợp đồng",
         "Thực chất là nợ: tới 373,8 tỷ, kèm rủi ro hình sự/kê biên", "Đã tiêu 90 tỷ, bán luôn nghĩa vụ giao nhà"),
        ("\"Đã làm khoảng 1/3 dự án\"", "0 hồ sơ nghiệm thu",
         "Theo giá trị chỉ 5–16,5%. C2C 639–1.108 tỷ", "Thổi phồng giá phần dở dang"),
        ("\"Mua vốn góp nhanh gọn\"", "0 tài liệu",
         "Kế thừa mọi nghĩa vụ ẩn, không có trần. Không được tính giá mua vào chi phí khi tính thuế",
         "Thoát nợ mà không giải trình với Nhà nước"),
        ("(Ngầm) \"Thuê nhà thầu là làm tiếp được\"", "Không có kế hoạch triển khai",
         "Chậm 24 tháng: −178 tỷ. Tự quản lý: +183 tỷ C2C. Nguy cơ dừng lần hai", "Bên bán đã thoát trước khi lộ ra"),
        ("(Ngầm) \"Vài tháng là bán được hàng\"", "Không có lộ trình pháp lý",
         "Mở bán thực tế M15–M24, GCN M42–M60", "Giấu chi phí thời gian vào giá"),
        ("(Ngầm) \"Đủ vốn làm tiếp\"", "Không có kế hoạch nguồn vốn",
         "Peak 2,2–3,2 nghìn tỷ; lây lan sang công ty mẹ (P-08)", "Không liên quan, Bên bán đã thoát"),
        ("\"Data Room trống là tạm thời\"", "n/a",
         "Hồ sơ không tồn tại hoặc xấu", "Tạo áp lực để User ký trước khi thẩm định"),
    ]
    out = [
        {"assumption": a, "challenge": f"(1) Bằng chứng trong project_data/: {ev}. (3) Bên bán được lợi: {gain}.",
         "worst_case": f"(2) Sai thì thiệt: {loss}.", "agent": AGENT_PD}
        for a, ev, loss, gain in pd_rows
    ]
    # Các giả định có trong báo cáo agent nhưng không nằm trong bảng hợp nhất mục 8 của project-director.
    out += [
        {"assumption": "\"Phần đã xây (móng + 3 tầng TM, 40 căn thô) là tài sản có giá trị\"",
         "challenge": "Chưa thấy GPXD, thẩm duyệt PCCC, thẩm định thiết kế, biên bản nghiệm thu. Nếu sai phép hoặc sai thiết kế PCCC thì phần này có thể phải điều chỉnh hoặc tháo dỡ. GPXD theo luật cũ phải đối chiếu chuyển tiếp với Luật XD 135/2025. (a) 0 tài liệu. (c) Bên bán định giá cao phần dở dang.",
         "worst_case": "Bị phạt, buộc tháo dỡ phần vi phạm, đình chỉ thi công.", "agent": "legal-advisor"},
        {"assumption": "(Ngầm) \"Giá 1.200 tỷ là giá toàn bộ dự án\"",
         "challenge": "Chưa rõ 1.200 tỷ là giá vốn chủ sở hữu (equity value) hay giá đã trừ nợ (enterprise value).",
         "worst_case": "[GIẢ ĐỊNH] Đây là equity value, và nợ 300 tỷ + tiền sử dụng đất còn thiếu + 90 tỷ khách hàng vẫn ở lại công ty. Khi đó chi phí thực tế cho User có thể vượt 2.100 tỷ.",
         "agent": "legal-advisor"},
        {"assumption": "(Ngầm) \"Chất lượng tốt, chỉ cần làm tiếp\"",
         "challenge": "(1) KHÔNG CÓ kiểm định. Thời gian dừng thi công chưa rõ, giả định > 12 tháng. (3) Nhà thầu mới sẽ từ chối bảo hành phần cũ, nên trách nhiệm chất lượng rơi hết vào User.",
         "worst_case": "(2) Theo nguyên tắc: mặc định có suy giảm (ăn mòn thép chờ, thấm, nứt, lún) cho đến khi có kết quả kiểm định.",
         "agent": "construction-qc"},
        {"assumption": "(Ngầm) \"80 căn còn lại / hạ tầng chắc đã có gì đó\"",
         "challenge": "(1) KHÔNG CÓ thông tin nào. (3) Che đi khoản chi lớn nhất mà người mua chưa có kinh nghiệm thường bỏ sót.",
         "worst_case": "(2) Giả định bất lợi: 0% hoàn thành. Hạ tầng kỹ thuật 5 ha cùng đấu nối ngoài hàng rào cần 60–115 tỷ, User có thể chưa tính.",
         "agent": "construction-qc"},
    ]
    return out


def _price_adjustments() -> list:
    pre = "finance-cfo mục 3 (PV ở hurdle 15%, cộng dồn theo thứ tự; mức tác động phụ thuộc vị trí trong chuỗi). "
    rows = [
        ("1. Phần giá vượt giá trị dự án \"sạch\"", -161261315811, "DCF khi coi như không nợ, SDĐ đã nộp đủ, chưa bán căn nào = 1.038.738.684.189 (F-01)"),
        ("2. 35 HĐ góp vốn: 90 tỷ đã thu (Bên bán giữ) + giá khoá 80%", -134878267623, "Giả định; KHÔNG CÓ HĐ (F-04)"),
        ("3. Nợ vay 300 tỷ + lãi 11%/năm", -294330849419, "Lời Bên bán; KHÔNG CÓ HĐ tín dụng (F-06)"),
        ("4. Tiền SDĐ còn nợ 30% (đúng như lời Bên bán)", -87219976664, "30% × 345 tỷ (giả định) (F-03)"),
        ("5. Nợ nhà thầu cơ sở", -30211096601, "Giả định 30 tỷ (F-09). Sau dòng này: Giá trị hợp lý CƠ SỞ = 492.098.493.881 (NPV = 0 tại hurdle 15%)"),
        ("6. Tiền SDĐ: không có chứng từ, coi 100% chưa nộp", -203513278882, "worst_case_ordered (F-03)"),
        ("7. Tiền SDĐ: xác định lại giá đất +30%", -87219976664, "Giả định; NĐ 103/2024 [CẦN XÁC MINH] (F-03)"),
        ("8. Tiền chậm nộp ~21,9% (0,03%/ngày × 730 ngày)", -63670582965, "Mức 0,03%/ngày [CẦN XÁC MINH] (Luật Quản lý thuế, chưa có trong KB) (F-03)"),
        ("9. Nghĩa vụ NOXH nộp bằng tiền (20% đất ở × 25 tr/m²)", -50562305312, "Luật Nhà ở 27/2023, NĐ 100/2024 [CẦN XÁC MINH] (F-13)"),
        ("10. Ngân hàng đòi nợ trước hạn (change of control) + lãi treo 33 tỷ", -37264286463, "KHÔNG CÓ HĐ tín dụng (F-06)"),
        ("11. Nợ nhà thầu worst (80 tỷ)", -50351827669, "Giả định (F-09)"),
        ("12. Thuế truy thu + phạt lịch sử (GTGT/TNDN tạm nộp trên 90 tỷ tiền khách + năm chưa thanh tra)", -29683355098, "Giả định 30 tỷ (F-10)"),
        ("13. Thêm 10 HĐ góp vốn chưa công bố, giá khoá 70%, phạt chậm bàn giao 12%/năm", -92971086774, "worst_case_ordered (F-04)"),
        ("14. Cơ sở tính thuế thấp hơn (chi phí lịch sử thiếu chứng từ, 400 tỷ)", -21830203499, "Giả định (F-10)"),
        ("15. Chi phí xây dựng +30%", -121304813574, "Chờ construction-qc (F-09); xem dòng 20: Hội đồng đã thay bằng C2C của QC"),
        ("16. Giá bán −20%", -197279044844, "Độ nhạy (F-08)"),
        ("17. Pháp lý chậm +24 tháng", -175203629160, "Độ nhạy (F-07)"),
        ("18. Chi phí vốn / lãi suất +4 điểm", -72350419103, "Độ nhạy (F-05)"),
        ("19. Tốc độ bán chậm 50%", -109911313903, "Độ nhạy (F-12). Sau dòng này: Giá trị WORST-CASE của CFO = −821.017.630.028"),
    ]
    out = [{"item": i, "amount_vnd": a, "basis": pre + b} for i, a, b in rows]
    out.append({
        "item": "20. Hội đồng chạy lại: thay C2C CFO (Xấu nhất 728 tỷ) bằng C2C QC Xấu nhất (1.108 tỷ)",
        "amount_vnd": -225382369972,
        "basis": ("project-director 04 mục 3 dòng 1 và bảng giá trị chạy lại: \"CFO Xấu nhất + C2C QC Xấu nhất\" (C2C 1.108 tỷ, trễ 24 tháng) "
                  "giá trị hợp lý = −1.046,4 tỷ (CFO gốc −821.017.630.028). Số tiền dòng này là phần chênh −1.046.400.000.000 − (−821.017.630.028), "
                  "tính từ số làm tròn 1 chữ số thập phân của Hội đồng. Không cộng thêm +15%/+30% của CFO vì C2C của QC đã gồm dự phòng. "
                  "Sau dòng này: Giá trị WORST-CASE hợp nhất ≈ −1.046,4 tỷ (mua với giá 0 đồng vẫn lỗ)."),
    })
    return out


def _data_requests() -> list:
    rows = [
        ("1.1 Quyết định chấp thuận chủ trương đầu tư/chấp thuận nhà đầu tư và mọi lần điều chỉnh; chứng từ ký quỹ bảo đảm thực hiện dự án; văn bản nhắc nhở/xử lý chậm tiến độ", "L-05, L-07, F-07 (legal mục 5 #1; CFO 1.1)", "Cao"),
        ("1.2 / 1.3 Quyết định giao đất/cho thuê đất; GCN QSDĐ tất cả thửa, kèm trang ghi chú biến động/thế chấp", "L-03, L-07 (legal mục 5 #2)", "Cao"),
        ("1.4 Quyết định phê duyệt giá đất, thông báo nộp tiền SDĐ, giấy nộp tiền vào NSNN có xác nhận KBNN, văn bản ghi nợ/tạm nộp; văn bản xác nhận nghĩa vụ tài chính đất đai của cơ quan thuế", "L-02, F-03: biến lớn nhất của giá trị (khoản dao động 420,6 tỷ phụ thuộc đúng tài liệu này) (legal #3; CFO #1)", "Cao"),
        ("1.5 Hồ sơ GPMB: phương án duyệt, danh sách hộ đã/chưa bàn giao, khiếu nại; tình trạng đất công xen kẹt; biên bản bàn giao mặt bằng", "L-09 (legal #4)", "Cao"),
        ("1.6 Quyết định 1/500 và tổng mặt bằng, mọi điều chỉnh, hồ sơ đang trình", "L-10, C-06, C-09 (legal #5)", "Cao"),
        ("1.7 / 3.6 Hợp đồng tín dụng, hợp đồng thế chấp/cầm cố (kể cả cầm cố phần vốn góp), phụ lục, xác nhận dư nợ do ngân hàng ký (gốc, lãi, phí, nợ quá hạn), điều khoản change of control, cam kết chéo, bảo lãnh; hồ sơ trái phiếu nếu có", "L-03, L-08, F-06 (legal #6; CFO #2)", "Cao"),
        ("1.8 / 3.4 Toàn bộ 35 hợp đồng góp vốn cùng mọi văn bản đặt cọc/giữ chỗ/hợp tác khác với khách hàng; phụ lục kỹ thuật/danh mục vật liệu bàn giao; chứng từ thu tiền; sổ chi tiết công nợ khách hàng; sao kê ngân hàng nhận tiền; danh sách khiếu nại", "L-01, F-04, C-11, P-06 (legal #7; QC 7A #15; CFO #3)", "Cao"),
        ("1.9 Văn bản Sở Xây dựng xác nhận đủ điều kiện bán nhà hình thành trong tương lai; hợp đồng bảo lãnh ngân hàng", "L-12 (legal #8; CFO #9)", "Cao"),
        ("1.10 Danh sách tranh chấp, vụ kiện, quyết định kê biên/phong toả; kết luận thanh tra/kiểm toán; cam kết của Bên bán về hình sự", "L-08, C-10 (legal #9)", "Cao"),
        ("1.13 GCN ĐKDN, điều lệ, sổ đăng ký thành viên, chứng từ góp đủ vốn điều lệ (vốn điều lệ thực góp), nghị quyết chấp thuận giao dịch, văn bản từ bỏ quyền ưu tiên; danh sách hợp đồng với bên liên quan và mọi hợp đồng hợp tác/BCC về dự án", "L-06, L-07, L-13, F-10, F-11 (legal #10; CFO #7)", "Cao"),
        ("2.1 Báo cáo khảo sát địa chất, địa hình (số hố khoan, độ sâu)", "C-01, C-03, C-10 (QC 7A #1)", "Cao"),
        ("2.2 Thiết kế cơ sở + văn bản thẩm định; thiết kế kỹ thuật/bản vẽ thi công + văn bản thẩm định/phê duyệt, mọi lần điều chỉnh", "C-01, C-03, C-06 (QC 7A #2; legal #11)", "Cao"),
        ("2.3 GPXD + điều chỉnh/gia hạn, hoặc căn cứ miễn phép; thông báo khởi công", "C-06, L-11 (QC 7A #3; legal #11)", "Cao"),
        ("2.4 Văn bản thẩm duyệt thiết kế PCCC (ghi rõ quy chuẩn áp dụng)", "C-05, L-11 (QC 7A #4; legal #11)", "Cao"),
        ("2.5 Biên bản thí nghiệm cọc: nén tĩnh, PDA, siêu âm/biến dạng nhỏ; hồ sơ xử lý cọc lỗi", "C-03 (QC 7A #5)", "Cao"),
        ("2.6 Biên bản nghiệm thu công việc, giai đoạn (gồm nghiệm thu móng); kết quả nén mẫu bê tông theo từng đợt đổ; chứng chỉ và thí nghiệm kéo uốn thép", "C-01, L-12 (QC 7A #6; legal #11)", "Cao"),
        ("3.1 BCTC kiểm toán 3 năm và BCTC quản trị gần nhất; sổ chi tiết công nợ bên liên quan; sao kê toàn bộ tài khoản; danh sách bảo lãnh công ty đã cấp", "L-06, F-11: phép thử nguồn/sử dụng vốn (khe hở 12) (legal #12; CFO #4)", "Cao"),
        ("3.2 / 3.3 Tổng mức đầu tư được duyệt; chi phí luỹ kế theo hạng mục; danh sách hợp đồng thi công/tư vấn kèm giá trị đã nghiệm thu, đã thanh toán, còn nợ, bảo lãnh, có xác nhận đối chiếu của từng nhà thầu", "C-04, F-09, L-06 (QC 7A #12, #13; CFO #5; legal #12)", "Cao"),
        ("3.5 Quyết toán thuế, biên bản thanh tra/kiểm tra thuế, xác nhận nghĩa vụ thuế; tờ khai GTGT/TNDN đối với tiền thu từ khách", "F-10, L-06 (CFO #6; legal #12)", "Cao"),
        ("Kiểm định độc lập trước khi ký (QC 7B): PDA/nén tĩnh cọc TM, khoan lõi, bật nẩy, siêu âm, đo ăn mòn, khảo sát 40 căn thô và nhà lân cận; đo đạc khối lượng thực tế; thẩm tra C2C; rà soát PCCC và kết cấu móng TM. Chi phí ước tính 2,5–5,0 tỷ [CẦN XÁC MINH bằng báo giá], khoảng 10–12 tuần; Bên bán chịu hoặc trừ vào giá", "C-01, C-02, C-03, C-05; CP S-4; DB-1", "Cao"),
        ("Phía User tự chuẩn bị: kế hoạch nguồn vốn theo quý cho kịch bản Xấu nhất + 15%, thư cam kết tín dụng có điều kiện; BCTC và năng lực vốn chủ sở hữu; cơ cấu sở hữu (có yếu tố nước ngoài không); làm rõ 1.200 tỷ là equity value hay enterprise value", "P-04, F-05, L-14, L-13; DB-13 (legal mục 5; CFO #11; PD S-6)", "Cao"),
        ("1.11 Văn bản nghĩa vụ quỹ đất NOXH và hạ tầng phải bàn giao cho Nhà nước", "L-10, F-13, C-09 (legal #13; CFO #8)", "Trung bình"),
        ("1.12 ĐTM / giấy phép môi trường", "Rủi ro đình chỉ; C-05, C-07 (legal #14)", "Trung bình"),
        ("1.14 Biên bản, quyết định xử phạt VPHC (xây dựng, đất đai, môi trường, PCCC)", "L-11 (legal #15)", "Trung bình"),
        ("Bảng đối chiếu văn bản gốc, cơ quan ban hành cũ và cơ quan kế thừa sau sắp xếp chính quyền 2 cấp", "L-15, P-03 (legal #16)", "Trung bình"),
        ("2.7 Nhật ký thi công; bản vẽ hoàn công phần đã thi công", "C-01, C-04 (QC 7A #7)", "Trung bình"),
        ("2.8 Số liệu quan trắc lún, nghiêng (công trình và nhà lân cận)", "C-10 (QC 7A #8)", "Trung bình"),
        ("2.9 Ảnh/video hiện trạng có ngày giờ; biên bản dừng thi công", "C-08, C-12 (QC 7A #9)", "Trung bình"),
        ("2.10 Thoả thuận đấu nối điện, nước, thoát nước, giao thông", "C-07 (QC 7A #10)", "Trung bình"),
        ("3.7 / 3.8 Phương án kinh doanh của Bên bán (chỉ để phản biện), chứng thư thẩm định giá", "F-01, F-08 (CFO #10)", "Trung bình"),
        ("Ngoài Data Room: ≥ 20 giao dịch LK/TM thực tế khu vực trong 12 tháng (bán kính 3 km); bảng giá đất và hệ số của tỉnh (lưu vào knowledge_base/03_finance_tax_rules/)", "F-08, F-01, F-03 (CFO #11; PD mục 9)", "Cao"),
        ("2.11 Danh mục vật tư, thiết bị tồn kho + chứng từ sở hữu", "C-14 (QC 7A #11; legal #17)", "Thấp"),
        ("3.9 Hợp đồng bảo hiểm công trình", "C-12 (QC 7A #14; legal #17)", "Thấp"),
    ]
    return [{"document": d, "reason": r, "priority": p} for d, r, p in rows]


def _sources() -> list:
    fw = "knowledge_base/01_legal_laws/gxd_dau_tu_xay_dung_framework.md (bản đồ văn bản, chưa toàn văn)"
    rows = [
        ("knowledge_base/INDEX.md", "Tình trạng KB (1 file) và Data Room (0 file); cập nhật 2026-12-05", True),
        ("project_data/README.md", "Danh mục hồ sơ bắt buộc 1.1–3.9 và mức ưu tiên", True),
        ("outputs/DD_khu-dan-cu-thu-nghiem-a_20261205/00_cong_thong_tin.md", "Dữ kiện User/Bên bán cung cấp; worst_case_ordered. Chỉ là lời khai, chưa kiểm chứng", False),
        (fw, "Mục 1 (thời điểm áp dụng Luật XD 135/2025, chính quyền 2 cấp), mục 2 (Luật), mục 3 (Nghị định), mục 4 (QCVN/TCVN), mục 5 (bản đồ chủ đề). Phần lớn mục tự ghi CẦN XÁC MINH", False),
        ("Mô hình DCF của CFO và script chạy lại của Hội đồng", "outputs/DD_khu-dan-cu-thu-nghiem-a_20261205/models/dcf_model.py, run_all.py, rerun.py, rerun2.py (bản gốc trong scratchpad tạm). Mọi đầu vào là [GIẢ ĐỊNH]", False),
        ("Biên bản gốc các agent", "outputs/DD_khu-dan-cu-thu-nghiem-a_20261205/01_legal.md, 02_construction_qc.md, 03_finance_cfo.md, 04_project_director.md", True),
        ("Luật Kinh doanh BĐS 29/2023/QH15", "L-01, L-03, L-12, L-13, L-14, C-11, F-04, F-07, P-01, P-04, P-05, P-06; " + fw, False),
        ("Luật Đất đai 31/2024/QH15", "L-02, L-03, L-05, L-07, L-09, L-13, L-14, F-03, F-05, P-04; " + fw, False),
        ("Luật Nhà ở 27/2023/QH15", "L-01, L-10, L-12, C-09, F-04, F-13; " + fw, False),
        ("Luật Xây dựng 135/2025/QH15 (HL 01/07/2026, thay Luật 50/2014/QH13 và 62/2020/QH14)", "L-10, L-11, C-01, C-06, C-07, F-07, P-01, P-02, P-05; " + fw + " mục 1, 2", False),
        ("Luật Đầu tư 61/2020/QH14 sửa đổi bởi 57/2024/QH15", "L-05, L-07, L-13", False),
        ("Luật Doanh nghiệp 59/2020/QH14", "L-03, L-04, L-06, L-07, L-13, F-02, F-11, P-07", False),
        ("Bộ luật Dân sự 91/2015/QH13", "L-01, L-03, L-04, C-04, C-10, C-14, F-02, F-06, P-03, P-06, P-08", False),
        ("Bộ luật Hình sự; Bộ luật Tố tụng hình sự/dân sự", "L-01, L-08", False),
        ("Luật Quy hoạch đô thị và nông thôn 47/2024/QH15", "L-10", False),
        ("Luật PCCC và CNCH 55/2024/QH15", "L-11, C-05, P-05", False),
        ("Luật Bảo vệ môi trường 72/2020/QH14", "C-07", False),
        ("Luật Quản lý thuế (tiền chậm nộp 0,03%/ngày); Luật thuế TNDN; Luật thuế GTGT", "L-02, F-03, F-10; chưa có trong KB (03_finance_tax_rules/ trống)", False),
        ("NĐ 96/2024/NĐ-CP", "L-14", False),
        ("NĐ 102/2024/NĐ-CP", "L-14, F-05, P-04", False),
        ("NĐ 103/2024/NĐ-CP về tiền SDĐ, tiền thuê đất", "L-02, F-03; " + fw + " mục 3, 5", False),
        ("NĐ 100/2024/NĐ-CP về NOXH", "L-10, C-09, F-13; " + fw + " mục 3", False),
        ("NĐ 31/2021/NĐ-CP", "L-05 (cần xác minh hiệu lực và văn bản thay thế)", False),
        ("NĐ 206/2026/NĐ-CP; Thông tư BXD 36/2026, 37/2026, 38/2026", "C-02; " + fw + " (chỉ thấy trong menu GXD)", False),
        ("NĐ 207/2026/NĐ-CP; NĐ 06/2021/NĐ-CP", "C-01, C-03, C-13, P-01; " + fw + " mục 3", False),
        ("NĐ 210/2026/NĐ-CP; NĐ 37/2015/NĐ-CP; NĐ 50/2021/NĐ-CP (hợp đồng xây dựng)", "L-06, C-04, F-09, P-02; " + fw + " mục 3", False),
        ("NĐ 217/2026/NĐ-CP", "L-11, C-06", False),
        ("NĐ 16/2022/NĐ-CP xử phạt VPHC xây dựng", "L-11, C-06 (cần xác minh còn hiệu lực)", False),
        ("NĐ 62/2016/NĐ-CP về thí nghiệm chuyên ngành, kiểm định", "C-01", False),
        ("NĐ 136/2020/NĐ-CP; NĐ 50/2024/NĐ-CP (PCCC)", "C-05 (có thể đã bị thay)", False),
        ("NĐ 119/2015/NĐ-CP; NĐ 20/2022/NĐ-CP; NĐ 220/2026/NĐ-CP (bảo hiểm bắt buộc ĐTXD)", "C-12", False),
        ("QCVN 06:2022/BXD + sửa đổi 1:2023; QCVN 10:2025/BCA", "C-05; " + fw + " mục 4", False),
        ("TCVN 4453:1995; TCVN về thử tĩnh cọc, PDA, siêu âm cọc, thử nghiệm không phá huỷ, quan trắc lún (chưa rõ số hiệu)", "C-03, C-08, C-10; " + fw + " mục 4; KB 02_technical_standards/ trống", False),
        ("Quy định về trái phiếu doanh nghiệp; quy định ngân hàng về cho vay BĐS", "L-08, P-04, P-08 (chưa rõ số hiệu)", False),
        ("Văn bản về tổ chức chính quyền địa phương 2 cấp và sắp xếp đơn vị hành chính cấp tỉnh", "L-15 (chưa rõ số hiệu); " + fw + " mục 1.3", False),
        ("Bảng giá đất của tỉnh có dự án; suất vốn đầu tư BXD và đơn giá địa phương", "L-02, F-03, C-02 (chưa có trong KB; chưa biết tỉnh)", False),
        ("vbpl.vn, thuvienphapluat.vn, qlda.gxd.vn", "Không truy cập trong phiên này", False),
    ]
    return [{"ref": r, "location": l, "verified": v} for r, l, v in rows]


def _open_issues() -> list:
    return [
        "Ô \"Tổng phơi nhiễm tối đa (VNĐ)\" ở sheet Tổng quan là công thức SUM của generator trên cột phơi nhiễm. Các phát hiện L/C/F/P CHỒNG LẤN (ví dụ L-05, L-07, L-08, F-02 đều = 1.200 tỷ; F-05, P-04 là nhu cầu vốn), nên con số SUM này KHÔNG có ý nghĩa và không được dùng. Con số hợp nhất duy nhất theo project-director: NPV ở giá chào, kịch bản Xấu nhất chạy lại = −2.179.500.000.000 VNĐ. Peak funding 3.212.200.000.000 (giá chào) / 2.212.200.000.000 (giá 200 tỷ) là nhu cầu vốn, không phải lỗ. Schema hiện không có trường cho con số hợp nhất.",
        "Độ tin cậy: schema chỉ nhận 1 giá trị; đã chọn \"Cao\" theo phần kết luận về giá và cơ cấu. Nguyên văn project-director: \"Cao (về giá và cơ cấu) / Thấp (về chất lượng thật của dự án)\", đã ghi trong Tóm tắt.",
        "Đã áp điểm điều chỉnh của project-director (04 mục 4): L-04 20→25, F-03 20→25, L-08 15→20, F-11 12→16, L-11 12→16, L-12 12→16, F-07 16→20, F-05 20→25, L-14 9→12. Điểm gốc ghi ở cuối cột Mô tả của từng dòng. Không hạ điểm phát hiện nào.",
        "Phơi nhiễm đã thay theo project-director: F-01 1.960.812.750.345 → 2.179.500.000.000; L-02 480.000.000.000 → 524.055.000.000 (bỏ số của Legal, dùng trần của CFO). Câu Kịch bản xấu nhất của F-01 và L-02 vẫn giữ nguyên văn số gốc của agent.",
        "F-05 giữ phơi nhiễm gốc của CFO 2.869.831.260.000 (peak funding Xấu nhất theo C2C của CFO). Mô hình chạy lại của Hội đồng cho peak Xấu nhất ở giá chào 3.212.200.000.000, nhưng project-director không ra lệnh cập nhật F-05. Cả F-05 và P-04 (2.212.200.000.000, peak ở giá 200 tỷ) là nhu cầu vốn, không phải lỗ.",
        "Con số chồng lấn hoặc đã bị Hội đồng phân xử, vẫn giữ nguyên văn trong từng phát hiện: nghĩa vụ 35 khách hàng L-01 135 tỷ / C-11 20 tỷ / F-04 373,8 tỷ (Hội đồng dùng 373,8 tỷ của CFO cho worst); NOXH L-10 75 tỷ / F-13 60 tỷ (mô hình dùng 60, trần 75; hạ tầng xã hội C-09 40 tỷ là nghĩa vụ khác); nợ nhà thầu C-04 60 tỷ / F-09 (dùng 30/80 của CFO); C2C trong F-09 dựa trên số tạm 560 tỷ của CFO, Hội đồng đã thay bằng C2C của QC 639/822/1.108 tỷ; giá trị đã thi công CFO 177,6 tỷ (hạ tầng 40%) / QC 108 tỷ (hạ tầng 0%), Hội đồng dùng số của QC.",
        "Điều khoản bảo vệ trong cột SPA của từng phát hiện là đề xuất riêng của từng agent và mâu thuẫn nhau (cọc 3–5% L-04, ≤ 5% C-02, ≤ 2% F-02; escrow 135 tỷ L-01, 183 tỷ C-01, 85 tỷ C-03, escrow SDĐ 5 năm L-02, escrow 20–25% F-02). Phán quyết của Hội đồng thay thế: LOI 0 đồng, cọc 2% chỉ khi ký SPA, trả thẳng cho chủ nợ, holdback 33%, bồi hoàn có tài sản bảo đảm, earn-out khối TM (04 mục 2c, 2d, mục 3 dòng 5). Xem Điều kiện tiên quyết ở trên.",
        "Price bridge (sheet 6): dòng 1–19 là nguyên văn mục 3 của CFO (về −821.017.630.028). Dòng 20 là phần chênh do Hội đồng chạy lại với C2C QC Xấu nhất, tính từ số làm tròn −1.046,4 tỷ của project-director, nên giá trị cuối là xấp xỉ. Cộng dòng 1–5 ra 492.098.493.882, lệch 1 đồng so với số CFO ghi 492.098.493.881 do làm tròn trong bảng gốc.",
        "Lỗi nhỏ trong biên bản gốc, không đưa vào JSON: bảng 4d của CFO có số \"−1.184.644.261,279\" sai dấu phân cách; giá trị \"sạch\" CFO tính 1.038,7 tỷ, Hội đồng chạy lại được 1.020,2 tỷ (khác cách loại nợ nhà thầu/khách hàng). Dòng 1 của price bridge giữ số 1.038,7 tỷ của CFO.",
        "Trường evidence của F-01 và P-04 trỏ tới script trong scratchpad tạm (/private/tmp/...). Bản lưu bền đã có ở outputs/DD_khu-dan-cu-thu-nghiem-a_20261205/models/ (dcf_model.py, run_all.py, rerun.py, rerun2.py).",
        "Top 5 rủi ro hợp nhất và 9 câu hỏi còn mở của Hội đồng không có trường riêng trong schema. Top 5 đã ghi trong Tóm tắt phán quyết; 9 câu hỏi còn mở xem 04_project_director.md mục \"Câu hỏi còn mở\".",
        "Data Room 0 file và KB không có toàn văn luật: mọi số tiền là [GIẢ ĐỊNH], mọi căn cứ pháp lý là [CẦN XÁC MINH]. Báo cáo không được dùng làm số đàm phán.",
    ]


def build_static() -> dict:
    return {
        "meta": _meta(),
        "verdict": _verdict(),
        "deal_breakers": _deal_breakers(),
        "assumptions_challenged": _assumptions(),
        "price_adjustments": _price_adjustments(),
        "data_requests": _data_requests(),
        "sources": _sources(),
        "open_issues": _open_issues(),
    }

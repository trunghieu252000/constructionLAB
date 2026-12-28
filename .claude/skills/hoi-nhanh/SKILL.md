---
name: hoi-nhanh
description: Trả lời một câu hỏi về mua dự án bất động sản, pháp lý, đất đai, xây dựng, thuế, dòng tiền dựa trên kho luật và Data Room, có trích nguyên văn và kiểm trích dẫn bằng máy. Dùng cho mọi câu hỏi nghiệp vụ lẻ của User. Thẩm định cả dự án thì dùng pipeline trong CLAUDE.md.
---

# Hỏi nhanh, trả lời có căn cứ

1. **Làm rõ.** Nếu thiếu dữ kiện mà câu trả lời làm đổi kết luận (mua dự án hay mua cổ phần, tỉnh nào, mốc thời gian nào), hỏi tối đa 3 câu rồi dừng. Nếu trả lời được theo từng trường hợp thì trả lời luôn, chia trường hợp.
2. **Tra kho.** Theo mục "TRA KHO LUẬT" trong `CLAUDE.md`. Luôn mở nguyên văn Điều; luôn mở văn bản sửa đổi mà cảnh báo ⚠ nhắc tới; kiểm điều khoản chuyển tiếp. Câu hỏi về dự án cụ thể thì đọc thêm `ho_so_du_an/<ten-du-an>/` của đúng dự án đó.
3. **Hỏi chuyên gia khi cần.** Câu hỏi chạm từ hai mảng trở lên, hoặc sai thì mất tiền lớn: gọi song song các agent liên quan (`legal-advisor`, `construction-qc`, `finance-cfo`), sau đó đưa nguyên văn các ý kiến cho `project-director` bắt lỗi. Câu tra cứu đơn giản thì main tự trả lời.
4. **Viết nháp** ra file trong thư mục tạm, theo mẫu:
   - **Trả lời ngắn:** 1–3 câu, nói thẳng.
   - **Căn cứ:** từng ý kèm câu trích nguyên văn đúng mẫu trích dẫn.
   - **Phản biện:** giả định nào của User chưa có bằng chứng, nếu sai thì mất gì, Bên bán được lợi gì.
   - **Chưa chắc / còn thiếu:** văn bản hoặc hồ sơ kho chưa có.
   - **Việc cần làm tiếp.**
5. **Kiểm bằng máy:** `.venv/bin/python cong_cu/kho.py kiem <file nháp>`. Còn dòng `LỖI` thì mở lại nguyên văn và sửa câu trả lời, không được sửa câu trích cho "khớp ý" và không được gửi khi còn lỗi.
6. Gửi User bản đã đạt, kèm dòng cuối: `Đã kiểm N trích dẫn với kho luật`. Máy chỉ kiểm câu trích có thật và đúng Điều; **không** kiểm được cách hiểu luật, nên vấn đề hệ trọng vẫn phải nhờ luật sư xác nhận.

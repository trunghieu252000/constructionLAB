---
name: xem-agent
description: Tự mở trang dashboard theo dõi 5 agent hoạt động realtime trên trình duyệt. Dùng ngay khi User muốn xem/coi agent đang làm gì, dù diễn đạt thế nào - "coi agent hoạt động", "xem agent chạy", "xem tiến độ thẩm định", "agent đang làm gì", "mở dashboard", "mở bảng theo dõi", "show agents". Không dùng khi User hỏi về code của dashboard hoặc muốn sửa nó.
---

# Mở trang theo dõi agent

Chạy ngay, không hỏi lại User, không bắt User tự gõ lệnh hay tự mở link:

```
.venv/bin/python dashboard/open_dashboard.py
```

Script tự bật server chạy nền (nếu chưa chạy) rồi mở trình duyệt. Gọi lại nhiều lần không sao, server cũ được dùng lại.

- **Exit 0** → trả lời một câu: trang đã mở, kèm địa chỉ mà script in ra (cổng có thể khác 8765).
- **Exit 1** → báo nguyên văn lỗi, không nói là đã mở.
- **Thiếu `.venv/bin/python`** → chưa cài trên máy này: Windows nhấp đúp `setup-windows.bat`, macOS/Linux chạy `python3 .claude/hooks/setup_env.py`.

## Lưu ý
- Yêu cầu này **không phải** vấn đề cần thẩm định: không hỏi Cổng thông tin, không chạy pipeline.
- Nếu pipeline đang chạy thì mở trang rồi tiếp tục, không dừng hay chạy lại agent nào.
- Chưa có phiên thẩm định nào → trang ít dữ liệu. Có thể gợi ý xem phiên mẫu (`.venv/bin/python dashboard/demo_session.py`), nhưng chỉ chạy khi User đồng ý.

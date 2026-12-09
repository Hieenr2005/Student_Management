# P1 – Agent C

Trạng thái: Done

## Đã làm
- `docs/01-workflows/C.md`: UC08 Danh sách lớp (Admin), UC12 Lớp đang mở, UC13 Đăng ký, UC14 Hủy đăng ký, UC15 Lớp đã đăng ký.

## Quyết định và giả định
- CSDL không có cột trạng thái lớp nên mọi lớp đều "đang mở"; lớp hết chỗ hiển thị "Đã đầy".
- Hủy đăng ký thực hiện ở trang Lớp đã đăng ký; trang Lớp đang mở chỉ hiển thị nhãn "Đã đăng ký".
- Xung đột khi hai người tranh chỗ cuối: báo "Hệ thống đang bận, vui lòng thử lại."

## Cho agent khác
- A: UC09 được mở từ nút "Xem sinh viên" trên trang Danh sách lớp học phần (UC08).

## Cần từ agent khác
- Không.

## Còn dở / lỗi đã biết
- Không.

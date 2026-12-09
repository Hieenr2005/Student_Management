# P1 – Agent A

Trạng thái: Done

## Đã làm
- `docs/01-workflows/A.md`: UC01 Đăng nhập, UC02 Đăng xuất, UC09 Sinh viên của một lớp, UC10 Xem hồ sơ, UC11 Sửa hồ sơ.

## Quyết định và giả định
- Sai tên đăng nhập hay sai mật khẩu đều báo một thông báo chung.
- Đăng nhập xong: Admin vào Danh sách sinh viên, sinh viên vào Lớp đang mở (hoặc quay lại `ReturnUrl` nội bộ).
- Số điện thoại hợp lệ: 9–15 chữ số; `SoDT`, `Email` không bắt buộc (cột cho phép NULL).
- Sinh viên bị xóa trong lúc đăng nhập: mở Hồ sơ thì bị đăng xuất.

## Cho agent khác
- B dùng cùng quy tắc số điện thoại/email khi thêm, sửa sinh viên.

## Cần từ agent khác
- Không.

## Còn dở / lỗi đã biết
- Không.

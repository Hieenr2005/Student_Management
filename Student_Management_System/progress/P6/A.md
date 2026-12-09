# P6 – Agent A

Trạng thái: Done

## Đã làm
- `CurrentUser.StudentId()` bỏ giá trị mặc định, chỉ đọc claim `StudentId`.
- Xóa `Mock/` (file và dòng trong `.csproj`).
- `README.md` ở gốc repo: cài đặt, tài khoản mẫu, quy tắc nghiệp vụ, tài liệu.
- Thử đăng nhập 2 vai trò: đúng trang chủ theo vai trò, chặn chéo vai trò, sai mật khẩu báo lỗi chung, đăng xuất xong không vào lại được.

## Quyết định và giả định
- README ghi bằng UTF-8 (bản cũ là UTF-16 chỉ có tiêu đề).

## Cho agent khác
- Không.

## Cần từ agent khác
- Không.

## Còn dở / lỗi đã biết
- `HomeController` và `Views/Home/*` của template vẫn còn (truy cập được qua `/Home`), chờ người dùng đồng ý xóa.

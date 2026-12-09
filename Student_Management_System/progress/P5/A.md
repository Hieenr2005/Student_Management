# P5 – Agent A

Trạng thái: Done

## Đã làm
- `Startup.cs`: OWIN Cookie (`ApplicationCookie`, `LoginPath = /Account/Login`, HttpOnly, hết hạn 8 giờ trượt).
- `Services/PasswordHasher.cs`: PBKDF2-SHA256, salt 16 byte, 10000 vòng; `Verify` so sánh thời gian hằng.
- `Services/AuthService.cs`: kiểm tra tài khoản, tạo `ClaimsIdentity` với `Name`, `Role`, `StudentId`.
- `Services/HoSoService.cs`: xem hồ sơ, chỉ cập nhật `SoDT`, `Email`.
- `AccountController`, `HoSoController`, `AdminLopSinhVienController` gọi Service thật, có `[Authorize(Roles = ...)]`.
- `Global.asax.cs`: `AntiForgeryConfig.UniqueClaimTypeIdentifier = ClaimTypes.Name`.
- `RouteConfig`: trả `action` mặc định về `Index`, thêm route riêng `/` → `Account/Login` (đổi `action` mặc định thành `Login` ở P3 làm `/AdminSinhVien` bị 404).
- Thêm BOM UTF-8 cho mọi `.cshtml` (thiếu BOM thì ASP.NET đọc sai tiếng Việt).

## Quyết định và giả định
- Đăng nhập ở trang Admin bằng tài khoản Sinh viên (hoặc ngược lại) → 401 → về trang Đăng nhập → tự chuyển về trang chủ đúng vai trò.
- `ReturnUrl` chỉ dùng khi `Url.IsLocalUrl` (chống open redirect).

## Cho agent khác
- `Startup.AuthenticationType` dùng khi `SignOut`.

## Cần từ agent khác
- Không.

## Còn dở / lỗi đã biết
- `CurrentUser` vẫn còn giá trị mặc định `2210001` (bỏ ở P6).

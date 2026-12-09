# P5 – Agent B

Trạng thái: Done

## Đã làm
- `Services/SinhVienService.cs`: `Search`, `GetForm`, `Create`, `Update`, `Delete`.
- `Create` tạo `SinhVien` rồi `TaiKhoan` trong cùng một transaction (hai lần `SaveChanges`, vì entity `TaiKhoan` không có navigation tới `SinhVien` nên EF không tự sắp thứ tự INSERT); mật khẩu qua `PasswordHasher.Hash` của A.
- `AdminSinhVienController` gọi Service thật, `[Authorize(Roles = "Admin")]`.

## Quyết định và giả định
- Lỗi trùng mã/tài khoản hiển thị trong `ValidationSummary` của form Thêm.
- Xóa dựa vào `ON DELETE CASCADE` của CSDL (đã kiểm: tài khoản bị xóa theo, phiên cũ của sinh viên bị đăng xuất).

## Cho agent khác
- Không.

## Cần từ agent khác
- Không. (Không phải dùng `// TODO-HASH`.)

## Còn dở / lỗi đã biết
- Không.

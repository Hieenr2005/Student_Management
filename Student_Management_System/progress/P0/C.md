# P0 – Agent C

Trạng thái: Done

## Đã làm
- 5 entity trong `Models/`: `GiangVien`, `SinhVien`, `LopHocPhan`, `DangKyHocPhan`, `TaiKhoan`.
- `Data/AppDbContext.cs`: map bằng Fluent API vào bảng có sẵn, tắt initializer, khóa ghép `(StudentId, ClassId)`, xóa sinh viên thì cascade đăng ký.
- `Services/ServiceResult.cs`: `Ok(message)`, `Fail(message)`, thuộc tính `Success`, `Message`.
- `Services/CurrentUser.cs`: `CurrentUser.StudentId()` đọc claim `StudentId`.
- `Mock/MockData.cs` (rỗng, điền ở P3).

## Quyết định và giả định
- Chưa đăng nhập thì `CurrentUser.StudentId()` trả về `2210001` (sinh viên đầu tiên trong seed) thay cho `1`, vì seed không có sinh viên mã 1.
- Entity không có navigation ngược (collection) để mô hình đơn giản; truy vấn dùng `Join`/`Count` trong Service.
- Hằng `TaiKhoan.RoleAdmin`, `TaiKhoan.RoleSinhVien` dùng cho `[Authorize(Roles = ...)]` và claim.

## Cho agent khác
- `ServiceResult` cho mọi thao tác thêm/sửa/xóa/đăng ký.
- `CurrentUser.StudentId()` thay cho việc đọc `StudentId` từ form hoặc query string.

## Cần từ agent khác
- Không.

## Còn dở / lỗi đã biết
- Giá trị mặc định `2210001` của `CurrentUser` bỏ ở P6 (`// TODO-P6`).

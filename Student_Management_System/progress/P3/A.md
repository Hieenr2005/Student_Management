# P3 – Agent A

Trạng thái: Done

## Đã làm
- `ViewModels/LoginViewModel.cs`, `HoSoViewModel.cs`, `LopSinhVienViewModel.cs`.
- View `Account/Login`, `HoSo/Index`, `HoSo/Edit`, `AdminLopSinhVien/Index`.
- `AccountController`, `HoSoController`, `AdminLopSinhVienController` dùng `MockData`, đánh dấu `// TODO-BACKEND`.
- Route mặc định đổi sang `Account/Login`.

## Quyết định và giả định
- `HoSo/Edit` POST dùng `[Bind(Include = "SoDT,Email")]` để chỉ nhận hai trường được sửa.
- Tạm thời đăng nhập bằng tên `admin` vào trang Admin, tên khác vào trang Sinh viên (chưa có cookie).

## Cho agent khác
- `LoginViewModel { Username, Password, ReturnUrl }`, `HoSoViewModel`, `LopSinhVienViewModel { ClassId, TenMon, TenGV, SiSoToiDa, SoDaDangKy, SinhViens }`.

## Cần từ agent khác
- Không.

## Còn dở / lỗi đã biết
- Chưa có xác thực, `[Authorize]` (P5).

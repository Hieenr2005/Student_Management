# P0 – Agent A

Trạng thái: Done

## Đã làm
- Dùng project MVC có sẵn; cài `EntityFramework` 6.5.2, `Microsoft.Owin` / `.Host.SystemWeb` / `.Security` / `.Security.Cookies` 4.2.3, `Owin` 1.0 (`packages.config`, reference trong `.csproj`, binding redirect và mục `entityFramework` trong `Web.config`).
- Chuỗi kết nối `AppDbContext` trong `Web.config`: `.\SQL2022`, CSDL `QuanLySinhVien`, Integrated Security.
- `Views/Shared/_Layout.cshtml` (khung chung, section `menu`, nút Đăng xuất dạng POST), `_LayoutAdmin.cshtml`, `_LayoutSinhVien.cshtml` (menu theo vai trò), `_Alert.cshtml` (TempData `Success`/`Error`), `Content/Site.css`.
- File rỗng: 6 Controller (`Account`, `AdminSinhVien`, `AdminLopHocPhan`, `AdminLopSinhVien`, `HoSo`, `DangKy`), 6 Service (`AuthService`, `PasswordHasher`, `HoSoService`, `SinhVienService`, `LopHocPhanService`, `DangKyService`), thư mục View tương ứng.

## Quyết định và giả định
- ViewModel tạo ở P3 cùng View, vì đặc tả màn hình (P2) mới quyết định trường nào cần.
- Menu Admin: Sinh viên, Lớp học phần. Menu Sinh viên: Lớp đang mở, Lớp đã đăng ký, Hồ sơ.

## Cho agent khác
- View khai báo `Layout = "~/Views/Shared/_LayoutAdmin.cshtml";` hoặc `_LayoutSinhVien.cshtml`; script riêng đặt trong `@section scripts`.

## Cần từ agent khác
- Không.

## Còn dở / lỗi đã biết
- `HomeController` và `Views/Home/*` của template vẫn còn (chỉ xóa khi người dùng đồng ý).

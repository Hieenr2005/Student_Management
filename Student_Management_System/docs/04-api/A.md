# API – Agent A

Mọi POST có `[ValidateAntiForgeryToken]`; kết quả thao tác trả qua `TempData["Success"]` / `TempData["Error"]` rồi Redirect (PRG). Truy cập không đúng vai trò → 401 → cookie middleware chuyển về `/Account/Login?ReturnUrl=...`.

| Method | URL | Action | Vai trò | Input | Output | Lỗi |
| --- | --- | --- | --- | --- | --- | --- |
| GET | `/`, `/Account/Login` | `AccountController.Login(string returnUrl)` | Ẩn danh | `returnUrl` (query) | View `Login` với `LoginViewModel`; đã đăng nhập → Redirect trang chủ theo vai trò | — |
| POST | `/Account/Login` | `AccountController.Login(LoginViewModel)` | Ẩn danh | `Username`, `Password`, `ReturnUrl` | Tạo cookie (claims `Name`, `Role`, `StudentId`) → Redirect `ReturnUrl` (nếu là URL nội bộ) hoặc `/AdminSinhVien` (Admin) / `/DangKy` (SinhVien) | ModelState lỗi → View `Login`; sai tài khoản → "Tên đăng nhập hoặc mật khẩu không đúng." |
| POST | `/Account/Logout` | `AccountController.Logout()` | Đã đăng nhập | — | Xóa cookie → Redirect `/Account/Login`, Success "Bạn đã đăng xuất." | — |
| GET | `/AdminLopSinhVien/Index/{id}` | `AdminLopSinhVienController.Index(int id)` | Admin | `id` = mã lớp | View `Index` với `LopSinhVienViewModel` | Lớp không tồn tại → Redirect `/AdminLopHocPhan`, Error "Không tìm thấy lớp học phần." |
| GET | `/HoSo` | `HoSoController.Index()` | SinhVien | `StudentId` từ claim | View `Index` với `HoSoViewModel` | Không còn sinh viên → đăng xuất, Redirect `/Account/Login`, Error "Tài khoản không còn tồn tại." |
| GET | `/HoSo/Edit` | `HoSoController.Edit()` | SinhVien | `StudentId` từ claim | View `Edit` với `HoSoViewModel` | Như `/HoSo` |
| POST | `/HoSo/Edit` | `HoSoController.Edit(HoSoViewModel)`, chỉ bind `SoDT`, `Email` | SinhVien | `SoDT`, `Email`; `StudentId` từ claim | Redirect `/HoSo`, Success "Cập nhật hồ sơ thành công." | ModelState lỗi → View `Edit`; không còn sinh viên → như `/HoSo` |

## Service

| Method | Mô tả |
| --- | --- |
| `AuthService.Login(string username, string password)` → `ClaimsIdentity` hoặc `null` | Tìm `TaiKhoan`, `PasswordHasher.Verify`, tạo identity kiểu `ApplicationCookie`. |
| `PasswordHasher.Hash(string password)` → `string` | PBKDF2-SHA256, 10000 vòng, salt 16 byte: `"<vòng>.<salt>.<hash>"` (base64). |
| `PasswordHasher.Verify(string password, string stored)` → `bool` | So sánh thời gian hằng. |
| `HoSoService.GetHoSo(int studentId)` → `HoSoViewModel` hoặc `null` | |
| `HoSoService.UpdateLienHe(int studentId, string soDT, string email)` → `ServiceResult` | Chỉ cập nhật `SoDT`, `Email`. |
| `LopHocPhanService.GetLopSinhVien(int classId)` → `LopSinhVienViewModel` hoặc `null` | Do C viết; A gọi từ `AdminLopSinhVienController`. |

# API – Agent B

Mọi action dưới đây có `[Authorize(Roles = "Admin")]`. POST có `[ValidateAntiForgeryToken]` và theo PRG.

| Method | URL | Action | Vai trò | Input | Output | Lỗi |
| --- | --- | --- | --- | --- | --- | --- |
| GET | `/AdminSinhVien?keyword=` | `AdminSinhVienController.Index(string keyword)` | Admin | `keyword` (query, tùy chọn) | View `Index` với `SinhVienListViewModel` | — |
| GET | `/AdminSinhVien/Create` | `AdminSinhVienController.Create()` | Admin | — | View `Create` với `SinhVienCreateViewModel` rỗng | — |
| POST | `/AdminSinhVien/Create` | `AdminSinhVienController.Create(SinhVienCreateViewModel)` | Admin | `StudentId`, `TenSV`, `Khoa`, `Gender`, `SoDT`, `Email`, `MatKhau` | Redirect `/AdminSinhVien`, Success "Đã thêm sinh viên <mã> – <họ tên>." | ModelState lỗi → View `Create`; trùng mã → "Mã sinh viên đã tồn tại."; trùng tài khoản → "Tên đăng nhập <mã> đã tồn tại."; lỗi ghi → "Không thể thêm sinh viên, vui lòng thử lại." (đều hiển thị lại form) |
| GET | `/AdminSinhVien/Edit/{id}` | `AdminSinhVienController.Edit(int id)` | Admin | `id` = mã SV | View `Edit` với `SinhVienFormViewModel` | Không tồn tại → Redirect `/AdminSinhVien`, Error "Không tìm thấy sinh viên." |
| POST | `/AdminSinhVien/Edit/{id}` | `AdminSinhVienController.Edit(int id, SinhVienFormViewModel)` | Admin | `id` (route) + `TenSV`, `Khoa`, `Gender`, `SoDT`, `Email` | Redirect `/AdminSinhVien`, Success "Đã cập nhật sinh viên <mã>." | ModelState lỗi → View `Edit`; không tồn tại → Redirect, Error "Không tìm thấy sinh viên." |
| POST | `/AdminSinhVien/Delete/{id}` | `AdminSinhVienController.Delete(int id)` | Admin | `id` = mã SV | Redirect `/AdminSinhVien`, Success "Đã xóa sinh viên <mã>." | Không tồn tại → Error "Không tìm thấy sinh viên." |

## Service

| Method | Mô tả |
| --- | --- |
| `SinhVienService.Search(string keyword)` → `SinhVienListViewModel` | Lọc theo mã, họ tên, khoa; sắp theo mã. |
| `SinhVienService.GetForm(int id)` → `SinhVienFormViewModel` hoặc `null` | |
| `SinhVienService.Create(SinhVienCreateViewModel)` → `ServiceResult` | Tạo `SinhVien` + `TaiKhoan` (mật khẩu qua `PasswordHasher.Hash`) trong một transaction. |
| `SinhVienService.Update(int id, SinhVienFormViewModel)` → `ServiceResult` | Không đổi mã SV. |
| `SinhVienService.Delete(int id)` → `ServiceResult` | CSDL cascade `TaiKhoan`, `DangKyHocPhan`. |

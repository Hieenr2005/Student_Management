# API – Agent C

POST có `[ValidateAntiForgeryToken]` và theo PRG. `StudentId` luôn lấy qua `CurrentUser.StudentId()`, không nhận từ form/query.

| Method | URL | Action | Vai trò | Input | Output | Lỗi |
| --- | --- | --- | --- | --- | --- | --- |
| GET | `/AdminLopHocPhan` | `AdminLopHocPhanController.Index()` | Admin | — | View `Index` với `List<LopHocPhanItem>` | — |
| GET | `/DangKy` | `DangKyController.Index()` | SinhVien | `StudentId` từ claim | View `Index` với `List<LopHocPhanItem>` (có `DaDangKy`) | — |
| POST | `/DangKy/Register` | `DangKyController.Register(int classId)` | SinhVien | `classId` (form) | Redirect `/DangKy`, Success "Đăng ký lớp <tên môn> thành công." | Error: "Không tìm thấy lớp học phần.", "Bạn đã đăng ký lớp này rồi.", "Lớp <tên môn> đã đầy.", "Hệ thống đang bận, vui lòng thử lại." |
| GET | `/DangKy/DaDangKy` | `DangKyController.DaDangKy()` | SinhVien | `StudentId` từ claim | View `DaDangKy` với `LopDaDangKyViewModel` | — |
| POST | `/DangKy/Cancel` | `DangKyController.Cancel(int classId)` | SinhVien | `classId` (form) | Redirect `/DangKy/DaDangKy`, Success "Đã hủy đăng ký lớp <tên môn>." | Error "Bạn chưa đăng ký lớp này." |

## Service

| Method | Mô tả |
| --- | --- |
| `LopHocPhanService.GetAll()` → `List<LopHocPhanItem>` | Kèm tên GV và số đã đăng ký; sắp theo mã lớp. |
| `LopHocPhanService.GetLopSinhVien(int classId)` → `LopSinhVienViewModel` hoặc `null` | Dùng cho UC09 (A). |
| `DangKyService.GetLopDangMo(int studentId)` → `List<LopHocPhanItem>` | Như `GetAll`, đánh dấu `DaDangKy`. |
| `DangKyService.GetLopDaDangKy(int studentId)` → `LopDaDangKyViewModel` | |
| `DangKyService.Register(int studentId, int classId)` → `ServiceResult` | Transaction `Serializable`: kiểm tra lớp, trùng, sĩ số rồi INSERT. |
| `DangKyService.Cancel(int studentId, int classId)` → `ServiceResult` | Xóa đúng dòng của sinh viên. |

# P5 – Agent C

Trạng thái: Done

## Đã làm
- `Services/LopHocPhanService.cs`: `GetAll(studentId?)` (kèm số đã đăng ký, đánh dấu đã đăng ký), `GetLopSinhVien(classId)` cho UC09.
- `Services/DangKyService.cs`: `GetLopDangMo`, `GetLopDaDangKy`, `Register` (transaction `Serializable`: kiểm tra lớp, sinh viên, trùng, sĩ số rồi INSERT), `Cancel`.
- `AdminLopHocPhanController`, `DangKyController` gọi Service thật, có `[Authorize(Roles = ...)]`.

## Quyết định và giả định
- Lỗi deadlock/xung đột khi tranh chỗ (`DbUpdateException`, `EntityException`) → "Hệ thống đang bận, vui lòng thử lại."
- `Register` kiểm tra thêm sinh viên còn tồn tại (bị Admin xóa giữa chừng) để không báo nhầm thành lỗi hệ thống.

## Cho agent khác
- Không.

## Cần từ agent khác
- Không.

## Còn dở / lỗi đã biết
- Không. Đã thử 8 sinh viên cùng đăng ký chỗ cuối lớp 106: đúng 1 thành công, sĩ số dừng ở 3/3.

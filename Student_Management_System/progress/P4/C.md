# P4 – Agent C

Trạng thái: Done

## Đã làm
- `docs/04-api/C.md`: bảng action AdminLopHocPhan, DangKy và chữ ký `LopHocPhanService`, `DangKyService`.

## Quyết định và giả định
- Truy vấn của UC09 đặt trong `LopHocPhanService.GetLopSinhVien` để dùng chung cách tính sĩ số.

## Cho agent khác
- A: gọi `LopHocPhanService.GetLopSinhVien(classId)` trong `AdminLopSinhVienController`.

## Cần từ agent khác
- Không.

## Còn dở / lỗi đã biết
- Không.

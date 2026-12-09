# P3 – Agent C

Trạng thái: Done

## Đã làm
- `ViewModels/LopHocPhanViewModels.cs`: `LopHocPhanItem` (dùng chung cho Admin và Sinh viên, có `DaDay`), `LopDaDangKyViewModel`, `LopDaDangKyItem`.
- View `AdminLopHocPhan/Index`, `DangKy/Index`, `DangKy/DaDangKy`.
- `AdminLopHocPhanController`, `DangKyController` dùng `MockData`, đánh dấu `// TODO-BACKEND`.
- `Mock/MockData.cs`: dữ liệu giả cho mọi màn hình.

## Quyết định và giả định
- Form Đăng ký/Hủy chỉ gửi `classId`.

## Cho agent khác
- `LopHocPhanItem` cho A nếu cần hiển thị lớp.

## Cần từ agent khác
- Không.

## Còn dở / lỗi đã biết
- Đăng ký/hủy chưa ghi CSDL (P5).

# P0 – Agent B

Trạng thái: Done

## Đã làm
- `Database/01_schema.sql`: 5 bảng đúng script người dùng cung cấp.
- `Database/02_seed.sql`: 1 admin, 3 giảng viên, 6 lớp (lớp 106 sĩ số 3, đã có 2 sinh viên – còn 1 chỗ), 20 sinh viên kèm tài khoản, 9 lượt đăng ký. Mật khẩu đã băm PBKDF2 cùng định dạng với `PasswordHasher`.
- Tạo CSDL `QuanLySinhVien` trên `.\SQL2022` và chạy thử cả 2 script thành công.
- Sửa lệnh `sqlcmd` trong `CONTRIBUTE.md` sang `.\SQL2022`, thêm `-f 65001`.

## Quyết định và giả định
- Mã sinh viên dạng `2210001`…`2210020`; tên đăng nhập của sinh viên chính là mã sinh viên.
- Tài khoản mẫu: `admin` / `admin123`; sinh viên `<mã SV>` / `123456`.
- Định dạng mật khẩu lưu: `<số vòng lặp>.<salt base64>.<hash base64>` (PBKDF2-SHA256, 10000 vòng, salt 16 byte, hash 32 byte).

## Cho agent khác
- A: `PasswordHasher.Verify` phải đọc đúng định dạng trên để đăng nhập được bằng tài khoản seed.

## Cần từ agent khác
- Không.

## Còn dở / lỗi đã biết
- Không.

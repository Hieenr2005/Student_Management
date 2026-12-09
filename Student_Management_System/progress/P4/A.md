# P4 – Agent A

Trạng thái: Done

## Đã làm
- `docs/04-api/A.md`: bảng action Account, AdminLopSinhVien, HoSo và chữ ký `AuthService`, `PasswordHasher`, `HoSoService`.

## Quyết định và giả định
- `AuthService.Login` trả về `ClaimsIdentity` để Controller chỉ việc gọi `SignIn`.
- `ReturnUrl` chỉ được dùng khi là URL nội bộ (`Url.IsLocalUrl`).

## Cho agent khác
- B: dùng `PasswordHasher.Hash(string)` khi tạo tài khoản.

## Cần từ agent khác
- C: `LopHocPhanService.GetLopSinhVien(int classId)` (cần cho UC09 ở P5).

## Còn dở / lỗi đã biết
- Không.

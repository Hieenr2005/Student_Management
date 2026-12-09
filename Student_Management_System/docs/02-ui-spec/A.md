# Đặc tả giao diện – Agent A

## Quy ước layout chung

- `_Layout.cshtml`: thanh menu xanh (Bootstrap `navbar bg-primary`) có tên hệ thống "Quản lý Sinh viên"; khi đã đăng nhập, góc phải hiện tên đăng nhập và nút "Đăng xuất". Ngay dưới menu là `_Alert`, rồi tới nội dung trang.
- `_LayoutAdmin.cshtml`: menu "Sinh viên" (`/AdminSinhVien`), "Lớp học phần" (`/AdminLopHocPhan`).
- `_LayoutSinhVien.cshtml`: menu "Lớp đang mở" (`/DangKy`), "Lớp đã đăng ký" (`/DangKy/DaDangKy`), "Hồ sơ" (`/HoSo`).
- `_Alert.cshtml`: hộp xanh lá cho `TempData["Success"]`, hộp đỏ cho `TempData["Error"]`, có nút đóng.
- Mỗi trang có tiêu đề `<h2>`; bảng dùng `table table-striped table-hover`; nút chính `btn-primary`, nút xóa/hủy `btn-outline-danger`.
- Lỗi nhập liệu hiển thị ngay dưới từng ô (`text-danger`), lỗi chung ở `ValidationSummary` đầu form.
- `/` chuyển tới trang Đăng nhập.

## Đăng nhập

- **URL:** `GET /Account/Login?returnUrl=...`, gửi form `POST /Account/Login`.
- **UC:** UC01.
- **Layout:** `_Layout` (không có menu vai trò).
- **Thành phần:** khung giữa trang; ô "Tên đăng nhập", ô "Mật khẩu" (kiểu password), trường ẩn `ReturnUrl`, nút "Đăng nhập".
- **Hành động:** bấm "Đăng nhập" → đúng thì chuyển trang theo vai trò, sai thì ở lại và giữ tên đăng nhập.
- **Thông báo:** "Vui lòng nhập tên đăng nhập.", "Vui lòng nhập mật khẩu.", "Tên đăng nhập hoặc mật khẩu không đúng.", "Bạn đã đăng xuất." (sau UC02).

## Đăng xuất

- **URL:** `POST /Account/Logout` (form trong thanh menu, có anti-forgery token).
- **UC:** UC02.
- **Hành động:** bấm "Đăng xuất" → về trang Đăng nhập.
- **Thông báo:** "Bạn đã đăng xuất."

## Sinh viên của lớp

- **URL:** `GET /AdminLopSinhVien/Index/{classId}`.
- **UC:** UC09.
- **Layout:** `_LayoutAdmin`.
- **Thành phần:** tiêu đề "Sinh viên lớp <mã lớp> – <tên môn>"; dòng thông tin: giảng viên, sĩ số "<đã đăng ký>/<tối đa>"; bảng: STT, Mã SV, Họ tên, Khoa, Email, Ngày đăng ký (dd/MM/yyyy HH:mm); nút "Quay lại danh sách lớp".
- **Hành động:** "Quay lại danh sách lớp" → `/AdminLopHocPhan`.
- **Thông báo:** "Lớp chưa có sinh viên đăng ký." (bảng trống); "Không tìm thấy lớp học phần." (về danh sách lớp).

## Hồ sơ

- **URL:** `GET /HoSo`.
- **UC:** UC10.
- **Layout:** `_LayoutSinhVien`.
- **Thành phần:** bảng thông tin 2 cột: Mã sinh viên, Họ tên, Khoa, Giới tính, Số điện thoại, Email (trống thì hiện "—"); nút "Sửa".
- **Hành động:** "Sửa" → `/HoSo/Edit`.
- **Thông báo:** "Cập nhật hồ sơ thành công." (sau UC11); "Tài khoản không còn tồn tại." (về trang Đăng nhập).

## Sửa hồ sơ

- **URL:** `GET /HoSo/Edit`, gửi form `POST /HoSo/Edit`.
- **UC:** UC11.
- **Layout:** `_LayoutSinhVien`.
- **Thành phần:** Mã SV, Họ tên, Khoa, Giới tính ở dạng chỉ đọc; ô "Số điện thoại", ô "Email"; nút "Lưu", nút "Hủy".
- **Hành động:** "Lưu" → hợp lệ thì về `/HoSo`; "Hủy" → về `/HoSo` không lưu.
- **Thông báo:** "Số điện thoại chỉ gồm 9–15 chữ số.", "Email không đúng định dạng.", "Email tối đa 100 ký tự.", "Cập nhật hồ sơ thành công."

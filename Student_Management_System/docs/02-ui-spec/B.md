# Đặc tả giao diện – Agent B

Mọi màn hình dùng `_LayoutAdmin`.

## Danh sách sinh viên

- **URL:** `GET /AdminSinhVien?keyword=...`.
- **UC:** UC03, UC04, UC07.
- **Thành phần:**
  - Tiêu đề "Danh sách sinh viên", nút "Thêm sinh viên".
  - Form tìm kiếm (GET): ô "Nhập mã SV, họ tên hoặc khoa", nút "Tìm", nút "Xóa lọc" (chỉ hiện khi đang lọc).
  - Bảng: Mã SV, Họ tên, Khoa, Giới tính, Số điện thoại, Email, Thao tác ("Sửa", "Xóa").
  - Dòng tổng: "Tổng: <n> sinh viên".
- **Hành động:**
  - "Tìm" → tải lại trang với `keyword`.
  - "Sửa" → `/AdminSinhVien/Edit/{id}`.
  - "Xóa" → hộp xác nhận của trình duyệt → `POST /AdminSinhVien/Delete/{id}`.
- **Thông báo:** "Chưa có sinh viên nào.", "Không tìm thấy sinh viên phù hợp.", "Đã thêm sinh viên <mã> – <họ tên>.", "Đã cập nhật sinh viên <mã>.", "Đã xóa sinh viên <mã>.", "Không tìm thấy sinh viên."; xác nhận xóa: "Xóa sinh viên <mã> – <họ tên>? Tài khoản và các lớp đã đăng ký của sinh viên cũng bị xóa."

## Thêm sinh viên

- **URL:** `GET /AdminSinhVien/Create`, gửi form `POST /AdminSinhVien/Create`.
- **UC:** UC05.
- **Thành phần:** ô Mã sinh viên*, Họ tên*, Khoa, Giới tính (chọn: Nam / Nữ / để trống), Số điện thoại, Email, Mật khẩu ban đầu* (kiểu password); ghi chú "Tên đăng nhập của sinh viên là mã sinh viên."; nút "Lưu", "Hủy".
- **Hành động:** "Lưu" → hợp lệ thì về danh sách; "Hủy" → về danh sách.
- **Thông báo:** "Vui lòng nhập mã sinh viên.", "Mã sinh viên phải là số nguyên dương.", "Vui lòng nhập họ tên.", "Họ tên tối đa 100 ký tự.", "Khoa tối đa 10 ký tự.", "Số điện thoại chỉ gồm 9–15 chữ số.", "Email không đúng định dạng.", "Vui lòng nhập mật khẩu.", "Mật khẩu tối thiểu 6 ký tự.", "Mã sinh viên đã tồn tại.", "Tên đăng nhập <mã> đã tồn tại.", "Không thể thêm sinh viên, vui lòng thử lại."

## Sửa sinh viên

- **URL:** `GET /AdminSinhVien/Edit/{id}`, gửi form `POST /AdminSinhVien/Edit/{id}`.
- **UC:** UC06.
- **Thành phần:** như Thêm sinh viên nhưng Mã sinh viên chỉ đọc, không có ô mật khẩu.
- **Hành động:** "Lưu" → hợp lệ thì về danh sách; "Hủy" → về danh sách.
- **Thông báo:** như Thêm sinh viên (trừ phần mật khẩu, trùng mã); "Không tìm thấy sinh viên."; "Đã cập nhật sinh viên <mã>."

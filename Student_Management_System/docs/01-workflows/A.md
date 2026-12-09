# Workflow – Agent A

## UC01 Đăng nhập

**Tác nhân:** Admin, Sinh viên.

**Luồng chính**
1. Người dùng mở trang Đăng nhập.
2. Nhập tên đăng nhập và mật khẩu, bấm "Đăng nhập".
3. Hệ thống tìm tài khoản theo tên đăng nhập và so mật khẩu với chuỗi băm PBKDF2.
4. Hệ thống tạo cookie đăng nhập với claim `Name` (tên đăng nhập), `Role` (`Admin`/`SinhVien`) và `StudentId` (chỉ với sinh viên).
5. Admin được chuyển tới Danh sách sinh viên; sinh viên được chuyển tới Lớp đang mở. Nếu trước đó người dùng bị chuyển tới trang đăng nhập từ một trang khác trong hệ thống thì quay lại trang đó.

**Luồng ngoại lệ**
- 2a. Bỏ trống tên đăng nhập hoặc mật khẩu: báo "Vui lòng nhập tên đăng nhập." / "Vui lòng nhập mật khẩu.", ở lại trang.
- 3a. Không có tài khoản hoặc sai mật khẩu: báo chung "Tên đăng nhập hoặc mật khẩu không đúng." (không tiết lộ sai phần nào).
- 1a. Người dùng đã đăng nhập mở lại trang Đăng nhập: chuyển thẳng tới trang chủ theo vai trò.

## UC02 Đăng xuất

**Tác nhân:** Admin, Sinh viên.

**Luồng chính**
1. Người dùng bấm "Đăng xuất" trên thanh menu (gửi POST).
2. Hệ thống xóa cookie đăng nhập.
3. Chuyển về trang Đăng nhập, báo "Bạn đã đăng xuất."

**Luồng ngoại lệ**
- 1a. Truy cập trang cần đăng nhập sau khi đã đăng xuất: chuyển về trang Đăng nhập.

## UC09 Xem sinh viên của một lớp

**Tác nhân:** Admin.

**Luồng chính**
1. Ở Danh sách lớp học phần (UC08), Admin bấm "Xem sinh viên" của một lớp.
2. Hệ thống hiển thị thông tin lớp (mã lớp, tên môn, giảng viên, sĩ số đã đăng ký / tối đa).
3. Hệ thống liệt kê sinh viên đã đăng ký lớp: mã SV, họ tên, khoa, email, ngày đăng ký; sắp theo mã SV.

**Luồng ngoại lệ**
- 1a. Mã lớp không tồn tại: quay lại Danh sách lớp học phần, báo "Không tìm thấy lớp học phần."
- 3a. Lớp chưa có ai đăng ký: hiển thị "Lớp chưa có sinh viên đăng ký."
- 1b. Người không phải Admin truy cập: chuyển về trang Đăng nhập.

## UC10 Xem hồ sơ

**Tác nhân:** Sinh viên.

**Luồng chính**
1. Sinh viên bấm "Hồ sơ" trên menu.
2. Hệ thống lấy `StudentId` từ claim và hiển thị: mã SV, họ tên, khoa, giới tính, số điện thoại, email.

**Luồng ngoại lệ**
- 2a. Không còn sinh viên với `StudentId` này (Admin đã xóa trong lúc đăng nhập): đăng xuất, quay về trang Đăng nhập, báo "Tài khoản không còn tồn tại."

## UC11 Sửa hồ sơ

**Tác nhân:** Sinh viên.

**Luồng chính**
1. Ở trang Hồ sơ, sinh viên bấm "Sửa".
2. Hệ thống hiển thị form: chỉ `SoDT` và `Email` được sửa, các trường khác chỉ đọc.
3. Sinh viên sửa và bấm "Lưu".
4. Hệ thống kiểm tra dữ liệu, cập nhật đúng hai cột `SoDT`, `Email` của sinh viên có `StudentId` lấy từ claim.
5. Quay lại trang Hồ sơ, báo "Cập nhật hồ sơ thành công."

**Luồng ngoại lệ**
- 4a. Số điện thoại không phải 9–15 chữ số: báo "Số điện thoại chỉ gồm 9–15 chữ số.", giữ nguyên dữ liệu đã nhập.
- 4b. Email sai định dạng hoặc dài quá 100 ký tự: báo lỗi tương ứng.
- 4c. Form có gửi kèm `StudentId` hay họ tên: bị bỏ qua, chỉ cập nhật `SoDT`, `Email` của chính sinh viên đang đăng nhập.
- 4d. Không còn sinh viên: như UC10 – 2a.

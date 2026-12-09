# Workflow – Agent B

Mọi UC dưới đây chỉ dành cho Admin; người khác truy cập thì bị chuyển về trang Đăng nhập.

## UC03 Danh sách sinh viên

**Tác nhân:** Admin.

**Luồng chính**
1. Admin bấm "Sinh viên" trên menu (hoặc vừa đăng nhập).
2. Hệ thống hiển thị bảng sinh viên sắp theo mã SV: mã SV, họ tên, khoa, giới tính, số điện thoại, email, cùng nút "Sửa", "Xóa" mỗi dòng và nút "Thêm sinh viên".

**Luồng ngoại lệ**
- 2a. Chưa có sinh viên: hiển thị "Chưa có sinh viên nào."

## UC04 Tìm kiếm sinh viên

**Tác nhân:** Admin.

**Luồng chính**
1. Ở Danh sách sinh viên, Admin nhập từ khóa, bấm "Tìm".
2. Hệ thống lọc sinh viên có mã SV, họ tên hoặc khoa chứa từ khóa (không phân biệt hoa thường).
3. Hiển thị kết quả trong cùng bảng, ô tìm kiếm giữ từ khóa; nút "Xóa lọc" để về danh sách đầy đủ.

**Luồng ngoại lệ**
- 1a. Từ khóa rỗng hoặc chỉ có khoảng trắng: hiển thị toàn bộ danh sách.
- 2a. Không có kết quả: hiển thị "Không tìm thấy sinh viên phù hợp."

## UC05 Thêm sinh viên

**Tác nhân:** Admin.

**Luồng chính**
1. Admin bấm "Thêm sinh viên".
2. Nhập mã SV, họ tên, khoa, giới tính, số điện thoại, email và mật khẩu ban đầu; bấm "Lưu".
3. Hệ thống kiểm tra dữ liệu, rồi trong cùng một transaction: tạo `SinhVien` và `TaiKhoan` (tên đăng nhập = mã SV, vai trò `SinhVien`, mật khẩu đã băm).
4. Quay lại Danh sách sinh viên, báo "Đã thêm sinh viên <mã> – <họ tên>."

**Luồng ngoại lệ**
- 3a. Thiếu mã SV / họ tên / mật khẩu, mã SV không phải số dương, mật khẩu dưới 6 ký tự, số điện thoại không phải 9–15 chữ số, email sai định dạng, vượt độ dài cột: báo lỗi cạnh từng trường, giữ dữ liệu đã nhập.
- 3b. Mã SV đã tồn tại: báo "Mã sinh viên đã tồn tại."
- 3c. Tên đăng nhập (mã SV) đã có tài khoản: báo "Tên đăng nhập <mã> đã tồn tại."
- 3d. Lỗi khi ghi CSDL: rollback cả hai bảng, báo "Không thể thêm sinh viên, vui lòng thử lại."

## UC06 Sửa sinh viên

**Tác nhân:** Admin.

**Luồng chính**
1. Admin bấm "Sửa" ở một dòng.
2. Hệ thống hiển thị form với dữ liệu hiện tại; mã SV chỉ đọc.
3. Admin sửa họ tên, khoa, giới tính, số điện thoại, email; bấm "Lưu".
4. Hệ thống kiểm tra và cập nhật.
5. Quay lại Danh sách sinh viên, báo "Đã cập nhật sinh viên <mã>."

**Luồng ngoại lệ**
- 1a / 4a. Sinh viên không còn tồn tại: quay lại danh sách, báo "Không tìm thấy sinh viên."
- 4b. Dữ liệu không hợp lệ: như UC05 – 3a.

## UC07 Xóa sinh viên

**Tác nhân:** Admin.

**Luồng chính**
1. Admin bấm "Xóa" ở một dòng.
2. Trình duyệt hỏi xác nhận "Xóa sinh viên <mã> – <họ tên>? Tài khoản và các lớp đã đăng ký của sinh viên cũng bị xóa."
3. Admin đồng ý; hệ thống xóa sinh viên (CSDL tự xóa theo tài khoản và đăng ký học phần – `ON DELETE CASCADE`).
4. Quay lại danh sách, báo "Đã xóa sinh viên <mã>."

**Luồng ngoại lệ**
- 2a. Admin hủy xác nhận: không làm gì.
- 3a. Sinh viên không còn tồn tại: báo "Không tìm thấy sinh viên."

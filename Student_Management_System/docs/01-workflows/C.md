# Workflow – Agent C

Lược đồ CSDL không có cột trạng thái mở/đóng lớp, nên mọi lớp trong `LopHocPhan` đều được coi là "đang mở"; lớp hết chỗ vẫn hiển thị nhưng không đăng ký được.

## UC08 Danh sách lớp học phần (Admin)

**Tác nhân:** Admin.

**Luồng chính**
1. Admin bấm "Lớp học phần" trên menu.
2. Hệ thống hiển thị bảng lớp sắp theo mã lớp: mã lớp, tên môn, số tín chỉ, thời gian học, giảng viên, sĩ số (đã đăng ký / tối đa) và nút "Xem sinh viên" (UC09).

**Luồng ngoại lệ**
- 2a. Chưa có lớp: hiển thị "Chưa có lớp học phần nào."
- 2b. Lớp chưa phân công giảng viên: cột giảng viên hiển thị "Chưa phân công".

## UC12 Xem lớp đang mở

**Tác nhân:** Sinh viên.

**Luồng chính**
1. Sinh viên bấm "Lớp đang mở" trên menu (hoặc vừa đăng nhập).
2. Hệ thống hiển thị các lớp: mã lớp, tên môn, số tín chỉ, thời gian học, giảng viên, sĩ số (đã đăng ký / tối đa).
3. Cột thao tác mỗi lớp: nút "Đăng ký" nếu còn chỗ và chưa đăng ký; nhãn "Đã đăng ký" nếu đã đăng ký; nhãn "Đã đầy" nếu hết chỗ.

**Luồng ngoại lệ**
- 2a. Chưa có lớp: hiển thị "Hiện chưa có lớp học phần nào."

## UC13 Đăng ký lớp

**Tác nhân:** Sinh viên.

**Luồng chính**
1. Ở Lớp đang mở, sinh viên bấm "Đăng ký" ở một lớp (gửi POST, chỉ kèm mã lớp).
2. Hệ thống lấy `StudentId` từ claim, mở transaction `Serializable`.
3. Kiểm tra lớp tồn tại, sinh viên chưa đăng ký lớp đó, số đã đăng ký < sĩ số tối đa.
4. Thêm dòng `DangKyHocPhan` (ngày đăng ký = thời điểm hiện tại), commit.
5. Quay lại Lớp đang mở, báo "Đăng ký lớp <tên môn> thành công."

**Luồng ngoại lệ**
- 3a. Lớp không tồn tại: báo "Không tìm thấy lớp học phần."
- 3b. Đã đăng ký lớp này: báo "Bạn đã đăng ký lớp này rồi."
- 3c. Lớp đã đủ sĩ số: báo "Lớp <tên môn> đã đầy."
- 4a. Hai sinh viên cùng tranh chỗ cuối, một giao dịch bị SQL Server hủy (deadlock): rollback, báo "Hệ thống đang bận, vui lòng thử lại." Không bao giờ vượt sĩ số.

## UC14 Hủy đăng ký lớp

**Tác nhân:** Sinh viên.

**Luồng chính**
1. Ở Lớp đã đăng ký, sinh viên bấm "Hủy đăng ký" ở một lớp.
2. Trình duyệt hỏi xác nhận "Hủy đăng ký lớp <tên môn>?".
3. Hệ thống xóa dòng `DangKyHocPhan` của đúng `StudentId` lấy từ claim và mã lớp.
4. Quay lại Lớp đã đăng ký, báo "Đã hủy đăng ký lớp <tên môn>."

**Luồng ngoại lệ**
- 2a. Sinh viên hủy xác nhận: không làm gì.
- 3a. Sinh viên chưa đăng ký lớp đó (hoặc sửa mã lớp trong request): báo "Bạn chưa đăng ký lớp này."

## UC15 Xem lớp đã đăng ký

**Tác nhân:** Sinh viên.

**Luồng chính**
1. Sinh viên bấm "Lớp đã đăng ký" trên menu.
2. Hệ thống hiển thị các lớp của sinh viên (theo `StudentId` từ claim): mã lớp, tên môn, số tín chỉ, thời gian học, giảng viên, ngày đăng ký, nút "Hủy đăng ký" (UC14).
3. Cuối bảng hiển thị tổng số tín chỉ.

**Luồng ngoại lệ**
- 2a. Chưa đăng ký lớp nào: hiển thị "Bạn chưa đăng ký lớp nào." kèm liên kết tới Lớp đang mở.

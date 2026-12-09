# Đặc tả giao diện – Agent C

## Danh sách lớp học phần (Admin)

- **URL:** `GET /AdminLopHocPhan`.
- **UC:** UC08.
- **Layout:** `_LayoutAdmin`.
- **Thành phần:** tiêu đề "Danh sách lớp học phần"; bảng: Mã lớp, Tên môn, Tín chỉ, Thời gian học, Giảng viên ("Chưa phân công" nếu trống), Sĩ số "<đã đăng ký>/<tối đa>" (đỏ khi đầy), nút "Xem sinh viên".
- **Hành động:** "Xem sinh viên" → `/AdminLopSinhVien/Index/{classId}` (UC09).
- **Thông báo:** "Chưa có lớp học phần nào."; "Không tìm thấy lớp học phần." (quay về từ UC09).

## Lớp đang mở

- **URL:** `GET /DangKy`.
- **UC:** UC12, UC13.
- **Layout:** `_LayoutSinhVien`.
- **Thành phần:** tiêu đề "Lớp học phần đang mở"; bảng: Mã lớp, Tên môn, Tín chỉ, Thời gian học, Giảng viên, Sĩ số "<đã đăng ký>/<tối đa>", Thao tác:
  - còn chỗ, chưa đăng ký: nút "Đăng ký" (form POST, chỉ gửi `classId`);
  - đã đăng ký: nhãn xanh "Đã đăng ký";
  - hết chỗ: nhãn xám "Đã đầy".
- **Hành động:** "Đăng ký" → `POST /DangKy/Register` → quay lại trang này.
- **Thông báo:** "Hiện chưa có lớp học phần nào.", "Đăng ký lớp <tên môn> thành công.", "Không tìm thấy lớp học phần.", "Bạn đã đăng ký lớp này rồi.", "Lớp <tên môn> đã đầy.", "Hệ thống đang bận, vui lòng thử lại."

## Lớp đã đăng ký

- **URL:** `GET /DangKy/DaDangKy`.
- **UC:** UC15, UC14.
- **Layout:** `_LayoutSinhVien`.
- **Thành phần:** tiêu đề "Lớp đã đăng ký"; bảng: Mã lớp, Tên môn, Tín chỉ, Thời gian học, Giảng viên, Ngày đăng ký (dd/MM/yyyy HH:mm), nút "Hủy đăng ký"; dòng cuối "Tổng số tín chỉ: <n>".
- **Hành động:** "Hủy đăng ký" → hộp xác nhận → `POST /DangKy/Cancel` (chỉ gửi `classId`) → quay lại trang này.
- **Thông báo:** "Bạn chưa đăng ký lớp nào." (kèm liên kết "Xem lớp đang mở"), xác nhận "Hủy đăng ký lớp <tên môn>?", "Đã hủy đăng ký lớp <tên môn>.", "Bạn chưa đăng ký lớp này."

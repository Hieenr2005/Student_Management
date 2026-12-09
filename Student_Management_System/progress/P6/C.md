# P6 – Agent C

Trạng thái: Done

## Đã làm
- Luồng sinh viên: đăng ký chỗ cuối lớp 106 (2/3 → 3/3), sinh viên khác đăng ký lớp đầy bị báo "đã đầy", hủy đăng ký trả lại chỗ (3/3 → 2/3), tổng tín chỉ đúng.
- Sửa request: gửi kèm `StudentId` khác khi đăng ký và sửa hồ sơ → bị bỏ qua; hủy lớp của người khác → "Bạn chưa đăng ký lớp này."; `classId` không tồn tại → "Không tìm thấy lớp học phần."; POST thiếu anti-forgery token bị từ chối.
- Tranh chỗ: 8 sinh viên cùng đăng ký chỗ cuối → 1 thành công, 1 bị deadlock nhận "Hệ thống đang bận, vui lòng thử lại.", 6 nhận "đã đầy"; sĩ số dừng ở 3.

## Quyết định và giả định
- Không.

## Cho agent khác
- Không.

## Cần từ agent khác
- Không.

## Còn dở / lỗi đã biết
- Không.

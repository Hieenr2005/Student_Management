# P1 – Agent B

Trạng thái: Done

## Đã làm
- `docs/01-workflows/B.md`: UC03 Danh sách, UC04 Tìm kiếm, UC05 Thêm, UC06 Sửa, UC07 Xóa sinh viên.

## Quyết định và giả định
- Tìm kiếm theo mã SV, họ tên hoặc khoa (chứa từ khóa).
- Khi thêm sinh viên, tên đăng nhập = mã SV; Admin nhập mật khẩu ban đầu (tối thiểu 6 ký tự).
- Mã SV không sửa được sau khi tạo.
- Xóa sinh viên dựa vào `ON DELETE CASCADE` của CSDL để xóa tài khoản và đăng ký học phần.

## Cho agent khác
- Không.

## Cần từ agent khác
- Không.

## Còn dở / lỗi đã biết
- Không.

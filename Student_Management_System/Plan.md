# Plan – Dự án Quản lý Sinh viên

Ba agent **A**, **B**, **C** cùng làm trên solution `Student_Management_System`. Mỗi agent đọc `AGENTS.md` và file này trước khi bắt đầu. Mọi đường dẫn tính từ thư mục project `Student_Management_System/`, nơi đặt file này; `progress/` cũng nằm trong thư mục project.

## Phân chia

Mỗi agent giữ trọn một nhóm use case qua mọi phase.

| Agent | Use case | Controller / Service |
| --- | --- | --- |
| A | UC01 Đăng nhập, UC02 Đăng xuất, UC09 Sinh viên của một lớp, UC10 Xem hồ sơ, UC11 Sửa hồ sơ | `AccountController`, `AdminLopSinhVienController`, `HoSoController` · `AuthService`, `PasswordHasher`, `HoSoService` |
| B | UC03 Danh sách sinh viên, UC04 Tìm kiếm, UC05 Thêm, UC06 Sửa, UC07 Xóa | `AdminSinhVienController` · `SinhVienService` |
| C | UC08 Danh sách lớp (Admin), UC12 Lớp đang mở, UC13 Đăng ký, UC14 Hủy đăng ký, UC15 Lớp đã đăng ký | `AdminLopHocPhanController`, `DangKyController` · `LopHocPhanService`, `DangKyService` |

Mỗi agent chỉ sửa file thuộc phần mình. File dùng chung chỉ người tạo ra nó được sửa; agent khác cần sửa thì ghi yêu cầu vào mục "Cần từ agent khác" trong file tiến trình.

## Các phase

Trong một phase, 3 agent làm song song. Chỉ sang phase sau khi cả 3 file tiến trình của phase hiện tại có `Trạng thái: Done`. Không cần chờ người dùng duyệt giữa các phase.

| Phase | A | B | C | Đầu ra |
| --- | --- | --- | --- | --- |
| P0 Nền | Cài EF6 + OWIN vào project có sẵn; layout, `_Alert`, menu; tạo **file rỗng** cho mọi Controller, Service, ViewModel, thư mục View của cả nhóm | `Database/01_schema.sql`, `02_seed.sql` (1 admin, 3 giảng viên, 6 lớp có 1 lớp còn 1 chỗ, 20 sinh viên kèm tài khoản, vài lượt đăng ký) | Chờ A cài xong EF6, rồi làm 5 entity, `AppDbContext`, `Services/ServiceResult.cs`, `Services/CurrentUser.cs` (chưa đăng nhập thì `StudentId()` trả về 1), `Mock/MockData.cs` | Project build được, chạy được trên seed |
| P1 Workflow | Workflow UC của A | Workflow UC của B | Workflow UC của C | `docs/01-workflows/<Agent>.md` |
| P2 Đặc tả giao diện | Đặc tả màn hình của A, quy ước layout chung | Đặc tả màn hình của B | Đặc tả màn hình của C | `docs/02-ui-spec/<Agent>.md` |
| P3 Giao diện | View + ViewModel trên dữ liệu giả | Như A | Như A | Bấm qua được mọi màn hình |
| P4 API | Bảng action của A | Bảng action của B | Bảng action của C | `docs/04-api/<Agent>.md` |
| P5 Backend | OWIN Cookie, `PasswordHasher`, `[Authorize]`, backend UC của A | Backend UC của B; lưu mật khẩu qua `PasswordHasher.Hash()` của A, nếu A chưa xong thì tạm lưu chữ kèm `// TODO-HASH` | Backend UC của C; sĩ số + INSERT trong transaction `Serializable` | Hết `// TODO-BACKEND` |
| P6 Ghép và test | Bỏ giá trị mặc định của `CurrentUser`, xóa `Mock/`, thử đăng nhập 2 vai trò | Chạy lại script trên CSDL trống; thêm → đăng nhập → xóa sinh viên | Luồng sinh viên: đăng ký lớp gần đầy, lớp đầy, hủy; thử sửa `classId`/`StudentId` trong request | Mọi UC chạy đúng, README |

Tài liệu được tách theo agent (`docs/01-workflows/A.md`...) để không ghi đè lên nhau.

## Thư mục tiến trình

```text
progress/
├── STATUS.md
├── P0/
│   ├── A.md
│   ├── B.md
│   └── C.md
├── P1/
│   └── ...
└── P6/
```

**Khi bắt đầu một phase:** đọc `progress/STATUS.md`, rồi đọc cả 3 file của phase trước, đặc biệt mục "Cho agent khác" và "Cần từ agent khác".

**Khi kết thúc một phase:** viết `progress/P<n>/<Agent>.md`, cập nhật dòng của mình trong `STATUS.md`. Mỗi agent chỉ sửa dòng của mình trong `STATUS.md`.

`progress/STATUS.md`:

```markdown
| Agent | Phase | Trạng thái | Cập nhật |
| --- | --- | --- | --- |
| A | P0 | Done | 10/12 09:20 |
| B | P0 | Done | 10/12 09:05 |
| C | P0 | Doing | 10/12 09:30 |
```

`progress/P<n>/<Agent>.md`:

```markdown
# P3 – Agent B

Trạng thái: Done | Doing | Blocked

## Đã làm
- File đã tạo/sửa và việc đã xong

## Quyết định và giả định
- Những gì tự quyết mà tài liệu chưa nói

## Cho agent khác
- Tên action, URL, ViewModel, method service mà agent khác có thể gọi tới

## Cần từ agent khác
- Agent nào, cần gì, có chặn việc của mình không

## Còn dở / lỗi đã biết
- Việc chưa xong, lỗi chưa sửa, `TODO` để lại
```

Agent bị `Blocked` thì ghi rõ lý do, làm tiếp việc khác của mình trong phase, và không tự sửa file của agent khác.

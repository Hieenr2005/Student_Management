# Quản lý Sinh viên – Quy ước làm việc

Ba người (agent A, B, C) cùng làm một repo. Phân công và thư mục tiến trình xem ở [`Plan.md`](Plan.md); cấu trúc mã nguồn và quy ước code xem ở [`AGENTS.md`](AGENTS.md).

## Tóm tắt

- Contributor chỉ gồm các thành viên trong repo. Không ghi Claude hay công cụ AI nào làm tác giả hoặc đồng tác giả: commit không có dòng `Co-Authored-By: Claude ...`, mô tả PR không có dòng `Generated with Claude Code`.
- Mỗi việc một branch tách từ `main` mới nhất, đặt tên `<loại>/<mã-UC>-<mô-tả-ngắn>`, ví dụ `feat/uc13-register-class`. Việc không thuộc UC nào thì dùng mã phase: `chore/p0-project-skeleton`.
- Commit và tiêu đề PR theo Conventional Commits, viết **tiếng Anh**: `<loại>(<phạm vi>): <mô tả> (<mã-UC>)`.
  - Loại ∈ `feat|fix|docs|refactor|test|chore`.
  - Phạm vi ∈ `auth`, `profile`, `student`, `class`, `registration`, `layout`, `db`, `docs`, `progress`.
  - Ví dụ: `feat(registration): check class capacity in transaction (UC13)`.
  - 1 commit = 1 mục đích.
- PR dưới khoảng 400 dòng (không tính `.csproj`, `packages.config`, script seed). PR có giao diện thì kèm ảnh màn hình.
- PR cần ≥ 1 approve của người khác, kèm nhận xét cụ thể. Merge bằng **Squash and merge**.
- PR cuối mỗi phase phải có file `progress/P<n>/<Agent>.md` và dòng cập nhật trong `progress/STATUS.md`.
- Chỉ sửa file thuộc phần mình theo `Plan.md`. Cần sửa file của người khác thì ghi vào mục "Cần từ agent khác" của file tiến trình.
- Không push thẳng `main`, không force push, không commit chuỗi kết nối thật, `bin/`, `obj/`, `packages/`.

## Kiểm tra trước khi mở PR

Chạy trong Developer Command Prompt của Visual Studio, tại thư mục gốc solution (thư mục chứa file `.sln`, ngay bên ngoài thư mục chứa file này):

```bat
nuget restore Student_Management_System.sln
msbuild Student_Management_System.sln /p:Configuration=Debug /v:minimal
```

Đổi file trong `Database/` thì chạy lại từ CSDL trống. Server mặc định là `.\SQL2022` (khớp chuỗi kết nối `AppDbContext` trong `Web.config`); máy khác dùng server khác thì thay `-S`. Tham số `-f 65001` bắt buộc để đọc đúng tiếng Việt trong script:

```bat
sqlcmd -S ".\SQL2022" -E -C -Q "DROP DATABASE IF EXISTS QuanLySinhVien; CREATE DATABASE QuanLySinhVien"
sqlcmd -S ".\SQL2022" -E -C -f 65001 -d QuanLySinhVien -i Student_Management_System\Database\01_schema.sql
sqlcmd -S ".\SQL2022" -E -C -f 65001 -d QuanLySinhVien -i Student_Management_System\Database\02_seed.sql
```

- Build không lỗi và không có warning mới.
- Chạy web (F5), bấm qua các màn hình của UC mình vừa làm, với cả 2 vai trò nếu UC có liên quan.
- Có project test thì chạy thêm `vstest.console Student_Management_System.Tests\bin\Debug\Student_Management_System.Tests.dll`. PR thêm logic vào Service thì nên có test đi kèm.

## Xung đột khi merge

- Pull `main` trước khi bắt đầu, trước khi thêm file mới và trước khi push.
- `.csproj` bị xung đột thì giữ các dòng của cả hai phía, rồi build lại để kiểm tra.
- Xung đột ở file của người khác thì không tự sửa, báo người đó.

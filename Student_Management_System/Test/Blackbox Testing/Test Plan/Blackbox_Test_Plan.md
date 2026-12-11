# Kế hoạch kiểm thử hộp đen – Hệ thống Quản lý Sinh viên

| Mục | Giá trị |
|---|---|
| Repo | `https://github.com/Hieenr2005/Student_Management.git` |
| Nhánh / commit được kiểm thử | `main` @ `1889d0031d3b9bc8bd2c651e8cabae90136509eb` (tài liệu test nằm ở nhánh `test/blackbox-testing` tách từ commit này) |
| Ngày lập | 12/12/2026 |
| Quy ước | `Instructions/CLAUDE_INSTRUCTIONS.md` |
| Test case | `Test Cases/Blackbox_Test_Cases.md` (132 test case, 12 nhóm; TC_GR6_12 bổ sung trong lúc thực thi) |

## 6.1 Giới thiệu

### Mục đích

Xác nhận ứng dụng Quản lý Sinh viên thực hiện đúng 15 use case đã đặc tả, nhìn từ phía người dùng và từ phía HTTP request/response, không dựa vào cấu trúc bên trong. Kết quả là danh sách lỗi có bằng chứng và đánh giá mức sẵn sàng của ứng dụng.

### Tổng quan ứng dụng

- ASP.NET MVC 5 (.NET Framework 4.7.2), Entity Framework 6, SQL Server, đăng nhập OWIN Cookie (`QLSV.Auth`).
- Giao diện render phía server (Razor + Bootstrap 5, jQuery Validation phía trình duyệt). Không có frontend tách riêng hay REST/JSON API; "API" là các action MVC: GET trả HTML, POST form có anti-forgery token, kết quả qua Redirect + `TempData` (mẫu Post–Redirect–Get).
- Hai vai trò: **Admin** (quản lý sinh viên, xem lớp học phần, xem sinh viên trong lớp) và **Sinh viên** (hồ sơ, đăng ký/hủy lớp).
- 5 bảng: `SinhVien`, `TaiKhoan` (cascade theo SinhVien), `GiangVien`, `LopHocPhan`, `DangKyHocPhan` (khóa ghép, cascade theo SinhVien).

### Mục tiêu kiểm thử

Xem mục 6.3.

## 6.2 Phạm vi

### Chức năng trong phạm vi

| Nhóm | Chức năng | UC | Tài liệu gốc |
|---|---|---|---|
| GR_01 | Đăng nhập | UC01 | workflows A, ui-spec A, api A |
| GR_02 | Đăng xuất | UC02 | workflows A, ui-spec A, api A |
| GR_03 | Kiểm soát truy cập theo vai trò | mọi UC | AGENTS, api A/B/C, workflows B |
| GR_04 | Danh sách, tìm kiếm sinh viên | UC03, UC04 | workflows B, ui-spec B, api B |
| GR_05 | Thêm sinh viên | UC05 | workflows B, ui-spec B, api B |
| GR_06 | Sửa sinh viên | UC06 | workflows B, ui-spec B, api B |
| GR_07 | Xóa sinh viên | UC07 | workflows B, ui-spec B, api B |
| GR_08 | Danh sách lớp, sinh viên của lớp | UC08, UC09 | workflows A/C, ui-spec A/C, api A/C |
| GR_09 | Xem, sửa hồ sơ | UC10, UC11 | workflows A, ui-spec A, api A |
| GR_10 | Lớp đang mở, đăng ký lớp | UC12, UC13 | workflows C, ui-spec C, api C, README |
| GR_11 | Lớp đã đăng ký, hủy đăng ký | UC14, UC15 | workflows C, ui-spec C, api C |
| GR_12 | Luồng đầu – cuối hai vai trò | nhiều UC | toàn bộ |

### Ngoài phạm vi

- Kiểm thử hộp trắng / unit test (đã có ở nhánh `test/p0-white-box-unit-tests`).
- Hiệu năng, tải, độ bền; chỉ có một kiểm thử đồng thời nhỏ cho quy tắc sĩ số (TC_GR10_12).
- Pentest chuyên sâu (fuzzing, quét lỗ hổng tự động). Chỉ kiểm tra các điểm an toàn được tài liệu nêu: phân quyền, anti-forgery token, StudentId lấy từ cookie, ReturnUrl nội bộ.
- Quản lý giảng viên, lớp học phần (không có chức năng, chỉ là dữ liệu seed).
- Trình duyệt khác Chromium, giao diện di động, khả năng truy cập.
- Luồng UC05 3d (lỗi ghi CSDL giữa transaction): không tạo được lỗi CSDL từ bên ngoài mà không can thiệp hệ thống.

### Phạm vi kiểm thử giao diện (UI)

Bố cục và menu theo vai trò, thông báo `_Alert` (xanh/đỏ), thông báo validation phía trình duyệt (jQuery Validation), hộp xác nhận xóa/hủy, nhãn trạng thái lớp ("Đã đăng ký", "Đã đầy"), ô chỉ đọc, nút Hủy, giữ dữ liệu khi lỗi. Chạy trên Chromium qua Playwright, có ảnh chụp.

### Phạm vi kiểm thử API

Toàn bộ 18 action trong `docs/04-api/A.md`, `B.md`, `C.md`: phương thức HTTP, tham số thiếu/sai kiểu/biên, ID không tồn tại, gửi lặp, sai vai trò, thiếu token, sửa tham số (StudentId, classId), mã trạng thái, `Location`, nội dung thông báo, dữ liệu lưu. Mọi request đi qua Burp Proxy; các request chỉnh tay dùng Burp Repeater.

### Phạm vi kiểm chứng CSDL

Chỉ đọc (`SELECT`) để xác nhận: bản ghi được tạo/sửa/xóa, cascade `TaiKhoan`/`DangKyHocPhan`, mật khẩu không lưu dạng chữ, sĩ số không vượt tối đa. Ngoại lệ có ghi rõ: tạo tiền điều kiện cho TC_GR5_21 (tài khoản không gắn sinh viên) và TC_GR8_02/TC_GR8_04 (lớp tạm `9901` chưa phân công giảng viên), vì giao diện không có chức năng tạo các dữ liệu này. Kết quả kỳ vọng vẫn lấy từ tài liệu, không lấy từ CSDL.

## 6.3 Mục tiêu kiểm thử

1. Xác nhận luồng chính của UC01–UC15 chạy đúng đặc tả.
2. Xác nhận validation: trường bắt buộc, độ dài, định dạng SĐT/Email, mã SV dương, mật khẩu ≥ 6 ký tự; cả phía trình duyệt lẫn phía server.
3. Xác nhận quy tắc nghiệp vụ: không trùng mã SV/tài khoản, không đăng ký trùng, không vượt sĩ số (kể cả khi tranh chấp đồng thời), xóa sinh viên xóa kèm tài khoản và đăng ký.
4. Xác nhận chuyển trạng thái: phiên đăng nhập/đăng xuất, đăng ký → hủy → đăng ký lại, lớp còn chỗ → đầy, sinh viên bị xóa khi đang đăng nhập.
5. Xác nhận phân quyền theo vai trò và các quy tắc an toàn đã nêu (StudentId từ cookie, anti-forgery, ReturnUrl).
6. Xác nhận response HTTP (mã trạng thái, redirect, thông báo) đúng bảng API.
7. Xác nhận dữ liệu hiển thị khớp dữ liệu lưu trong CSDL.
8. Phát hiện và ghi lại lỗi chức năng có bằng chứng.

## 6.4 Phương pháp kiểm thử

| Chức năng | Kỹ thuật | Lý do |
|---|---|---|
| Đăng nhập (GR_01) | Bảng quyết định, Phân vùng tương đương, Giá trị biên (rỗng), Đoán lỗi | Kết quả phụ thuộc tổ hợp: tài khoản tồn tại × mật khẩu đúng × vai trò × ReturnUrl; thông báo sai phải giống nhau cho mọi tổ hợp sai. |
| Đăng xuất (GR_02) | Chuyển trạng thái, API | Phiên chuyển từ đã đăng nhập sang chưa đăng nhập; cần kiểm tra cookie bị xóa và trang bảo vệ không vào lại được. |
| Phân quyền (GR_03) | Bảng quyết định | Ma trận vai trò (ẩn danh / Admin / Sinh viên) × nhóm trang (Admin / Sinh viên) × phương thức (GET / POST). |
| Danh sách, tìm kiếm (GR_04) | Phân vùng tương đương, Giá trị biên, Đoán lỗi | Từ khóa chia lớp: theo mã / tên / khoa / không khớp / rỗng-khoảng trắng / ký tự đặc biệt / khác hoa thường. |
| Thêm, sửa sinh viên (GR_05, GR_06) | Giá trị biên, Phân vùng tương đương, Bảng quyết định, Đoán lỗi | Nhiều ràng buộc độ dài và định dạng có biên rõ (100, 10, 9–15, 6, ≥1, int); trùng mã/trùng tài khoản là các điều kiện kết hợp; request có thể bị sửa. |
| Xóa sinh viên (GR_07) | Ca sử dụng, Chuyển trạng thái | Xác nhận/hủy xác nhận; sinh viên tồn tại → đã xóa; ảnh hưởng dây chuyền (tài khoản, đăng ký, sĩ số). |
| Lớp học phần, SV của lớp (GR_08) | Ca sử dụng, Phân vùng tương đương | Chủ yếu hiển thị; lớp có/không có sinh viên, có/không có giảng viên, mã lớp hợp lệ/không tồn tại. |
| Hồ sơ (GR_09) | Giá trị biên, Phân vùng tương đương, Đoán lỗi, Chuyển trạng thái | Biên SĐT/Email; quy tắc chỉ sửa 2 trường và StudentId lấy từ cookie; sinh viên bị xóa giữa phiên. |
| Đăng ký lớp (GR_10) | Bảng quyết định, Chuyển trạng thái, Giá trị biên, Đoán lỗi | Kết quả phụ thuộc: lớp tồn tại × đã đăng ký × còn chỗ; chỗ cuối cùng là giá trị biên; tranh chấp đồng thời. |
| Hủy đăng ký, lớp đã đăng ký (GR_11) | Chuyển trạng thái, Đoán lỗi | Đã ĐK → hủy → ĐK lại; hủy lặp; hủy của người khác. |
| Đầu – cuối (GR_12) | Ca sử dụng | Xác nhận dữ liệu một vai trò tạo ra được vai trò kia nhìn thấy đúng. |
| Mọi action (18 endpoint) | Kiểm thử API hộp đen | Kiểm tra trực tiếp hợp đồng HTTP không phụ thuộc giao diện: phương thức, tham số, token, mã trạng thái, Location, thông báo. |

Không dùng: kiểm thử cặp đôi (pairwise) vì các form có ít trường phụ thuộc nhau; kiểm thử ngẫu nhiên/fuzzing vì ngoài phạm vi.

## 6.5 Môi trường kiểm thử

| Thành phần | Cấu hình |
|---|---|
| Hệ điều hành | Windows 11 Home Single Language |
| Build | MSBuild (Visual Studio 18 Community), cấu hình Debug |
| Web server | IIS Express, `http://localhost:39357` (chạy `iisexpress.exe /path:<thư mục project> /port:39357`). Project cấu hình thêm `https://localhost:44315/` cho F5 trong Visual Studio; khi kiểm thử dùng HTTP để Burp đọc được trực tiếp. |
| Frontend | Không tách riêng: Razor view do cùng web server trả về; Bootstrap 5.2.3, jQuery 3.7.0, jQuery Validation. |
| Backend | ASP.NET MVC 5.2.9, EF6, OWIN Cookie (`QLSV.Auth`, HttpOnly, hết hạn 8 giờ trượt). |
| SQL Server | Instance `.\SQL2022`, SQL Server 2022 Developer (16.0.1000.6), xác thực Windows, collation `Latin1_General_CI_AS`. |
| CSDL | `QuanLySinhVien` có sẵn trên máy, trạng thái đầu = đúng dữ liệu `02_seed.sql` (20 SV, 21 tài khoản, 6 lớp, 9 đăng ký, 3 GV). Người phụ trách đồng ý dùng CSDL này. |
| Chuỗi kết nối | `Web.config` → `AppDbContext` (Integrated Security, không có mật khẩu). Không đổi. |
| Trình duyệt | Chromium (Playwright build 1255) qua Playwright MCP. |
| Công cụ API | Burp Suite 2026.11.3, Proxy `127.0.0.1:8080`, Repeater; script Python 3.13 + `requests` gửi request qua Burp Proxy. |
| Kiểm chứng CSDL | `sqlcmd` (ODBC 17), chỉ `SELECT`, trừ dữ liệu tiền điều kiện/dọn dẹp ở mục 6.6. |
| Biến môi trường | Không cần. Không có secret nào trong cấu hình. |

## 6.6 Dữ liệu kiểm thử

### Tài khoản

| Vai trò | Tài khoản | Ghi chú |
|---|---|---|
| Admin | `admin` / `<MK_ADMIN>` | Mật khẩu ở README |
| Sinh viên seed | `2210001` … `2210020` / `<MK_SV>` | 2210001 (đã ĐK 101, 102), 2210005 (chưa ĐK, dùng đăng ký), 2210006 (thử lớp đầy), 2210010 (sửa hồ sơ), 2210020 (không ĐK lớp nào), 2210007/11/12/13/16/17/18/19 (tranh chỗ) |
| Sinh viên kiểm thử | `9900001`, `9900002`, `9900003`, `9900004`, `9900025`, `9900030`, `2147483647` / `Test@123` | Do tester tạo qua chức năng Thêm sinh viên |

### Dữ liệu hợp lệ / không hợp lệ / biên

| Trường | Hợp lệ (biên) | Không hợp lệ (ngay ngoài biên / lớp sai) |
|---|---|---|
| Mã SV | 1 … 2147483647 (dùng 9900001, 2147483647) | rỗng, 0, -5, `abc`, 2147483648, đã tồn tại (2210001) |
| Họ tên | 1–100 ký tự, tiếng Việt có dấu (dùng 100 ký tự) | rỗng, 101 ký tự |
| Khoa | rỗng, ≤10 ký tự (dùng 10) | 11 ký tự |
| SĐT | rỗng, 9 và 15 chữ số | 8, 16 chữ số; có `-`, `+`, chữ cái |
| Email | rỗng, đúng định dạng, đúng 100 ký tự | `abc@`, `abc.test.local`, `sai@@test`, 101 ký tự |
| Mật khẩu (Thêm SV) | 6 ký tự | rỗng, 5 ký tự |
| classId | 101–106 | 9999 (không tồn tại), `abc`, thiếu |
| Từ khóa tìm kiếm | mã, một phần mã, tên, khoa, khác hoa thường | khoảng trắng, không khớp, `%`, `'`, `_` |

### Dữ liệu trùng

Mã SV `2210001` (trùng sinh viên), tài khoản `9900050` không gắn sinh viên (trùng tên đăng nhập), đăng ký lại lớp đã đăng ký, hủy lặp, xóa lặp.

### Điều kiện ban đầu của CSDL

Khớp `02_seed.sql`; lớp 106 có 2/3 chỗ. Snapshot: `Evidence/Logs/DB_Snapshot_Before.txt`.

### Dữ liệu tạo trực tiếp bằng SQL (tiền điều kiện không tạo được qua giao diện)

| Dữ liệu | Dùng cho | Dọn |
|---|---|---|
| `TaiKhoan` `9900050` (VaiTro `SinhVien`, `StudentId` NULL) | TC_GR5_21 | Xóa ngay sau test case |
| `LopHocPhan` `9901` (GiangVienId NULL, sĩ số 5) | TC_GR8_02, TC_GR8_04 | Xóa ngay sau GR_08 |

### Dọn dữ liệu sau kiểm thử

Script `Test Execution/Scripts/cleanup.sql` chỉ xóa/khôi phục dữ liệu do kiểm thử tạo:

- Xóa các sinh viên kiểm thử `99000xx`, `2147483647` (cascade tài khoản, đăng ký), tài khoản `9900050`, lớp `9901`.
- Xóa các đăng ký do kiểm thử thêm cho sinh viên seed, thêm lại các đăng ký seed đã bị hủy (ngày đăng ký sẽ là ngày dọn).
- Khôi phục SĐT/Email của `2210010` theo seed.

Sau dọn chụp `Evidence/Logs/DB_Snapshot_After.txt` để đối chiếu với snapshot ban đầu.

## 6.7 Tiêu chí bắt đầu

- Mã nguồn đúng commit đã ghi, build Debug không lỗi.
- Web chạy tại `http://localhost:39357`, trang Đăng nhập trả 200.
- SQL Server `.\SQL2022` chạy, CSDL `QuanLySinhVien` truy cập được, dữ liệu khớp seed.
- Burp Proxy nghe ở `127.0.0.1:8080`, request qua proxy hiện trong HTTP history.
- Đã có Test Plan, Test Case và người phụ trách đã trả lời các câu hỏi về CSDL, git và kiểm thử đồng thời.

## 6.8 Tiêu chí kết thúc

- 100% test case ưu tiên Cao đã thực thi (PASS/FAIL), không còn NOT RUN.
- Mọi test case còn lại có trạng thái cuối cùng; BLOCKED/NEEDS CLARIFICATION có lý do cụ thể.
- Mọi FAIL có defect và bằng chứng.
- Đã dọn dữ liệu kiểm thử và so khớp snapshot CSDL.
- Đã có Test Execution Report và Final Report.

## 6.9 Rủi ro và giả định

| Rủi ro / giả định | Ảnh hưởng | Cách xử lý |
|---|---|---|
| Kiểm thử chạy trên CSDL `QuanLySinhVien` duy nhất trên máy (không có CSDL riêng) | Dữ liệu có thể khác seed sau khi chạy | Chỉ dùng dữ liệu kiểm thử riêng, snapshot trước/sau, dọn bằng script |
| Không tạo được trạng thái "CSDL rỗng" (không có sinh viên / không có lớp) mà không xóa dữ liệu | TC_GR4_11, TC_GR8_09, TC_GR10_13 không chạy được | Đánh dấu BLOCKED (ràng buộc an toàn dữ liệu) |
| Không có API JSON; "API" là action MVC trả HTML | Mã trạng thái chủ yếu 200/302; kỳ vọng mã trạng thái chỉ khi tài liệu nêu | Kiểm tra thêm Location, thông báo, CSDL |
| Tài liệu không quy định trang lỗi cho tham số sai kiểu | Không kết luận được về giao diện lỗi | Kỳ vọng chỉ "không thay đổi dữ liệu"; ghi nhận hành vi thực tế vào khuyến nghị |
| Kiểm thử đồng thời phụ thuộc thời điểm | Có thể không tái hiện được tranh chấp | Gửi 8 request song song; kết quả đánh giá theo bất biến "sĩ số ≤ tối đa" |
| Web chạy ở chế độ Debug, local | Trang lỗi chi tiết của ASP.NET hiện với localhost | Ghi nhận, không coi là hành vi production |
| Không có dịch vụ ngoài | — | — |

## 6.10 Lịch và thứ tự thực thi

Thứ tự theo phụ thuộc dữ liệu (đều chạy ngày 12/12/2026):

| Bước | Việc | Lý do thứ tự |
|---|---|---|
| 0 | Kiểm tra môi trường, snapshot CSDL | Tiêu chí bắt đầu |
| 1 | GR_01 Đăng nhập → GR_02 Đăng xuất → GR_03 Phân quyền | Các nhóm sau cần đăng nhập đúng |
| 2 | GR_04 Danh sách, tìm kiếm | Chạy trên seed nguyên vẹn (20 SV) để so số lượng |
| 3 | GR_05 Thêm → GR_06 Sửa → GR_07 Xóa | Tạo dữ liệu 99000xx dùng cho các nhóm sau |
| 4 | GR_09 Hồ sơ | Cần 9900004 (từ GR_06), 9900003 |
| 5 | GR_10 Đăng ký (TC_GR10_12 cuối nhóm) → GR_11 Hủy đăng ký | Lớp 106 phải đầy trước TC_GR10_06/07 |
| 6 | GR_08 Lớp học phần (Admin) | Cần lớp 106 đầy (TC_GR8_08); lớp tạm 9901 tạo/xóa trong nhóm để không ảnh hưởng GR_10 |
| 7 | GR_12 Đầu – cuối | Chạy sau cùng trên dữ liệu đã ổn định |
| 8 | Dọn dữ liệu, snapshot sau, báo cáo | Tiêu chí kết thúc |

Trong mỗi nhóm ưu tiên luồng chính (Cao) trước, sau đó ngoại lệ.

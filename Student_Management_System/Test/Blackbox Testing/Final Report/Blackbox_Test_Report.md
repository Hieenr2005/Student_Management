# Báo cáo kiểm thử hộp đen – Hệ thống Quản lý Sinh viên

| Mục | Giá trị |
|---|---|
| Phiên bản được kiểm thử | `main` @ `1889d0031d3b9bc8bd2c651e8cabae90136509eb` |
| Ngày thực thi | 12/12/2026 |
| Tài liệu liên quan | `Test Plan/Blackbox_Test_Plan.md`, `Test Cases/Blackbox_Test_Cases.md`, `Test Execution/Test_Execution_Report.md`, `Test Execution/Execution_Log.md` |
| Kết luận nhanh | 132 test case: **127 PASS, 2 FAIL, 3 BLOCKED, 0 NOT RUN**. Mọi luồng chính của 15 use case chạy đúng đặc tả; 2 lỗi mức Minor ở xử lý dữ liệu đầu vào bất thường; 3 trường hợp "dữ liệu rỗng" chưa kiểm thử được. |

## 1. Giới thiệu

Ứng dụng web Quản lý Sinh viên (ASP.NET MVC 5, Entity Framework 6, SQL Server, đăng nhập OWIN Cookie) phục vụ hai vai trò: **Admin** (quản lý sinh viên, xem lớp học phần và sinh viên của lớp) và **Sinh viên** (hồ sơ, đăng ký/hủy lớp). Báo cáo này tổng hợp kết quả kiểm thử hộp đen: kỳ vọng lấy từ tài liệu dự án (`README.md`, `AGENTS.md`, `docs/01-workflows`, `docs/02-ui-spec`, `docs/04-api`), kết quả lấy từ quan sát thật trên ứng dụng chạy local.

## 2. Mục tiêu kiểm thử

1. Xác nhận luồng chính và luồng ngoại lệ của UC01–UC15.
2. Xác nhận validation phía trình duyệt và phía server (bắt buộc, độ dài, định dạng, biên).
3. Xác nhận quy tắc nghiệp vụ: không trùng mã SV/tài khoản, không đăng ký trùng, không vượt sĩ số kể cả khi tranh chấp đồng thời, xóa sinh viên xóa kèm tài khoản và đăng ký.
4. Xác nhận phân quyền theo vai trò và các quy tắc an toàn tài liệu nêu (StudentId lấy từ cookie, anti-forgery token, ReturnUrl nội bộ).
5. Xác nhận hợp đồng HTTP của 18 action trong `docs/04-api`.
6. Xác nhận dữ liệu hiển thị khớp dữ liệu lưu trong CSDL.

## 3. Phạm vi

**Trong phạm vi:** toàn bộ 15 use case, 18 action HTTP, giao diện của 2 vai trò, kiểm chứng CSDL bằng truy vấn chỉ đọc, một kiểm thử đồng thời cho quy tắc sĩ số.

**Ngoài phạm vi:** kiểm thử hộp trắng/unit test, hiệu năng – tải, pentest chuyên sâu, trình duyệt khác Chromium, giao diện di động, UC05 – 3d (lỗi ghi CSDL giữa transaction, không tạo được từ bên ngoài).

## 4. Kỹ thuật kiểm thử đã chọn

| Kỹ thuật | Áp dụng cho | Số test case dùng kỹ thuật* |
|---|---|---:|
| Phân vùng tương đương (EP) | SĐT, Email, mã SV, từ khóa tìm kiếm, mã lớp | 36 |
| Phân tích giá trị biên (BVA) | Họ tên 100, Khoa 10, Email 100, SĐT 9–15, mật khẩu 6, mã SV 1…2³¹−1, chỗ cuối lớp | 25 |
| Bảng quyết định (DT) | Vai trò × trang/thao tác; đăng nhập; điều kiện đăng ký lớp | 18 |
| Chuyển trạng thái (ST) | Phiên đăng nhập, đăng ký → hủy → đăng ký lại, lớp còn chỗ → đầy, sinh viên bị xóa giữa phiên | 14 |
| Ca sử dụng (UC) | Luồng chính từng UC, luồng đầu – cuối 2 vai trò | 32 |
| Đoán lỗi (EG) | Thiếu token, sửa request, gửi lặp, sai kiểu, ký tự đặc biệt | 23 |
| API hộp đen | Mã trạng thái, Location, thông báo, dữ liệu lưu | 38 |

\* Một test case có thể dùng nhiều kỹ thuật. Lý do chọn kỹ thuật cho từng chức năng: Test Plan mục 6.4.

## 5. Môi trường kiểm thử

| Mục | Giá trị |
|---|---|
| Ứng dụng | IIS Express, `http://localhost:39357`, build Debug (frontend Razor và backend cùng một web server) |
| CSDL | SQL Server 2022 Developer, `.\SQL2022`, CSDL `QuanLySinhVien` có sẵn trên máy (dữ liệu seed), dùng theo đồng ý của người phụ trách |
| Trình duyệt | Chromium (Playwright build 1255) qua Playwright MCP |
| Công cụ API | Burp Suite 2026.11.3 (Proxy `127.0.0.1:8080`, Repeater); script Python 3.13 + requests gửi qua Burp Proxy |
| Hệ điều hành | Windows 11 Home Single Language |

## 6. Tổng quan Test Group

| Test Group | Chức năng | Số test case | Kỹ thuật chính |
|---|---|---:|---|
| GR_01 | Đăng nhập (UC01) | 13 | DT, EP, BVA, EG |
| GR_02 | Đăng xuất (UC02) | 5 | ST, API |
| GR_03 | Kiểm soát truy cập theo vai trò | 9 | DT |
| GR_04 | Danh sách, tìm kiếm sinh viên (UC03, UC04) | 11 | EP, BVA, EG |
| GR_05 | Thêm sinh viên (UC05) | 25 | BVA, EP, DT, EG |
| GR_06 | Sửa sinh viên (UC06) | 12 | BVA, EP, EG |
| GR_07 | Xóa sinh viên (UC07) | 7 | UC, ST |
| GR_08 | Lớp học phần, sinh viên của lớp (UC08, UC09) | 9 | UC, EP |
| GR_09 | Xem, sửa hồ sơ (UC10, UC11) | 15 | BVA, EP, EG, ST |
| GR_10 | Lớp đang mở, đăng ký (UC12, UC13) | 13 | DT, ST, BVA, EG |
| GR_11 | Lớp đã đăng ký, hủy đăng ký (UC14, UC15) | 10 | ST, EG |
| GR_12 | Luồng đầu – cuối hai vai trò | 3 | UC |

## 7. Tổng hợp thực thi

- 132 test case được thiết kế (131 ban đầu + TC_GR6_12 bổ sung khi phát hiện lệch giữa tài liệu API và hành vi thực tế).
- 129 test case được thực thi thật: 32 trên trình duyệt (có ảnh chụp hoặc log hộp thoại), 97 qua HTTP request gửi qua Burp Proxy (có file request/response); TC_GR5_25 được tái hiện thêm trên giao diện.
- Mọi kết quả thực tế đều từ quan sát: nội dung trang, mã HTTP, `Location`, thông báo, giá trị trong CSDL.
- Các lần chạy bị lỗi do script/công cụ (so sánh URL, chọn sai ô, mật khẩu test sai, tab trình duyệt bị kẹt input, hộp thoại bị công cụ tự chấp nhận) đều được ghi trong `Execution_Log.md`, sửa nguyên nhân và chạy lại; không có kết quả nào được suy ra mà không chạy.
- Dữ liệu kiểm thử đã được dọn; snapshot CSDL sau trùng snapshot trước (trừ ngày đăng ký của lượt (2210001, 102) do bị hủy/đăng ký lại trong GR_11).

## 8. Thống kê Pass/Fail

| Chỉ số | Số lượng | Tỷ lệ |
|---|---:|---:|
| Tổng | 132 | 100% |
| PASS | 127 | 96.2% |
| FAIL | 2 | 1.5% |
| BLOCKED | 3 | 2.3% |
| NOT RUN | 0 | 0% |
| NEEDS CLARIFICATION | 0 | 0% |

Tỷ lệ PASS trên số test case đã thực thi: 127/129 = 98.4%. Toàn bộ 59 test case ưu tiên **Cao** đã thực thi và đều PASS; 2 FAIL đều thuộc ưu tiên Trung bình; 3 BLOCKED thuộc ưu tiên Thấp.

| Test Group | Tổng | Pass | Fail | Blocked |
|---|---:|---:|---:|---:|
| GR_01 | 13 | 13 | 0 | 0 |
| GR_02 | 5 | 5 | 0 | 0 |
| GR_03 | 9 | 9 | 0 | 0 |
| GR_04 | 11 | 10 | 0 | 1 |
| GR_05 | 25 | 24 | 1 | 0 |
| GR_06 | 12 | 11 | 1 | 0 |
| GR_07 | 7 | 7 | 0 | 0 |
| GR_08 | 9 | 8 | 0 | 1 |
| GR_09 | 15 | 15 | 0 | 0 |
| GR_10 | 13 | 12 | 0 | 1 |
| GR_11 | 10 | 10 | 0 | 0 |
| GR_12 | 3 | 3 | 0 | 0 |

## 9. Chi tiết test case thất bại

### TC_GR5_25 – Họ tên chứa thẻ HTML

- **Đầu vào:** `POST /AdminSinhVien/Create`, `StudentId=9900025`, `TenSV=<b>X</b><script>alert(1)</script>`, mật khẩu hợp lệ; tái hiện trên giao diện với `<b>Nguyễn</b> An`.
- **Kỳ vọng:** thêm thành công và hiển thị dạng chữ đã mã hóa, hoặc báo lỗi validation tiếng Việt cạnh ô Họ tên (đặc tả chỉ quy định bắt buộc, ≤ 100 ký tự).
- **Thực tế:** HTTP 500, trang "Server Error in '/' Application" với `HttpRequestValidationException` và stack trace; không tạo bản ghi, không có script thực thi.
- **Defect:** BUG_001.

### TC_GR6_12 – Sửa sinh viên theo đúng danh sách input của tài liệu API

- **Đầu vào:** `POST /AdminSinhVien/Edit/9900001` với `TenSV`, `Khoa`, `Gender`, `SoDT`, `Email` (không có `StudentId` trong body – đúng bảng `docs/04-api/B.md`).
- **Kỳ vọng:** 302 về danh sách, "Đã cập nhật sinh viên 9900001.", hoặc thông báo lỗi rõ ràng nếu từ chối.
- **Thực tế:** HTTP 200 trả lại form; trường ẩn `StudentId` bị đánh dấu lỗi "bắt buộc" nhưng thông báo không hiển thị; CSDL không đổi. Người dùng giao diện không gặp vì form có sẵn input ẩn `StudentId`.
- **Defect:** BUG_002.

## 10. Defect

| Defect | Test case | Chức năng | Tóm tắt | Mức độ | Ưu tiên |
|---|---|---|---|---|---|
| BUG_001 | TC_GR5_25 | Thêm sinh viên (UC05) | Họ tên chứa `<`/`>` → HTTP 500 (request validation của ASP.NET) thay vì thông báo validation | Minor | Trung bình |
| BUG_002 | TC_GR6_12 | Sửa sinh viên (UC06) | Request đúng hợp đồng API (thiếu `StudentId` trong body) bị từ chối âm thầm, không thông báo | Minor | Thấp |

Bước tái hiện, kỳ vọng, thực tế, bằng chứng và môi trường của từng defect: `Test Execution/Test_Execution_Report.md` mục 11.3.

**Quan sát không thành lỗi** (test case vẫn PASS theo kỳ vọng đã định):

- **OBS_01:** mã SV `abc`/`2147483648` gửi thẳng qua API nhận thông báo tiếng Anh mặc định ("The value 'abc' is not valid for Mã sinh viên."), trái quy ước hiển thị tiếng Việt trong `AGENTS.md`.
- **OBS_02:** thiếu anti-forgery token hoặc tham số `id`/`classId` sai kiểu → HTTP 500 với trang lỗi chi tiết (chưa cấu hình `customErrors`); dữ liệu không bị thay đổi.
- **OBS_03:** gọi action chỉ nhận POST bằng GET → 404, không đổi dữ liệu (đúng quy ước).

## 11. Test case bị chặn

| Test case | Nội dung | Lý do |
|---|---|---|
| TC_GR4_11 | "Chưa có sinh viên nào." khi danh sách rỗng | Cần xóa toàn bộ 20 sinh viên seed |
| TC_GR8_09 | "Chưa có lớp học phần nào." (Admin) | Cần xóa toàn bộ lớp và đăng ký seed |
| TC_GR10_13 | "Hiện chưa có lớp học phần nào." (Sinh viên) | Như TC_GR8_09 |

Cả ba bị chặn vì kiểm thử chạy trên CSDL `QuanLySinhVien` dùng chung (theo lựa chọn của người phụ trách) và quy tắc không xóa dữ liệu có sẵn. Có thể chạy trên một CSDL kiểm thử riêng tạo từ `Database/01_schema.sql` (không nạp seed).

## 12. Tham chiếu bằng chứng

| Loại | Vị trí |
|---|---|
| Ảnh chụp giao diện (`TC_GRx_yy_<STATUS>.png`) | `Evidence/Screenshots/` |
| HTTP request/response từng test case API (đã che cookie, token, mật khẩu) | `Evidence/API_Requests/`, `Evidence/API_Responses/` |
| Log chạy script, snapshot CSDL trước/sau, kết quả dọn, nội dung hộp xác nhận | `Evidence/Logs/` |
| Kết quả máy đọc được | `Test Execution/Actual_Results/results.json` |
| Burp | Proxy HTTP history (User-Agent `QLSV-BlackBox-Test/1.0 (...)`), 3 tab Repeater cho BUG_001/BUG_002 |

Cột *Bằng chứng* của từng test case: `Test Cases/Blackbox_Test_Cases.md`.

## 13. Giới hạn của đợt kiểm thử

- Chạy trên CSDL có sẵn thay vì CSDL kiểm thử riêng, nên 3 trạng thái "rỗng" chưa được kiểm thử.
- Chỉ dùng Chromium; chưa kiểm thử Firefox/Edge/Safari và màn hình nhỏ.
- Ứng dụng chạy Debug trên IIS Express qua HTTP; chưa kiểm thử cấu hình triển khai thật (HTTPS, `customErrors`, cookie `Secure`).
- Kiểm thử đồng thời chỉ với 8 request trên một lớp, một lần chạy; không phải kiểm thử tải.
- Không kiểm thử UC05 – 3d (lỗi CSDL giữa transaction) và hết hạn phiên 8 giờ.
- Không kiểm tra việc dùng lại cookie cũ sau khi đăng xuất, vì tài liệu không nêu yêu cầu thu hồi phiên phía server.
- Một số thao tác giao diện phải thay đổi cách thực hiện do sự cố công cụ (nhập bằng bàn phím, mở tab mới sau khi đăng nhập, xử lý hộp thoại bằng lệnh riêng); đã ghi trong `Execution_Log.md`.

## 14. Khuyến nghị

1. **BUG_001:** xử lý ký tự HTML trong Họ tên theo một quyết định nghiệp vụ rõ ràng: hoặc cho phép (tắt request validation cho trường này, vì Razor đã mã hóa khi hiển thị), hoặc thêm validation tiếng Việt từ chối `<`, `>`; không để rơi vào trang lỗi 500.
2. **BUG_002:** thống nhất tài liệu API và hành vi: hoặc bỏ yêu cầu `StudentId` trong body của Edit (mã lấy từ route), hoặc ghi `StudentId` vào bảng input của `docs/04-api/B.md`; đồng thời hiển thị thông báo khi ModelState lỗi ở trường ẩn.
3. **OBS_01/OBS_02:** cấu hình `customErrors` và trang `Error.cshtml` cho lỗi 500; Việt hóa thông báo lỗi kiểu dữ liệu của model binding.
4. Chạy bổ sung 3 test case BLOCKED trên một CSDL kiểm thử riêng trước khi phát hành.
5. Đưa `Test Execution/Scripts/run_api_tests.py` vào quy trình kiểm thử hồi quy: script chạy lại toàn bộ 97 test case API qua Burp trong vài phút.

**Đánh giá chung:** các chức năng nghiệp vụ chính (đăng nhập, phân quyền, CRUD sinh viên, đăng ký/hủy lớp, giới hạn sĩ số kể cả khi tranh chấp, xóa dây chuyền) hoạt động đúng đặc tả. Hai lỗi tìm thấy đều ở mức Minor, liên quan đến đầu vào bất thường hoặc gọi API trực tiếp. Chưa thể coi ứng dụng đã được kiểm thử đầy đủ vì còn 3 test case BLOCKED và các giới hạn nêu ở mục 13.

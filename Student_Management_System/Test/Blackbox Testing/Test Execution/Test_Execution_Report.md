# Báo cáo thực thi kiểm thử hộp đen

Số liệu sinh từ `Actual_Results/results.json` bằng `Test Execution/Scripts/gen_reports.py`. Chi tiết từng test case: `Test Cases/Blackbox_Test_Cases.md`.

## 11.1 Tổng hợp thực thi

| Chỉ số | Số lượng |
|---|---:|
| Tổng số test case | 132 |
| Passed | 127 |
| Failed | 2 |
| Blocked | 3 |
| Not Run | 0 |
| Needs Clarification | 0 |

Tỷ lệ đã thực thi: 129/132 (97.7%). Tỷ lệ PASS trên số đã thực thi (PASS + FAIL): 98.4%.

## 11.2 Kết quả theo Test Group

| Test Group ID | Chức năng | Tổng | Pass | Fail | Blocked | Not Run |
|---|---|---:|---:|---:|---:|---:|
| GR_01 | Đăng nhập (UC01) | 13 | 13 | 0 | 0 | 0 |
| GR_02 | Đăng xuất (UC02) | 5 | 5 | 0 | 0 | 0 |
| GR_03 | Kiểm soát truy cập theo vai trò | 9 | 9 | 0 | 0 | 0 |
| GR_04 | Danh sách và tìm kiếm sinh viên (UC03, UC04) | 11 | 10 | 0 | 1 | 0 |
| GR_05 | Thêm sinh viên (UC05) | 25 | 24 | 1 | 0 | 0 |
| GR_06 | Sửa sinh viên (UC06) | 12 | 11 | 1 | 0 | 0 |
| GR_07 | Xóa sinh viên (UC07) | 7 | 7 | 0 | 0 | 0 |
| GR_08 | Lớp học phần và sinh viên của lớp – Admin (UC08, UC09) | 9 | 8 | 0 | 1 | 0 |
| GR_09 | Xem và sửa hồ sơ sinh viên (UC10, UC11) | 15 | 15 | 0 | 0 | 0 |
| GR_10 | Lớp đang mở và đăng ký lớp (UC12, UC13) | 13 | 12 | 0 | 1 | 0 |
| GR_11 | Lớp đã đăng ký và hủy đăng ký (UC14, UC15) | 10 | 10 | 0 | 0 | 0 |
| GR_12 | Luồng nghiệp vụ đầu – cuối giữa hai vai trò | 3 | 3 | 0 | 0 | 0 |
| **Tổng** | | **132** | **127** | **2** | **3** | **0** |

## 11.3 Test case thất bại

| TestcaseID | Defect | Tóm tắt |
|---|---|---|
| TC_GR5_25 | BUG_001 | Họ tên chứa ký tự HTML (`<`, `>`) làm hệ thống trả trang lỗi HTTP 500 thay vì thông báo validation. |
| TC_GR6_12 | BUG_002 | Request sửa gửi đúng danh sách input của tài liệu API (không có `StudentId` trong body) bị từ chối âm thầm: trả lại form, không thông báo lỗi, không cập nhật. |

### Chi tiết defect

#### BUG_001 – Họ tên chứa ký tự HTML (`<`, `>`) làm hệ thống trả trang lỗi HTTP 500 thay vì thông báo validation.

| Mục | Nội dung |
|---|---|
| Defect ID | BUG_001 |
| Test Case | TC_GR5_25 |
| Chức năng | Thêm sinh viên (UC05) – `POST /AdminSinhVien/Create` |
| Tiền điều kiện | Đăng nhập Admin. |
| Các bước tái hiện | 1. Mở Thêm sinh viên. 2. Nhập Mã `9900026`, Họ tên `<b>Nguyễn</b> An`, Mật khẩu `Test@123`. 3. Bấm "Lưu". |
| Kết quả kỳ vọng | Đặc tả chỉ giới hạn Họ tên bắt buộc và ≤ 100 ký tự: hoặc thêm thành công (hiển thị đã mã hóa HTML), hoặc báo lỗi tiếng Việt cạnh ô Họ tên và giữ dữ liệu như mọi lỗi nhập liệu khác (UC05 – 3a). |
| Kết quả thực tế | HTTP 500, trang "Server Error in '/' Application – A potentially dangerous Request.Form value was detected from the client (TenSV=...)" kèm stack trace (`HttpRequestValidationException`). Không tạo bản ghi; không có script thực thi. |
| Mức nghiêm trọng | Minor |
| Ưu tiên | Trung bình |
| Bằng chứng | `Evidence/Screenshots/TC_GR5_25_UI_FAIL.png`, `Evidence/API_Requests/TC_GR5_25_Create_Html_Name_Request.txt`, `Evidence/API_Responses/TC_GR5_25_Create_Html_Name_Response.txt`, tab Repeater "BUG_001 TC_GR5_25 Họ tên có HTML" |
| Môi trường | Commit `1889d00`, IIS Express `http://localhost:39357`, SQL Server 2022 `.\SQL2022`/`QuanLySinhVien`, Chromium (Playwright) và Burp Suite 2026.11.3, 12/12/2026 |

#### BUG_002 – Request sửa gửi đúng danh sách input của tài liệu API (không có `StudentId` trong body) bị từ chối âm thầm: trả lại form, không thông báo lỗi, không cập nhật.

| Mục | Nội dung |
|---|---|
| Defect ID | BUG_002 |
| Test Case | TC_GR6_12 |
| Chức năng | Sửa sinh viên (UC06) – `POST /AdminSinhVien/Edit/{id}` |
| Tiền điều kiện | Đăng nhập Admin; sinh viên 9900001 tồn tại. |
| Các bước tái hiện | 1. Lấy anti-forgery token từ trang Admin. 2. Gửi `POST /AdminSinhVien/Edit/9900001` với body `__RequestVerificationToken`, `TenSV`, `Khoa`, `Gender`, `SoDT`, `Email` hợp lệ (không có `StudentId`), đúng như bảng `docs/04-api/B.md` (Input: `id` (route) + `TenSV`, `Khoa`, `Gender`, `SoDT`, `Email`). |
| Kết quả kỳ vọng | 302 về `/AdminSinhVien`, "Đã cập nhật sinh viên 9900001.", CSDL cập nhật; nếu từ chối thì phải có thông báo lỗi. |
| Kết quả thực tế | HTTP 200 trả lại trang "Sửa sinh viên"; input ẩn `StudentId` mang class `input-validation-error` (lỗi "bắt buộc") nhưng thông báo không hiển thị ở đâu (ValidationSummary chỉ có một `<li>` rỗng bị ẩn); CSDL không đổi. Thêm `StudentId=<id>` vào body thì cập nhật thành công. Qua giao diện không gặp lỗi vì form có sẵn input ẩn `StudentId`. |
| Mức nghiêm trọng | Minor |
| Ưu tiên | Thấp |
| Bằng chứng | `Evidence/API_Requests/TC_GR6_12_Edit_Per_API_Contract_Request.txt`, `Evidence/API_Responses/TC_GR6_12_Edit_Per_API_Contract_Response.txt`, `Evidence/API_Requests/BUG_002_Burp_Repeater_Request.txt`, `Evidence/API_Responses/BUG_002_Burp_Repeater_Response.txt`, tab Repeater "BUG_002 TC_GR6_12 Edit thiếu StudentId" |
| Môi trường | Commit `1889d00`, IIS Express `http://localhost:39357`, SQL Server 2022 `.\SQL2022`/`QuanLySinhVien`, Chromium (Playwright) và Burp Suite 2026.11.3, 12/12/2026 |

## 11.4 Test case bị chặn

| TestcaseID | Mô tả | Lý do |
|---|---|---|
| TC_GR4_11 | Danh sách rỗng hiển thị thông báo "Chưa có sinh viên nào." | Cần CSDL không có sinh viên nào → phải xóa 20 sinh viên seed của CSDL dùng chung. Người phụ trách chọn kiểm thử trên CSDL `QuanLySinhVien` có sẵn, nên không tạo được trạng thái rỗng mà không xóa dữ liệu (Test Plan 6.9). Có thể chạy trên một CSDL kiểm thử riêng tạo từ `01_schema.sql`. |
| TC_GR8_09 | Không có lớp học phần nào hiển thị "Chưa có lớp học phần nào." | Cần CSDL không có lớp học phần nào → phải xóa 6 lớp seed và toàn bộ đăng ký. Người phụ trách chọn kiểm thử trên CSDL `QuanLySinhVien` có sẵn, nên không tạo được trạng thái rỗng mà không xóa dữ liệu (Test Plan 6.9). Có thể chạy trên một CSDL kiểm thử riêng tạo từ `01_schema.sql`. |
| TC_GR10_13 | Không có lớp nào hiển thị "Hiện chưa có lớp học phần nào." | Cần CSDL không có lớp học phần nào (phía sinh viên) → như TC_GR8_09. Người phụ trách chọn kiểm thử trên CSDL `QuanLySinhVien` có sẵn, nên không tạo được trạng thái rỗng mà không xóa dữ liệu (Test Plan 6.9). Có thể chạy trên một CSDL kiểm thử riêng tạo từ `01_schema.sql`. |

## Quan sát không thành lỗi (không làm FAIL test case nào)

| Mã | Test case liên quan | Nội dung |
|---|---|---|
| OBS_01 | TC_GR5_10, TC_GR5_11 | Mã SV không phải số (`abc`) hoặc vượt `int` (`2147483648`) bị từ chối đúng (PASS) nhưng thông báo là tiếng Anh mặc định của ASP.NET: "The value 'abc' is not valid for Mã sinh viên." – trái quy ước "Văn bản hiển thị viết tiếng Việt có dấu" (`AGENTS.md`). Qua giao diện khó gặp vì ô là `type=number`. |
| OBS_02 | TC_GR1_12, TC_GR2_05, TC_GR5_24, TC_GR6_11, TC_GR7_07, TC_GR8_06, TC_GR10_09, TC_GR10_10, TC_GR11_10 | Thiếu anti-forgery token, thiếu/sai kiểu tham số `id`/`classId` → HTTP 500 với trang lỗi chi tiết (stack trace) do chưa cấu hình `customErrors`. Dữ liệu không bị thay đổi (kỳ vọng đạt), nhưng nên có trang lỗi thân thiện (`Views/Shared/Error.cshtml` đã có sẵn). |
| OBS_03 | TC_GR2_04, TC_GR7_06, TC_GR10_11 | Gọi các action chỉ nhận POST bằng GET trả HTTP 404, không thay đổi dữ liệu – đúng quy ước POST cho thao tác thay đổi dữ liệu. |

## 11.5 Tham chiếu bằng chứng

| Loại | Vị trí | Số file |
|---|---|---:|
| Ảnh chụp giao diện | `Evidence/Screenshots/` | 34 |
| HTTP request (đã che cookie/token/mật khẩu) | `Evidence/API_Requests/` | 98 |
| HTTP response | `Evidence/API_Responses/` | 98 |
| Log chạy, snapshot CSDL, nội dung hộp xác nhận | `Evidence/Logs/` | 6 |

Bằng chứng của từng test case nằm ở cột *Bằng chứng* trong `Test Cases/Blackbox_Test_Cases.md` và `Execution_Log.md`. Các file chính:

- Snapshot CSDL trước/sau: `Evidence/Logs/DB_Snapshot_Before.txt`, `Evidence/Logs/DB_Snapshot_After.txt`; kết quả dọn: `Evidence/Logs/Cleanup_Output.txt`.
- Log toàn bộ lần chạy script API (kể cả các lần chạy lỗi script): `Evidence/Logs/API_Run_20261212.log`.
- Hộp xác nhận Xóa/Hủy đăng ký: `Evidence/Logs/Confirm_Dialogs.txt`.
- Kiểm thử đồng thời 8 request (TC_GR10_12): `Evidence/API_Requests/TC_GR10_12_Register_Concurrent_Last_Seat_Request.txt`, `Evidence/API_Responses/TC_GR10_12_Register_Concurrent_Last_Seat_Response.txt`.
- Burp: mọi request của script nằm trong Proxy HTTP history (User-Agent `QLSV-BlackBox-Test/1.0 (<người dùng>)`); 3 tab Repeater dựng sẵn cho BUG_001, BUG_002.

## 11.6 Môi trường thực thi

| Mục | Giá trị |
|---|---|
| Commit được kiểm thử | `1889d0031d3b9bc8bd2c651e8cabae90136509eb` (`main`, "feat: implement student management system (UC01-UC15) (#1)") |
| Nhánh | `main` (mã nguồn ứng dụng); tài liệu kiểm thử ở nhánh `test/blackbox-testing` |
| Frontend URL | `http://localhost:39357` (Razor view do cùng web server render, không có frontend tách riêng) |
| Backend URL | `http://localhost:39357` – IIS Express 10, ASP.NET MVC 5.2.9, .NET Framework 4.7.2, build Debug |
| CSDL | SQL Server 2022 Developer 16.0.1000.6, instance `.\SQL2022`, CSDL `QuanLySinhVien` (dữ liệu seed), collation `Latin1_General_CI_AS` |
| Trình duyệt | Chromium (Playwright build 1255) qua Playwright MCP |
| Burp Suite | Burp Suite 2026.11.3, Proxy `127.0.0.1:8080`, Repeater |
| Công cụ khác | Python 3.13.9 + requests 2.32.5 (gửi request qua Burp Proxy), sqlcmd (ODBC 17) |
| Hệ điều hành | Windows 11 Home Single Language |
| Ngày thực thi | 12/12/2026 (02:17 – 02:40 giờ máy) |

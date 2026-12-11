# Hướng dẫn kiểm thử hộp đen – Quản lý Sinh viên

Quy ước dưới đây áp dụng cho mọi lần thiết kế, thực thi và cập nhật kiểm thử hộp đen trong thư mục `Test/Blackbox Testing/`. Yêu cầu gốc của người phụ trách nằm ở `Test/BlackBox_Testing/BlackBox_Testing_Instruction.txt`.

## 1. Phạm vi kiểm thử

Ứng dụng web ASP.NET MVC 5 (server render HTML, không có SPA/frontend tách riêng), dữ liệu trên SQL Server, đăng nhập bằng OWIN Cookie. Kiểm thử 15 use case ở `Student_Management_System/docs/01-workflows/`:

| Vai trò | Use case |
|---|---|
| Admin, Sinh viên | UC01 Đăng nhập, UC02 Đăng xuất |
| Admin | UC03 Danh sách SV, UC04 Tìm kiếm, UC05 Thêm, UC06 Sửa, UC07 Xóa, UC08 Danh sách lớp, UC09 Sinh viên của lớp |
| Sinh viên | UC10 Xem hồ sơ, UC11 Sửa hồ sơ, UC12 Lớp đang mở, UC13 Đăng ký, UC14 Hủy đăng ký, UC15 Lớp đã đăng ký |

"API" của hệ thống là các action MVC liệt kê ở `docs/04-api/` (GET trả HTML, POST form `application/x-www-form-urlencoded` có `__RequestVerificationToken`, kết quả trả bằng Redirect + `TempData`). Kiểm thử API = gửi HTTP request trực tiếp qua Burp và đọc HTML/redirect trả về.

Ngoài phạm vi: kiểm thử hộp trắng (đã có ở nhánh `test/p0-white-box-unit-tests`), kiểm thử hiệu năng/tải, pentest chuyên sâu, kiểm thử trình duyệt khác Chromium, giao diện di động.

## 2. Nguyên tắc

- Kết quả kỳ vọng chỉ lấy từ tài liệu: `README.md`, `AGENTS.md`, `docs/01-workflows`, `docs/02-ui-spec`, `docs/04-api`, lược đồ `Database/01_schema.sql`. Không tự đặt quy tắc nghiệp vụ.
- Mã nguồn chỉ đọc để biết cấu trúc (URL, tên trường form); không dùng mã nguồn làm căn cứ PASS.
- CSDL (`sqlcmd`) chỉ dùng làm bằng chứng phụ để xác nhận dữ liệu đã lưu/không đổi.
- Không sửa mã nguồn ứng dụng. Lỗi tìm thấy được ghi thành defect, không vá.
- Kiểm thử trên CSDL `QuanLySinhVien` local (người dùng đã đồng ý). Không xóa/reset CSDL; chỉ tạo dữ liệu kiểm thử riêng (`99000xx`, lớp tạm `9901`) và dọn đúng các dòng đó sau khi chạy.

## 3. Kỹ thuật kiểm thử đã chọn

| Ký hiệu | Kỹ thuật | Dùng cho |
|---|---|---|
| EP | Phân vùng tương đương | SĐT, Email, mã SV, từ khóa tìm kiếm, mã lớp |
| BVA | Phân tích giá trị biên | Họ tên ≤100, Khoa ≤10, Email ≤100, SĐT 9–15 số, mật khẩu ≥6, mã SV ≥1 và ≤ int max, sĩ số lớp (chỗ cuối) |
| DT | Bảng quyết định | Vai trò × trang/thao tác; đăng nhập (tồn tại × đúng mật khẩu × vai trò); đăng ký (lớp tồn tại × đã đăng ký × còn chỗ) |
| ST | Chuyển trạng thái | Phiên (chưa đăng nhập ↔ đã đăng nhập), đăng ký (chưa ĐK → đã ĐK → hủy → ĐK lại), lớp (còn chỗ → đầy), sinh viên (tồn tại → đã xóa) |
| UC | Ca sử dụng | Luồng chính của từng UC và luồng đầu – cuối giữa 2 vai trò |
| EG | Đoán lỗi | Thiếu token, sửa request (StudentId, classId), gửi lại request, sai kiểu tham số, ký tự đặc biệt, HTML trong dữ liệu |
| API | API hộp đen | Mã trạng thái, Location redirect, thông báo `TempData`, lỗi validation, dữ liệu lưu |

## 4. Quy ước đặt tên Test Group

`GR_01` … `GR_12`, mỗi nhóm đúng một chức năng hoặc một UC gần nhau (xem `Test Cases/Blackbox_Test_Cases.md`). Không gộp chức năng không liên quan. Thêm nhóm mới thì đánh số tiếp, không đánh lại.

## 5. Quy ước đặt tên Test Case

`TC_GR<n>_<số thứ tự 2 chữ số>`, trong đó `<n>` là số của nhóm cha không có số 0 đứng đầu: `GR_01` → `TC_GR1_01`, `GR_10` → `TC_GR10_01`. ID không bao giờ dùng lại cho test case khác, không đổi ID sau khi đã thực thi; test case bỏ đi thì giữ ID và ghi lý do.

## 6. Định dạng tài liệu Test Case

- Nguồn: `Test Execution/Scripts/tc_defs.py`. File `Test Cases/Blackbox_Test_Cases.md` sinh bằng `python gen_docs.py`, không sửa tay.
- Bảng chính đúng các cột: `Test GR | Mô tả | TestcaseID | Mô tả Test Case | Đầu vào | Kết quả kỳ vọng | Kết quả thực tế`.
- Dưới mỗi nhóm có bảng *Thông tin bổ sung*: kỹ thuật, ưu tiên, cách thực thi, nguồn yêu cầu, trạng thái, bằng chứng, Defect ID.
- Mật khẩu mẫu ghi là `<MK_ADMIN>`, `<MK_SV>` (giá trị ở README), không chép vào tài liệu.

## 7. Quy tắc thực thi

1. Môi trường: `http://localhost:39357` (IIS Express), CSDL `.\SQL2022` / `QuanLySinhVien`, Burp Proxy `127.0.0.1:8080`.
2. Chụp trạng thái CSDL trước khi chạy (`Evidence/Logs/DB_Snapshot_Before.txt`).
3. Chạy theo thứ tự trong Test Plan mục 6.10 (các nhóm phụ thuộc dữ liệu của nhau).
4. Test case `API`: chạy bằng `Test Execution/Scripts/run_api_tests.py`. Script gửi mọi request **qua Burp Proxy** (có trong HTTP history), lấy token từ form thật, kiểm tra response và CSDL rồi ghi kết quả. Các request cần chỉnh tay được mở thêm trong Burp Repeater.
5. Test case `UI`: chạy trên trình duyệt Chromium qua Playwright, quan sát snapshot/ảnh chụp, đối chiếu CSDL khi cần.
6. Mỗi test case ghi: kết quả thực tế mô tả điều đã quan sát (mã HTTP, Location, thông báo, giá trị CSDL), trạng thái, bằng chứng.
7. Cuối cùng chạy dọn dữ liệu (mục 6.6 Test Plan) và chụp lại CSDL (`DB_Snapshot_After.txt`).

## 8. Thu thập bằng chứng

- Ảnh: `Evidence/Screenshots/TC_GRx_yy_<STATUS>.png`.
- Request/response: `Evidence/API_Requests/TC_GRx_yy_<mô tả>_Request.txt`, `Evidence/API_Responses/TC_GRx_yy_<mô tả>_Response.txt`.
- Log chạy, snapshot CSDL: `Evidence/Logs/`.
- Che (redact) cookie `QLSV.Auth`, `__RequestVerificationToken`, `ASP.NET_SessionId` và mọi mật khẩu thật thành `[REDACTED]`; giữ lại tên header/field để hiểu request.
- Không tạo ảnh giả, không sửa response.

## 9. Tiêu chí trạng thái

| Trạng thái | Khi nào |
|---|---|
| PASS | Mọi điểm trong *Kết quả kỳ vọng* đều quan sát được thật (response/ảnh/CSDL). |
| FAIL | Ít nhất một điểm khác kỳ vọng. Ghi rõ điểm khác. |
| BLOCKED | Không thể tạo tiền điều kiện mà không vi phạm ràng buộc an toàn dữ liệu, hoặc môi trường lỗi. |
| NOT RUN | Chưa chạy. |
| NEEDS CLARIFICATION | Tài liệu không đủ để kết luận đúng/sai; ghi câu hỏi cụ thể. |

Không PASS chỉ vì trang tải được, chỉ vì mã HTTP 200/302, hoặc vì suy ra từ mã nguồn.

## 10. Báo cáo lỗi

Mỗi FAIL có một defect `BUG_001`, `BUG_002`, … trong `Test Execution/Test_Execution_Report.md` và `Final Report/Blackbox_Test_Report.md`, gồm: Defect ID, Test Case ID, chức năng, tóm tắt, tiền điều kiện, các bước tái hiện, kỳ vọng, thực tế, mức nghiêm trọng (Critical/Major/Minor/Trivial), ưu tiên, bằng chứng, môi trường.

## 11. Cập nhật tài liệu

- Đổi test case: sửa `tc_defs.py`, chạy lại `gen_docs.py`.
- Kết quả: `Actual_Results/results.json` (script API ghi tự động, kết quả UI ghi bằng `record_result.py`), sau đó chạy lại `gen_docs.py`.
- `Execution_Log.md` ghi theo thời gian từng đợt chạy.
- Chạy lại sau khi sửa lỗi: giữ ID, ghi kết quả mới kèm ngày chạy lại.

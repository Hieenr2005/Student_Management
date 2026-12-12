# Nhật ký thực thi kiểm thử hộp đen

Sinh bằng `Test Execution/Scripts/gen_reports.py` từ `Actual_Results/results.json`. Log chi tiết từng request của script API: `Evidence/Logs/API_Run_20261212.log`.

## Sự kiện trong quá trình chạy

| Giờ | Ghi chú |
|---|---|
| 02:17 | Snapshot CSDL trước khi chạy: 20 SinhVien, 21 TaiKhoan, 6 LopHocPhan, 9 DangKyHocPhan, 3 GiangVien – khớp `02_seed.sql` (`Evidence/Logs/DB_Snapshot_Before.txt`). |
| 02:18 | Lần chạy API GR_01–GR_03 đầu tiên: script so `Location` tuyệt đối của OWIN (`http://localhost:39357/Account/Login?...`) với đường dẫn tương đối → TC_GR1_08 BLOCKED, TC_GR2_03, TC_GR3_01…08 FAIL giả. Sửa hàm `loc()` chuẩn hóa URL, chạy lại toàn bộ; kết quả ghi nhận là của lần chạy lại. |
| 02:21 | TC_GR5_01: lần bấm "Lưu" đầu tiên (ngay sau khi form báo lỗi bắt buộc) không gửi form. Tái hiện có kiểm soát (9900040–9900043): do Playwright `fill()` không phát `keyup` nên dòng lỗi cũ chỉ biến mất khi click làm nút dịch chỗ; gõ bàn phím như người dùng thì gửi ngay lần đầu → hiện tượng công cụ, không ghi lỗi. Các form sau nhập bằng bàn phím. |
| 02:23 | Helper sqlcmd làm hỏng tiếng Việt khi đọc stdout (`Nguy?n`); chuyển sang ghi file `-o`. Các kết quả trước đó chỉ so mã số nên không bị ảnh hưởng; ghi lại `TC_GR5_01_DB_Check.txt`. |
| 02:25 | TC_GR5_25 FAIL (HTTP 500 request validation) – tái hiện thêm trên giao diện → BUG_001. |
| 02:27 | Lần chạy GR_06 đầu gửi POST Edit đúng danh sách input của `docs/04-api/B.md` (không có `StudentId`) → TC_GR6_04, TC_GR6_09 nhận lại form không thông báo. Tách thành test case mới TC_GR6_12 (→ BUG_002); chạy lại TC_GR6_04…09 với input ẩn `StudentId` như form thật. TC_GR6_08 chạy lần 3 từ trạng thái sạch vì lần 2 bắt đầu khi họ tên đã là giá trị đích. |
| 02:28 | GR_07: công cụ chụp màn hình tự chấp nhận hộp xác nhận đang chờ → 9900002 bị xóa (thành kết quả TC_GR7_03). TC_GR7_02 (Cancel) chạy lại trên 9900004 bằng `browser_handle_dialog(accept=false)`. |
| 02:29–02:33 | Tab Playwright ngừng nhận mọi sự kiện chuột/bàn phím sau khi sinh viên đăng nhập (JS `dispatchEvent` vẫn chạy; tab mới cùng trang hoạt động bình thường) → lỗi môi trường trình duyệt. Từ đây mỗi lần đăng nhập trên giao diện mở tab mới. Chạy lại TC_GR9_01/03/04/14. |
| 02:34 | TC_GR9_02 BLOCKED lần đầu do script dùng sai mật khẩu của 9900004 (đặt `abc123` ở TC_GR5_04). Sửa, chạy lại. |
| 02:36 | TC_GR11_05 FAIL giả do script so `row[-1]` thay vì `row[0][-1]`; sửa, chạy lại khi 2210001 lại chưa đăng ký 102. |
| 02:38 | Xác nhận lại BUG_002 trực tiếp bằng Burp; tạo 3 tab Repeater (BUG_001, BUG_002, đối chứng BUG_002). |
| 02:39 | Dọn dữ liệu (`cleanup.sql`), snapshot sau (`DB_Snapshot_After.txt`) trùng snapshot trước (trừ thời điểm). Riêng ngày đăng ký của (2210001, 102) là ngày chạy lại vì lượt này bị hủy/đăng ký lại trong GR_11. |

## Kết quả từng test case (lần chạy được ghi nhận)

| Thời điểm | TestcaseID | Cách chạy | Trạng thái | Bằng chứng |
|---|---|---|---|---|
| 2026-12-12 02:18:29 | TC_GR1_03 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR1_03_Wrong_Password_Request.txt`<br>`Evidence/API_Responses/TC_GR1_03_Wrong_Password_Response.txt` |
| 2026-12-12 02:18:29 | TC_GR1_04 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR1_04_Unknown_User_Request.txt`<br>`Evidence/API_Responses/TC_GR1_04_Unknown_User_Response.txt` |
| 2026-12-12 02:18:30 | TC_GR1_07 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR1_07_Empty_Fields_Server_Request.txt`<br>`Evidence/API_Responses/TC_GR1_07_Empty_Fields_Server_Response.txt` |
| 2026-12-12 02:18:38 | TC_GR1_08 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR1_08_ReturnUrl_Internal_Request.txt`<br>`Evidence/API_Responses/TC_GR1_08_ReturnUrl_Internal_Response.txt` |
| 2026-12-12 02:18:39 | TC_GR1_09 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR1_09_ReturnUrl_External_Request.txt`<br>`Evidence/API_Responses/TC_GR1_09_ReturnUrl_External_Response.txt` |
| 2026-12-12 02:18:40 | TC_GR1_10 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR1_10_Login_When_Logged_In_Request.txt`<br>`Evidence/API_Responses/TC_GR1_10_Login_When_Logged_In_Response.txt` |
| 2026-12-12 02:18:40 | TC_GR1_11 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR1_11_Root_Url_Request.txt`<br>`Evidence/API_Responses/TC_GR1_11_Root_Url_Response.txt` |
| 2026-12-12 02:18:40 | TC_GR1_12 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR1_12_Login_No_Token_Request.txt`<br>`Evidence/API_Responses/TC_GR1_12_Login_No_Token_Response.txt` |
| 2026-12-12 02:18:40 | TC_GR1_13 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR1_13_SQL_Like_Input_Request.txt`<br>`Evidence/API_Responses/TC_GR1_13_SQL_Like_Input_Response.txt` |
| 2026-12-12 02:18:43 | TC_GR2_02 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR2_02_Logout_Student_Request.txt`<br>`Evidence/API_Responses/TC_GR2_02_Logout_Student_Response.txt` |
| 2026-12-12 02:18:43 | TC_GR2_03 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR2_03_Access_After_Logout_Request.txt`<br>`Evidence/API_Responses/TC_GR2_03_Access_After_Logout_Response.txt` |
| 2026-12-12 02:18:44 | TC_GR2_04 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR2_04_Logout_Via_GET_Request.txt`<br>`Evidence/API_Responses/TC_GR2_04_Logout_Via_GET_Response.txt` |
| 2026-12-12 02:18:45 | TC_GR2_05 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR2_05_Logout_No_Token_Request.txt`<br>`Evidence/API_Responses/TC_GR2_05_Logout_No_Token_Response.txt` |
| 2026-12-12 02:18:45 | TC_GR3_01 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR3_01_Anon_AdminSinhVien_Request.txt`<br>`Evidence/API_Responses/TC_GR3_01_Anon_AdminSinhVien_Response.txt` |
| 2026-12-12 02:18:46 | TC_GR3_02 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR3_02_Anon_Admin_Class_Pages_Request.txt`<br>`Evidence/API_Responses/TC_GR3_02_Anon_Admin_Class_Pages_Response.txt` |
| 2026-12-12 02:18:46 | TC_GR3_03 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR3_03_Anon_Student_Pages_Request.txt`<br>`Evidence/API_Responses/TC_GR3_03_Anon_Student_Pages_Response.txt` |
| 2026-12-12 02:18:46 | TC_GR3_04 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR3_04_Anon_Register_POST_Request.txt`<br>`Evidence/API_Responses/TC_GR3_04_Anon_Register_POST_Response.txt` |
| 2026-12-12 02:18:47 | TC_GR3_05 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR3_05_Student_Admin_Pages_Request.txt`<br>`Evidence/API_Responses/TC_GR3_05_Student_Admin_Pages_Response.txt` |
| 2026-12-12 02:18:47 | TC_GR3_06 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR3_06_Student_Delete_POST_Request.txt`<br>`Evidence/API_Responses/TC_GR3_06_Student_Delete_POST_Response.txt` |
| 2026-12-12 02:18:48 | TC_GR3_07 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR3_07_Admin_Student_Pages_Request.txt`<br>`Evidence/API_Responses/TC_GR3_07_Admin_Student_Pages_Response.txt` |
| 2026-12-12 02:18:48 | TC_GR3_08 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR3_08_Admin_Register_POST_Request.txt`<br>`Evidence/API_Responses/TC_GR3_08_Admin_Register_POST_Response.txt` |
| 2026-12-12 02:19:58 | TC_GR1_05 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR1_05_PASS.png` |
| 2026-12-12 02:20:00 | TC_GR1_06 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR1_06_PASS.png` |
| 2026-12-12 02:20:01 | TC_GR1_01 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR1_01_PASS.png` |
| 2026-12-12 02:20:03 | TC_GR2_01 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR2_01_PASS.png` |
| 2026-12-12 02:20:04 | TC_GR1_02 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR1_02_PASS.png` |
| 2026-12-12 02:20:05 | TC_GR3_09 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR1_01_PASS.png`<br>`Evidence/Screenshots/TC_GR1_02_PASS.png` |
| 2026-12-12 02:20:13 | TC_GR4_02 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR4_02_Search_Exact_Id_Request.txt`<br>`Evidence/API_Responses/TC_GR4_02_Search_Exact_Id_Response.txt` |
| 2026-12-12 02:20:14 | TC_GR4_03 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR4_03_Search_Partial_Id_Request.txt`<br>`Evidence/API_Responses/TC_GR4_03_Search_Partial_Id_Response.txt` |
| 2026-12-12 02:20:15 | TC_GR4_04 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR4_04_Search_Name_Request.txt`<br>`Evidence/API_Responses/TC_GR4_04_Search_Name_Response.txt` |
| 2026-12-12 02:20:15 | TC_GR4_05 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR4_05_Search_Khoa_Request.txt`<br>`Evidence/API_Responses/TC_GR4_05_Search_Khoa_Response.txt` |
| 2026-12-12 02:20:15 | TC_GR4_06 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR4_06_Search_Case_Insensitive_Request.txt`<br>`Evidence/API_Responses/TC_GR4_06_Search_Case_Insensitive_Response.txt` |
| 2026-12-12 02:20:16 | TC_GR4_07 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR4_07_Search_Whitespace_Request.txt`<br>`Evidence/API_Responses/TC_GR4_07_Search_Whitespace_Response.txt` |
| 2026-12-12 02:20:16 | TC_GR4_08 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR4_08_Search_No_Result_Request.txt`<br>`Evidence/API_Responses/TC_GR4_08_Search_No_Result_Response.txt` |
| 2026-12-12 02:20:17 | TC_GR4_10 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR4_10_Search_Special_Chars_Request.txt`<br>`Evidence/API_Responses/TC_GR4_10_Search_Special_Chars_Response.txt` |
| 2026-12-12 02:20:43 | TC_GR4_01 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR4_01_PASS.png` |
| 2026-12-12 02:20:45 | TC_GR4_09 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR4_09_PASS.png`<br>`Evidence/Screenshots/TC_GR4_09_clear_PASS.png` |
| 2026-12-12 02:20:46 | TC_GR4_11 | Trình duyệt | BLOCKED | — |
| 2026-12-12 02:23:30 | TC_GR5_06 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR5_06_PASS.png` |
| 2026-12-12 02:23:32 | TC_GR5_01 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR5_01_form_PASS.png`<br>`Evidence/Screenshots/TC_GR5_01_list_PASS.png`<br>`Evidence/Logs/TC_GR5_01_DB_Check.txt` |
| 2026-12-12 02:23:35 | TC_GR5_02 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_02_Create_Required_Only_Request.txt`<br>`Evidence/API_Responses/TC_GR5_02_Create_Required_Only_Response.txt` |
| 2026-12-12 02:23:36 | TC_GR5_03 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_03_Login_New_Account_Request.txt`<br>`Evidence/API_Responses/TC_GR5_03_Login_New_Account_Response.txt` |
| 2026-12-12 02:23:39 | TC_GR5_04 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_04_Create_Valid_Boundaries_Low_Request.txt`<br>`Evidence/API_Responses/TC_GR5_04_Create_Valid_Boundaries_Low_Response.txt` |
| 2026-12-12 02:23:41 | TC_GR5_05 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_05_Create_Valid_Boundaries_High_Request.txt`<br>`Evidence/API_Responses/TC_GR5_05_Create_Valid_Boundaries_High_Response.txt` |
| 2026-12-12 02:23:42 | TC_GR5_07 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_07_Create_Empty_Server_Request.txt`<br>`Evidence/API_Responses/TC_GR5_07_Create_Empty_Server_Response.txt` |
| 2026-12-12 02:23:43 | TC_GR5_08 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_08_Create_Id_Zero_Request.txt`<br>`Evidence/API_Responses/TC_GR5_08_Create_Id_Zero_Response.txt` |
| 2026-12-12 02:23:44 | TC_GR5_09 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_09_Create_Id_Negative_Request.txt`<br>`Evidence/API_Responses/TC_GR5_09_Create_Id_Negative_Response.txt` |
| 2026-12-12 02:23:45 | TC_GR5_10 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_10_Create_Id_NonNumeric_Request.txt`<br>`Evidence/API_Responses/TC_GR5_10_Create_Id_NonNumeric_Response.txt` |
| 2026-12-12 02:23:46 | TC_GR5_11 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_11_Create_Id_Overflow_Request.txt`<br>`Evidence/API_Responses/TC_GR5_11_Create_Id_Overflow_Response.txt` |
| 2026-12-12 02:23:46 | TC_GR5_12 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_12_Create_Name_101_Request.txt`<br>`Evidence/API_Responses/TC_GR5_12_Create_Name_101_Response.txt` |
| 2026-12-12 02:23:47 | TC_GR5_13 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_13_Create_Khoa_11_Request.txt`<br>`Evidence/API_Responses/TC_GR5_13_Create_Khoa_11_Response.txt` |
| 2026-12-12 02:23:47 | TC_GR5_14 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_14_Create_Phone_8_Request.txt`<br>`Evidence/API_Responses/TC_GR5_14_Create_Phone_8_Response.txt` |
| 2026-12-12 02:23:48 | TC_GR5_15 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_15_Create_Phone_16_Request.txt`<br>`Evidence/API_Responses/TC_GR5_15_Create_Phone_16_Response.txt` |
| 2026-12-12 02:23:49 | TC_GR5_16 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_16_Create_Phone_NonDigit_Request.txt`<br>`Evidence/API_Responses/TC_GR5_16_Create_Phone_NonDigit_Response.txt` |
| 2026-12-12 02:23:50 | TC_GR5_17 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_17_Create_Email_Invalid_Request.txt`<br>`Evidence/API_Responses/TC_GR5_17_Create_Email_Invalid_Response.txt` |
| 2026-12-12 02:23:51 | TC_GR5_18 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_18_Create_Email_101_Request.txt`<br>`Evidence/API_Responses/TC_GR5_18_Create_Email_101_Response.txt` |
| 2026-12-12 02:23:52 | TC_GR5_19 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_19_Create_Password_5_Request.txt`<br>`Evidence/API_Responses/TC_GR5_19_Create_Password_5_Response.txt` |
| 2026-12-12 02:23:53 | TC_GR5_20 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_20_Create_Duplicate_Id_Request.txt`<br>`Evidence/API_Responses/TC_GR5_20_Create_Duplicate_Id_Response.txt` |
| 2026-12-12 02:23:54 | TC_GR5_21 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_21_Create_Duplicate_Username_Request.txt`<br>`Evidence/API_Responses/TC_GR5_21_Create_Duplicate_Username_Response.txt` |
| 2026-12-12 02:23:54 | TC_GR5_24 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR5_24_Create_No_Token_Request.txt`<br>`Evidence/API_Responses/TC_GR5_24_Create_No_Token_Response.txt` |
| 2026-12-12 02:24:46 | TC_GR5_25 | HTTP qua Burp | FAIL | `Evidence/API_Requests/TC_GR5_25_Create_Html_Name_Request.txt`<br>`Evidence/API_Responses/TC_GR5_25_Create_Html_Name_Response.txt`<br>`Evidence/Screenshots/TC_GR5_25_UI_FAIL.png` |
| 2026-12-12 02:25:21 | TC_GR5_22 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR5_22_PASS.png` |
| 2026-12-12 02:25:22 | TC_GR5_23 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR5_23_PASS.png` |
| 2026-12-12 02:26:04 | TC_GR6_01 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR6_01_PASS.png` |
| 2026-12-12 02:26:05 | TC_GR6_02 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR6_02_PASS.png` |
| 2026-12-12 02:26:06 | TC_GR6_03 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR6_03_Edit_Get_NotFound_Request.txt`<br>`Evidence/API_Responses/TC_GR6_03_Edit_Get_NotFound_Response.txt` |
| 2026-12-12 02:26:12 | TC_GR6_11 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR6_11_Edit_Id_NonNumeric_Request.txt`<br>`Evidence/API_Responses/TC_GR6_11_Edit_Id_NonNumeric_Response.txt` |
| 2026-12-12 02:27:01 | TC_GR6_04 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR6_04_Edit_Post_NotFound_Request.txt`<br>`Evidence/API_Responses/TC_GR6_04_Edit_Post_NotFound_Response.txt` |
| 2026-12-12 02:27:02 | TC_GR6_05 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR6_05_Edit_Phone_Invalid_Request.txt`<br>`Evidence/API_Responses/TC_GR6_05_Edit_Phone_Invalid_Response.txt` |
| 2026-12-12 02:27:03 | TC_GR6_06 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR6_06_Edit_Name_Empty_Request.txt`<br>`Evidence/API_Responses/TC_GR6_06_Edit_Name_Empty_Response.txt` |
| 2026-12-12 02:27:03 | TC_GR6_07 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR6_07_Edit_Email_Invalid_Request.txt`<br>`Evidence/API_Responses/TC_GR6_07_Edit_Email_Invalid_Response.txt` |
| 2026-12-12 02:27:05 | TC_GR6_09 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR6_09_Edit_Clear_Optional_Request.txt`<br>`Evidence/API_Responses/TC_GR6_09_Edit_Clear_Optional_Response.txt` |
| 2026-12-12 02:27:06 | TC_GR6_12 | HTTP qua Burp | FAIL | `Evidence/API_Requests/TC_GR6_12_Edit_Per_API_Contract_Request.txt`<br>`Evidence/API_Responses/TC_GR6_12_Edit_Per_API_Contract_Response.txt`<br>`Evidence/API_Requests/BUG_002_Burp_Repeater_Request.txt`<br>`Evidence/API_Responses/BUG_002_Burp_Repeater_Response.txt` |
| 2026-12-12 02:27:21 | TC_GR6_08 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR6_08_Edit_Tamper_StudentId_Request.txt`<br>`Evidence/API_Responses/TC_GR6_08_Edit_Tamper_StudentId_Response.txt` |
| 2026-12-12 02:28:49 | TC_GR6_10 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR6_10_PASS.png` |
| 2026-12-12 02:28:50 | TC_GR7_01 | Trình duyệt | PASS | `Evidence/Logs/Confirm_Dialogs.txt` |
| 2026-12-12 02:28:51 | TC_GR7_02 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR7_02_PASS.png`<br>`Evidence/Logs/Confirm_Dialogs.txt` |
| 2026-12-12 02:28:51 | TC_GR7_03 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR7_03_PASS.png`<br>`Evidence/Logs/Confirm_Dialogs.txt` |
| 2026-12-12 02:28:52 | TC_GR7_04 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR7_04_Login_Deleted_Account_Request.txt`<br>`Evidence/API_Responses/TC_GR7_04_Login_Deleted_Account_Response.txt` |
| 2026-12-12 02:28:53 | TC_GR7_05 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR7_05_Delete_Replay_Request.txt`<br>`Evidence/API_Responses/TC_GR7_05_Delete_Replay_Response.txt` |
| 2026-12-12 02:28:53 | TC_GR7_06 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR7_06_Delete_Via_GET_Request.txt`<br>`Evidence/API_Responses/TC_GR7_06_Delete_Via_GET_Response.txt` |
| 2026-12-12 02:28:53 | TC_GR7_07 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR7_07_Delete_No_Token_Request.txt`<br>`Evidence/API_Responses/TC_GR7_07_Delete_No_Token_Response.txt` |
| 2026-12-12 02:33:39 | TC_GR9_01 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR9_01_PASS.png` |
| 2026-12-12 02:33:40 | TC_GR9_03 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR9_03_PASS.png` |
| 2026-12-12 02:33:41 | TC_GR9_04 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR9_04_PASS.png` |
| 2026-12-12 02:33:42 | TC_GR9_14 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR9_14_PASS.png` |
| 2026-12-12 02:33:44 | TC_GR9_05 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR9_05_Profile_Phone_9_Request.txt`<br>`Evidence/API_Responses/TC_GR9_05_Profile_Phone_9_Response.txt` |
| 2026-12-12 02:33:44 | TC_GR9_06 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR9_06_Profile_Phone_15_Request.txt`<br>`Evidence/API_Responses/TC_GR9_06_Profile_Phone_15_Response.txt` |
| 2026-12-12 02:33:45 | TC_GR9_07 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR9_07_Profile_Phone_8_Request.txt`<br>`Evidence/API_Responses/TC_GR9_07_Profile_Phone_8_Response.txt` |
| 2026-12-12 02:33:46 | TC_GR9_08 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR9_08_Profile_Phone_16_Request.txt`<br>`Evidence/API_Responses/TC_GR9_08_Profile_Phone_16_Response.txt` |
| 2026-12-12 02:33:47 | TC_GR9_09 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR9_09_Profile_Phone_Letters_Request.txt`<br>`Evidence/API_Responses/TC_GR9_09_Profile_Phone_Letters_Response.txt` |
| 2026-12-12 02:33:47 | TC_GR9_10 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR9_10_Profile_Email_Invalid_Request.txt`<br>`Evidence/API_Responses/TC_GR9_10_Profile_Email_Invalid_Response.txt` |
| 2026-12-12 02:33:48 | TC_GR9_11 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR9_11_Profile_Email_101_Request.txt`<br>`Evidence/API_Responses/TC_GR9_11_Profile_Email_101_Response.txt` |
| 2026-12-12 02:33:49 | TC_GR9_12 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR9_12_Profile_Tamper_Request.txt`<br>`Evidence/API_Responses/TC_GR9_12_Profile_Tamper_Response.txt` |
| 2026-12-12 02:33:50 | TC_GR9_13 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR9_13_Profile_Clear_Request.txt`<br>`Evidence/API_Responses/TC_GR9_13_Profile_Clear_Response.txt` |
| 2026-12-12 02:33:51 | TC_GR9_15 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR9_15_Profile_Deleted_While_Logged_In_Request.txt`<br>`Evidence/API_Responses/TC_GR9_15_Profile_Deleted_While_Logged_In_Response.txt` |
| 2026-12-12 02:34:02 | TC_GR9_02 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR9_02_Profile_Empty_Fields_Request.txt`<br>`Evidence/API_Responses/TC_GR9_02_Profile_Empty_Fields_Response.txt` |
| 2026-12-12 02:34:43 | TC_GR10_01 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR10_01_PASS.png` |
| 2026-12-12 02:34:43 | TC_GR10_02 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR10_02_before_PASS.png`<br>`Evidence/Screenshots/TC_GR10_02_PASS.png` |
| 2026-12-12 02:34:46 | TC_GR10_03 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR10_03_Register_Duplicate_Request.txt`<br>`Evidence/API_Responses/TC_GR10_03_Register_Duplicate_Response.txt` |
| 2026-12-12 02:34:47 | TC_GR10_04 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR10_04_Register_NotFound_Request.txt`<br>`Evidence/API_Responses/TC_GR10_04_Register_NotFound_Response.txt` |
| 2026-12-12 02:34:48 | TC_GR10_05 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR10_05_Register_Last_Seat_Request.txt`<br>`Evidence/API_Responses/TC_GR10_05_Register_Last_Seat_Response.txt` |
| 2026-12-12 02:35:06 | TC_GR10_06 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR10_06_PASS.png` |
| 2026-12-12 02:35:08 | TC_GR10_07 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR10_07_Register_Full_Class_Request.txt`<br>`Evidence/API_Responses/TC_GR10_07_Register_Full_Class_Response.txt` |
| 2026-12-12 02:35:08 | TC_GR10_08 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR10_08_Register_Tamper_StudentId_Request.txt`<br>`Evidence/API_Responses/TC_GR10_08_Register_Tamper_StudentId_Response.txt` |
| 2026-12-12 02:35:10 | TC_GR10_09 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR10_09_Register_Bad_ClassId_Request.txt`<br>`Evidence/API_Responses/TC_GR10_09_Register_Bad_ClassId_Response.txt` |
| 2026-12-12 02:35:10 | TC_GR10_10 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR10_10_Register_No_Token_Request.txt`<br>`Evidence/API_Responses/TC_GR10_10_Register_No_Token_Response.txt` |
| 2026-12-12 02:35:11 | TC_GR10_11 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR10_11_Register_Via_GET_Request.txt`<br>`Evidence/API_Responses/TC_GR10_11_Register_Via_GET_Response.txt` |
| 2026-12-12 02:35:14 | TC_GR10_12 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR10_12_Register_Concurrent_Last_Seat_Request.txt`<br>`Evidence/API_Responses/TC_GR10_12_Register_Concurrent_Last_Seat_Response.txt` |
| 2026-12-12 02:35:32 | TC_GR10_13 | Trình duyệt | BLOCKED | — |
| 2026-12-12 02:36:25 | TC_GR11_01 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR11_01_PASS.png` |
| 2026-12-12 02:36:26 | TC_GR11_02 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR11_02_PASS.png` |
| 2026-12-12 02:36:27 | TC_GR11_03 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR11_03_PASS.png`<br>`Evidence/Logs/Confirm_Dialogs.txt` |
| 2026-12-12 02:36:28 | TC_GR11_04 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR11_04_PASS.png`<br>`Evidence/Logs/Confirm_Dialogs.txt` |
| 2026-12-12 02:36:30 | TC_GR11_06 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR11_06_Cancel_Not_Registered_Request.txt`<br>`Evidence/API_Responses/TC_GR11_06_Cancel_Not_Registered_Response.txt` |
| 2026-12-12 02:36:30 | TC_GR11_07 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR11_07_Cancel_Tamper_StudentId_Request.txt`<br>`Evidence/API_Responses/TC_GR11_07_Cancel_Tamper_StudentId_Response.txt` |
| 2026-12-12 02:36:31 | TC_GR11_08 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR11_08_Cancel_Twice_Request.txt`<br>`Evidence/API_Responses/TC_GR11_08_Cancel_Twice_Response.txt` |
| 2026-12-12 02:36:31 | TC_GR11_09 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR11_09_Cancel_NotFound_Class_Request.txt`<br>`Evidence/API_Responses/TC_GR11_09_Cancel_NotFound_Class_Response.txt` |
| 2026-12-12 02:36:31 | TC_GR11_10 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR11_10_Cancel_No_Token_Request.txt`<br>`Evidence/API_Responses/TC_GR11_10_Cancel_No_Token_Response.txt` |
| 2026-12-12 02:36:56 | TC_GR11_05 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR11_05_Reregister_After_Cancel_Request.txt`<br>`Evidence/API_Responses/TC_GR11_05_Reregister_After_Cancel_Response.txt` |
| 2026-12-12 02:37:32 | TC_GR8_01 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR8_01_PASS.png` |
| 2026-12-12 02:37:33 | TC_GR8_08 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR8_08_PASS.png` |
| 2026-12-12 02:37:34 | TC_GR8_07 | Trình duyệt | PASS | `Evidence/Screenshots/TC_GR8_07_PASS.png` |
| 2026-12-12 02:37:35 | TC_GR8_02 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR8_02_Class_No_Lecturer_Request.txt`<br>`Evidence/API_Responses/TC_GR8_02_Class_No_Lecturer_Response.txt` |
| 2026-12-12 02:37:35 | TC_GR8_03 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR8_03_Class_Students_101_Request.txt`<br>`Evidence/API_Responses/TC_GR8_03_Class_Students_101_Response.txt` |
| 2026-12-12 02:37:36 | TC_GR8_04 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR8_04_Class_No_Students_Request.txt`<br>`Evidence/API_Responses/TC_GR8_04_Class_No_Students_Response.txt` |
| 2026-12-12 02:37:36 | TC_GR8_05 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR8_05_Class_NotFound_Request.txt`<br>`Evidence/API_Responses/TC_GR8_05_Class_NotFound_Response.txt` |
| 2026-12-12 02:37:36 | TC_GR8_06 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR8_06_Class_Id_NonNumeric_Request.txt`<br>`Evidence/API_Responses/TC_GR8_06_Class_Id_NonNumeric_Response.txt` |
| 2026-12-12 02:37:37 | TC_GR8_09 | Trình duyệt | BLOCKED | — |
| 2026-12-12 02:37:46 | TC_GR12_01 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR12_01_E2E_Student_Lifecycle_Request.txt`<br>`Evidence/API_Responses/TC_GR12_01_E2E_Student_Lifecycle_Response.txt` |
| 2026-12-12 02:37:47 | TC_GR12_02 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR12_02_E2E_Profile_To_Admin_Request.txt`<br>`Evidence/API_Responses/TC_GR12_02_E2E_Profile_To_Admin_Response.txt` |
| 2026-12-12 02:37:47 | TC_GR12_03 | HTTP qua Burp | PASS | `Evidence/API_Requests/TC_GR12_03_E2E_Admin_Rename_Request.txt`<br>`Evidence/API_Responses/TC_GR12_03_E2E_Admin_Rename_Response.txt` |

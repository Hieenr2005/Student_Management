# -*- coding: utf-8 -*-
"""Sinh Test Execution/Execution_Log.md và Test Execution/Test_Execution_Report.md từ results.json.

Chạy: python gen_reports.py
Số liệu thống kê lấy hoàn toàn từ Actual_Results/results.json; phần mô tả lỗi/ghi chú nằm trong file này.
"""
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from tc_defs import GROUPS, TCS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
EXEC = os.path.join(ROOT, "Test Execution")
RES = json.load(open(os.path.join(EXEC, "Actual_Results", "results.json"), encoding="utf-8"))
STATUSES = ["PASS", "FAIL", "BLOCKED", "NOT RUN", "NEEDS CLARIFICATION"]
MODE = {t["id"]: t["mode"] for g, _ in GROUPS for t in TCS[g]}
DESC = {t["id"]: t["desc"] for g, _ in GROUPS for t in TCS[g]}

ENV = [
    ("Commit được kiểm thử", "`1889d0031d3b9bc8bd2c651e8cabae90136509eb` (`main`, \"feat: implement student management system (UC01-UC15) (#1)\")"),
    ("Nhánh", "`main` (mã nguồn ứng dụng); tài liệu kiểm thử ở nhánh `test/blackbox-testing`"),
    ("Frontend URL", "`http://localhost:39357` (Razor view do cùng web server render, không có frontend tách riêng)"),
    ("Backend URL", "`http://localhost:39357` – IIS Express 10, ASP.NET MVC 5.2.9, .NET Framework 4.7.2, build Debug"),
    ("CSDL", "SQL Server 2022 Developer 16.0.1000.6, instance `.\\SQL2022`, CSDL `QuanLySinhVien` (dữ liệu seed), collation `Latin1_General_CI_AS`"),
    ("Trình duyệt", "Chromium (Playwright build 1255) qua Playwright MCP"),
    ("Burp Suite", "Burp Suite 2026.11.3, Proxy `127.0.0.1:8080`, Repeater"),
    ("Công cụ khác", "Python 3.13.9 + requests 2.32.5 (gửi request qua Burp Proxy), sqlcmd (ODBC 17)"),
    ("Hệ điều hành", "Windows 11 Home Single Language"),
    ("Ngày thực thi", "12/12/2026 (02:17 – 02:40 giờ máy)"),
]

NOTES = [
    ("02:17", "Snapshot CSDL trước khi chạy: 20 SinhVien, 21 TaiKhoan, 6 LopHocPhan, 9 DangKyHocPhan, 3 GiangVien – khớp `02_seed.sql` (`Evidence/Logs/DB_Snapshot_Before.txt`)."),
    ("02:18", "Lần chạy API GR_01–GR_03 đầu tiên: script so `Location` tuyệt đối của OWIN (`http://localhost:39357/Account/Login?...`) với đường dẫn tương đối → TC_GR1_08 BLOCKED, TC_GR2_03, TC_GR3_01…08 FAIL giả. Sửa hàm `loc()` chuẩn hóa URL, chạy lại toàn bộ; kết quả ghi nhận là của lần chạy lại."),
    ("02:21", "TC_GR5_01: lần bấm \"Lưu\" đầu tiên (ngay sau khi form báo lỗi bắt buộc) không gửi form. Tái hiện có kiểm soát (9900040–9900043): do Playwright `fill()` không phát `keyup` nên dòng lỗi cũ chỉ biến mất khi click làm nút dịch chỗ; gõ bàn phím như người dùng thì gửi ngay lần đầu → hiện tượng công cụ, không ghi lỗi. Các form sau nhập bằng bàn phím."),
    ("02:23", "Helper sqlcmd làm hỏng tiếng Việt khi đọc stdout (`Nguy?n`); chuyển sang ghi file `-o`. Các kết quả trước đó chỉ so mã số nên không bị ảnh hưởng; ghi lại `TC_GR5_01_DB_Check.txt`."),
    ("02:25", "TC_GR5_25 FAIL (HTTP 500 request validation) – tái hiện thêm trên giao diện → BUG_001."),
    ("02:27", "Lần chạy GR_06 đầu gửi POST Edit đúng danh sách input của `docs/04-api/B.md` (không có `StudentId`) → TC_GR6_04, TC_GR6_09 nhận lại form không thông báo. Tách thành test case mới TC_GR6_12 (→ BUG_002); chạy lại TC_GR6_04…09 với input ẩn `StudentId` như form thật. TC_GR6_08 chạy lần 3 từ trạng thái sạch vì lần 2 bắt đầu khi họ tên đã là giá trị đích."),
    ("02:28", "GR_07: công cụ chụp màn hình tự chấp nhận hộp xác nhận đang chờ → 9900002 bị xóa (thành kết quả TC_GR7_03). TC_GR7_02 (Cancel) chạy lại trên 9900004 bằng `browser_handle_dialog(accept=false)`."),
    ("02:29–02:33", "Tab Playwright ngừng nhận mọi sự kiện chuột/bàn phím sau khi sinh viên đăng nhập (JS `dispatchEvent` vẫn chạy; tab mới cùng trang hoạt động bình thường) → lỗi môi trường trình duyệt. Từ đây mỗi lần đăng nhập trên giao diện mở tab mới. Chạy lại TC_GR9_01/03/04/14."),
    ("02:34", "TC_GR9_02 BLOCKED lần đầu do script dùng sai mật khẩu của 9900004 (đặt `abc123` ở TC_GR5_04). Sửa, chạy lại."),
    ("02:36", "TC_GR11_05 FAIL giả do script so `row[-1]` thay vì `row[0][-1]`; sửa, chạy lại khi 2210001 lại chưa đăng ký 102."),
    ("02:38", "Xác nhận lại BUG_002 trực tiếp bằng Burp; tạo 3 tab Repeater (BUG_001, BUG_002, đối chứng BUG_002)."),
    ("02:39", "Dọn dữ liệu (`cleanup.sql`), snapshot sau (`DB_Snapshot_After.txt`) trùng snapshot trước (trừ thời điểm). Riêng ngày đăng ký của (2210001, 102) là ngày chạy lại vì lượt này bị hủy/đăng ký lại trong GR_11."),
]

DEFECTS = [
    {
        "id": "BUG_001", "tc": "TC_GR5_25", "module": "Thêm sinh viên (UC05) – `POST /AdminSinhVien/Create`",
        "summary": "Họ tên chứa ký tự HTML (`<`, `>`) làm hệ thống trả trang lỗi HTTP 500 thay vì thông báo validation.",
        "pre": "Đăng nhập Admin.",
        "steps": "1. Mở Thêm sinh viên. 2. Nhập Mã `9900026`, Họ tên `<b>Nguyễn</b> An`, Mật khẩu `Test@123`. 3. Bấm \"Lưu\".",
        "expected": "Đặc tả chỉ giới hạn Họ tên bắt buộc và ≤ 100 ký tự: hoặc thêm thành công (hiển thị đã mã hóa HTML), hoặc báo lỗi tiếng Việt cạnh ô Họ tên và giữ dữ liệu như mọi lỗi nhập liệu khác (UC05 – 3a).",
        "actual": "HTTP 500, trang \"Server Error in '/' Application – A potentially dangerous Request.Form value was detected from the client (TenSV=...)\" kèm stack trace (`HttpRequestValidationException`). Không tạo bản ghi; không có script thực thi.",
        "severity": "Minor", "priority": "Trung bình",
        "evidence": "`Evidence/Screenshots/TC_GR5_25_UI_FAIL.png`, `Evidence/API_Requests/TC_GR5_25_Create_Html_Name_Request.txt`, `Evidence/API_Responses/TC_GR5_25_Create_Html_Name_Response.txt`, tab Repeater \"BUG_001 TC_GR5_25 Họ tên có HTML\"",
    },
    {
        "id": "BUG_002", "tc": "TC_GR6_12", "module": "Sửa sinh viên (UC06) – `POST /AdminSinhVien/Edit/{id}`",
        "summary": "Request sửa gửi đúng danh sách input của tài liệu API (không có `StudentId` trong body) bị từ chối âm thầm: trả lại form, không thông báo lỗi, không cập nhật.",
        "pre": "Đăng nhập Admin; sinh viên 9900001 tồn tại.",
        "steps": "1. Lấy anti-forgery token từ trang Admin. 2. Gửi `POST /AdminSinhVien/Edit/9900001` với body `__RequestVerificationToken`, `TenSV`, `Khoa`, `Gender`, `SoDT`, `Email` hợp lệ (không có `StudentId`), đúng như bảng `docs/04-api/B.md` (Input: `id` (route) + `TenSV`, `Khoa`, `Gender`, `SoDT`, `Email`).",
        "expected": "302 về `/AdminSinhVien`, \"Đã cập nhật sinh viên 9900001.\", CSDL cập nhật; nếu từ chối thì phải có thông báo lỗi.",
        "actual": "HTTP 200 trả lại trang \"Sửa sinh viên\"; input ẩn `StudentId` mang class `input-validation-error` (lỗi \"bắt buộc\") nhưng thông báo không hiển thị ở đâu (ValidationSummary chỉ có một `<li>` rỗng bị ẩn); CSDL không đổi. Thêm `StudentId=<id>` vào body thì cập nhật thành công. Qua giao diện không gặp lỗi vì form có sẵn input ẩn `StudentId`.",
        "severity": "Minor", "priority": "Thấp",
        "evidence": "`Evidence/API_Requests/TC_GR6_12_Edit_Per_API_Contract_Request.txt`, `Evidence/API_Responses/TC_GR6_12_Edit_Per_API_Contract_Response.txt`, `Evidence/API_Requests/BUG_002_Burp_Repeater_Request.txt`, `Evidence/API_Responses/BUG_002_Burp_Repeater_Response.txt`, tab Repeater \"BUG_002 TC_GR6_12 Edit thiếu StudentId\"",
    },
]

BLOCK_REASON = {
    "TC_GR4_11": "Cần CSDL không có sinh viên nào → phải xóa 20 sinh viên seed của CSDL dùng chung.",
    "TC_GR8_09": "Cần CSDL không có lớp học phần nào → phải xóa 6 lớp seed và toàn bộ đăng ký.",
    "TC_GR10_13": "Cần CSDL không có lớp học phần nào (phía sinh viên) → như TC_GR8_09.",
}

OBSERVATIONS = [
    ("OBS_01", "TC_GR5_10, TC_GR5_11", "Mã SV không phải số (`abc`) hoặc vượt `int` (`2147483648`) bị từ chối đúng (PASS) nhưng thông báo là tiếng Anh mặc định của ASP.NET: \"The value 'abc' is not valid for Mã sinh viên.\" – trái quy ước \"Văn bản hiển thị viết tiếng Việt có dấu\" (`AGENTS.md`). Qua giao diện khó gặp vì ô là `type=number`."),
    ("OBS_02", "TC_GR1_12, TC_GR2_05, TC_GR5_24, TC_GR6_11, TC_GR7_07, TC_GR8_06, TC_GR10_09, TC_GR10_10, TC_GR11_10", "Thiếu anti-forgery token, thiếu/sai kiểu tham số `id`/`classId` → HTTP 500 với trang lỗi chi tiết (stack trace) do chưa cấu hình `customErrors`. Dữ liệu không bị thay đổi (kỳ vọng đạt), nhưng nên có trang lỗi thân thiện (`Views/Shared/Error.cshtml` đã có sẵn)."),
    ("OBS_03", "TC_GR2_04, TC_GR7_06, TC_GR10_11", "Gọi các action chỉ nhận POST bằng GET trả HTTP 404, không thay đổi dữ liệu – đúng quy ước POST cho thao tác thay đổi dữ liệu."),
]


def counts(ids):
    c = Counter(RES[i]["status"] for i in ids if i in RES)
    c["NOT RUN"] += sum(1 for i in ids if i not in RES)
    return c


def write(path, lines):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print("Wrote", path)


def execution_log():
    L = ["# Nhật ký thực thi kiểm thử hộp đen", "",
         "Sinh bằng `Test Execution/Scripts/gen_reports.py` từ `Actual_Results/results.json`. Log chi tiết từng request của script API: `Evidence/Logs/API_Run_20261212.log`.", "",
         "## Sự kiện trong quá trình chạy", "", "| Giờ | Ghi chú |", "|---|---|"]
    L += ["| %s | %s |" % n for n in NOTES]
    L += ["", "## Kết quả từng test case (lần chạy được ghi nhận)", "",
          "| Thời điểm | TestcaseID | Cách chạy | Trạng thái | Bằng chứng |", "|---|---|---|---|---|"]
    for tid, r in sorted(RES.items(), key=lambda kv: (kv[1]["executed_at"], kv[0])):
        L.append("| %s | %s | %s | %s | %s |" % (r["executed_at"], tid, "Trình duyệt" if MODE[tid] == "UI" else "HTTP qua Burp",
                                             r["status"], "<br>".join("`%s`" % e for e in r["evidence"]) or "—"))
    write(os.path.join(EXEC, "Execution_Log.md"), L)


def execution_report():
    all_ids = [t["id"] for g, _ in GROUPS for t in TCS[g]]
    c = counts(all_ids)
    L = ["# Báo cáo thực thi kiểm thử hộp đen", "",
         "Số liệu sinh từ `Actual_Results/results.json` bằng `Test Execution/Scripts/gen_reports.py`. Chi tiết từng test case: `Test Cases/Blackbox_Test_Cases.md`.", "",
         "## 11.1 Tổng hợp thực thi", "", "| Chỉ số | Số lượng |", "|---|---:|",
         "| Tổng số test case | %d |" % len(all_ids), "| Passed | %d |" % c["PASS"], "| Failed | %d |" % c["FAIL"],
         "| Blocked | %d |" % c["BLOCKED"], "| Not Run | %d |" % c["NOT RUN"], "| Needs Clarification | %d |" % c["NEEDS CLARIFICATION"], "",
         "Tỷ lệ đã thực thi: %d/%d (%.1f%%). Tỷ lệ PASS trên số đã thực thi (PASS + FAIL): %.1f%%." % (
             c["PASS"] + c["FAIL"], len(all_ids), 100.0 * (c["PASS"] + c["FAIL"]) / len(all_ids), 100.0 * c["PASS"] / (c["PASS"] + c["FAIL"])), "",
         "## 11.2 Kết quả theo Test Group", "",
         "| Test Group ID | Chức năng | Tổng | Pass | Fail | Blocked | Not Run |", "|---|---|---:|---:|---:|---:|---:|"]
    for g, d in GROUPS:
        ids = [t["id"] for t in TCS[g]]
        k = counts(ids)
        L.append("| %s | %s | %d | %d | %d | %d | %d |" % (g, d, len(ids), k["PASS"], k["FAIL"], k["BLOCKED"], k["NOT RUN"]))
    L.append("| **Tổng** | | **%d** | **%d** | **%d** | **%d** | **%d** |" % (len(all_ids), c["PASS"], c["FAIL"], c["BLOCKED"], c["NOT RUN"]))

    L += ["", "## 11.3 Test case thất bại", "", "| TestcaseID | Defect | Tóm tắt |", "|---|---|---|"]
    for d in DEFECTS:
        L.append("| %s | %s | %s |" % (d["tc"], d["id"], d["summary"]))
    L += ["", "### Chi tiết defect", ""]
    for d in DEFECTS:
        L += ["#### %s – %s" % (d["id"], d["summary"]), "",
              "| Mục | Nội dung |", "|---|---|",
              "| Defect ID | %s |" % d["id"], "| Test Case | %s |" % d["tc"], "| Chức năng | %s |" % d["module"],
              "| Tiền điều kiện | %s |" % d["pre"], "| Các bước tái hiện | %s |" % d["steps"],
              "| Kết quả kỳ vọng | %s |" % d["expected"], "| Kết quả thực tế | %s |" % d["actual"],
              "| Mức nghiêm trọng | %s |" % d["severity"], "| Ưu tiên | %s |" % d["priority"],
              "| Bằng chứng | %s |" % d["evidence"],
              "| Môi trường | Commit `1889d00`, IIS Express `http://localhost:39357`, SQL Server 2022 `.\\SQL2022`/`QuanLySinhVien`, Chromium (Playwright) và Burp Suite 2026.11.3, 12/12/2026 |", ""]

    L += ["## 11.4 Test case bị chặn", "", "| TestcaseID | Mô tả | Lý do |", "|---|---|---|"]
    for tid in [i for i in all_ids if RES.get(i, {}).get("status") == "BLOCKED"]:
        L.append("| %s | %s | %s Người phụ trách chọn kiểm thử trên CSDL `QuanLySinhVien` có sẵn, nên không tạo được trạng thái rỗng mà không xóa dữ liệu (Test Plan 6.9). Có thể chạy trên một CSDL kiểm thử riêng tạo từ `01_schema.sql`. |" % (
            tid, DESC[tid], BLOCK_REASON.get(tid, "")))

    L += ["", "## Quan sát không thành lỗi (không làm FAIL test case nào)", "", "| Mã | Test case liên quan | Nội dung |", "|---|---|---|"]
    L += ["| %s | %s | %s |" % o for o in OBSERVATIONS]

    L += ["", "## 11.5 Tham chiếu bằng chứng", "",
          "| Loại | Vị trí | Số file |", "|---|---|---:|"]
    ev_dir = os.path.join(ROOT, "Evidence")
    for sub, label in (("Screenshots", "Ảnh chụp giao diện"), ("API_Requests", "HTTP request (đã che cookie/token/mật khẩu)"),
                       ("API_Responses", "HTTP response"), ("Logs", "Log chạy, snapshot CSDL, nội dung hộp xác nhận")):
        L.append("| %s | `Evidence/%s/` | %d |" % (label, sub, len(os.listdir(os.path.join(ev_dir, sub)))))
    L += ["", "Bằng chứng của từng test case nằm ở cột *Bằng chứng* trong `Test Cases/Blackbox_Test_Cases.md` và `Execution_Log.md`. Các file chính:", "",
          "- Snapshot CSDL trước/sau: `Evidence/Logs/DB_Snapshot_Before.txt`, `Evidence/Logs/DB_Snapshot_After.txt`; kết quả dọn: `Evidence/Logs/Cleanup_Output.txt`.",
          "- Log toàn bộ lần chạy script API (kể cả các lần chạy lỗi script): `Evidence/Logs/API_Run_20261212.log`.",
          "- Hộp xác nhận Xóa/Hủy đăng ký: `Evidence/Logs/Confirm_Dialogs.txt`.",
          "- Kiểm thử đồng thời 8 request (TC_GR10_12): `Evidence/API_Requests/TC_GR10_12_Register_Concurrent_Last_Seat_Request.txt`, `Evidence/API_Responses/TC_GR10_12_Register_Concurrent_Last_Seat_Response.txt`.",
          "- Burp: mọi request của script nằm trong Proxy HTTP history (User-Agent `QLSV-BlackBox-Test/1.0 (<người dùng>)`); 3 tab Repeater dựng sẵn cho BUG_001, BUG_002.", "",
          "## 11.6 Môi trường thực thi", "", "| Mục | Giá trị |", "|---|---|"]
    L += ["| %s | %s |" % e for e in ENV]
    write(os.path.join(EXEC, "Test_Execution_Report.md"), L)


if __name__ == "__main__":
    execution_log()
    execution_report()

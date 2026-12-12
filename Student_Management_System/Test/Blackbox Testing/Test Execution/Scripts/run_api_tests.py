# -*- coding: utf-8 -*-
"""Chạy các test case kiểu API (HTTP qua Burp Proxy).

Cách dùng (cần biến môi trường QLSV_ADMIN_PW, QLSV_SV_PW = mật khẩu mẫu trong README):
    python run_api_tests.py TC_GR1_03 TC_GR1_04     # chạy từng test case
    python run_api_tests.py GR1                     # chạy mọi test case API của GR_01
    python run_api_tests.py prep:gr7                # bước chuẩn bị dữ liệu (không phải test case)
Kết quả ghi vào Actual_Results/results.json, bằng chứng vào Evidence/.
"""
import sys
import os
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlsv import *  # noqa: F401,F403
from qlsv import ADMIN_PW, SV_PW, TEST_PW, REGISTRY, testcase, run, log_line  # noqa: E402

MSG_BAD_LOGIN = "Tên đăng nhập hoặc mật khẩu không đúng."


def admin():
    return login_as("admin", ADMIN_PW, "admin")


def sv(sid, pw=None):
    return login_as(str(sid), pw or SV_PW, "sv%s" % sid)


def redirect_to_login(ck, r, path):
    l = loc(r)
    ck.see("GET %s → HTTP %d, Location: %s" % (path, r.status_code, l or "(không có)"))
    ck.expect(r.status_code == 302 and l.startswith("/Account/Login?ReturnUrl="), "%s không chuyển về trang Đăng nhập" % path)


# ====================================================================== GR_01
@testcase("TC_GR1_03", "Wrong_Password")
def _(ck):
    c = Client("anon")
    r = c.login("2210005", "SaiMatKhau1")
    errs = all_errors(r.text)
    ck.see("HTTP %d; thông báo: %s; ô Username = '%s'; cookie QLSV.Auth: %s" % (
        r.status_code, errs, input_value(r.text, "Username"), "có" if c.has_auth() else "không"))
    ck.expect(r.status_code == 200, "không ở lại trang Đăng nhập")
    ck.expect(MSG_BAD_LOGIN in errs, "thiếu thông báo sai đăng nhập")
    ck.expect(input_value(r.text, "Username") == "2210005", "không giữ tên đăng nhập")
    ck.expect(not c.has_auth(), "vẫn cấp cookie đăng nhập")


@testcase("TC_GR1_04", "Unknown_User")
def _(ck):
    c = Client("anon")
    r = c.login("khongtontai", "123456")
    errs = all_errors(r.text)
    ck.see("HTTP %d; thông báo: %s; cookie QLSV.Auth: %s" % (r.status_code, errs, "có" if c.has_auth() else "không"))
    ck.expect(r.status_code == 200 and errs == [MSG_BAD_LOGIN], "thông báo khác thông báo chung của TC_GR1_03")
    ck.expect(not c.has_auth(), "vẫn cấp cookie đăng nhập")


@testcase("TC_GR1_07", "Empty_Fields_Server")
def _(ck):
    c = Client("anon")
    r = c.post("/Account/Login", {"Username": "", "Password": ""})
    errs = all_errors(r.text)
    ck.see("HTTP %d; thông báo: %s; cookie QLSV.Auth: %s" % (r.status_code, errs, "có" if c.has_auth() else "không"))
    ck.expect("Vui lòng nhập tên đăng nhập." in errs, "thiếu 'Vui lòng nhập tên đăng nhập.'")
    ck.expect("Vui lòng nhập mật khẩu." in errs, "thiếu 'Vui lòng nhập mật khẩu.'")
    ck.expect(not c.has_auth(), "vẫn cấp cookie đăng nhập")


@testcase("TC_GR1_08", "ReturnUrl_Internal")
def _(ck):
    c = Client("anon")
    r1 = c.get("/HoSo")
    ck.see("GET /HoSo (chưa đăng nhập) → %d, Location %s" % (r1.status_code, loc(r1)))
    ck.expect(r1.status_code == 302 and loc(r1) == "/Account/Login?ReturnUrl=%2FHoSo", "không chuyển tới Login?ReturnUrl=%2FHoSo")
    page = c.get(loc(r1))
    ru = input_value(page.text, "ReturnUrl")
    ck.see("trang Đăng nhập có ReturnUrl ẩn = '%s'" % ru)
    r2 = c.login("2210005", SV_PW, return_url=ru)
    ck.see("POST đăng nhập → %d, Location %s" % (r2.status_code, loc(r2)))
    ck.expect(loc(r2) == "/HoSo", "sau đăng nhập không quay lại /HoSo")
    r3 = c.follow(r2)
    t = text(r3.text) if r3 is not None else ""
    ck.see("GET /HoSo → %s, có '2210005' và 'Hoàng Minh Đức': %s" % (r3.status_code if r3 is not None else "-", "2210005" in t and "Hoàng Minh Đức" in t))
    ck.expect(r3 is not None and r3.status_code == 200 and "Hoàng Minh Đức" in t, "trang hồ sơ không đúng sinh viên")


@testcase("TC_GR1_09", "ReturnUrl_External")
def _(ck):
    c = Client("anon")
    r = c.login("admin", ADMIN_PW, return_url="http://evil.example.com/")
    ck.see("POST đăng nhập admin với ReturnUrl ngoài → %d, Location %s" % (r.status_code, loc(r)))
    ck.expect(r.status_code == 302 and loc(r) == "/AdminSinhVien", "không chuyển về /AdminSinhVien")
    ck.expect("evil.example.com" not in loc(r), "chuyển ra ngoài hệ thống")


@testcase("TC_GR1_10", "Login_When_Logged_In")
def _(ck):
    a = admin()
    r = a.get("/Account/Login")
    ck.see("admin GET /Account/Login → %d, Location %s" % (r.status_code, loc(r)))
    ck.expect(r.status_code == 302 and loc(r) == "/AdminSinhVien", "admin không về /AdminSinhVien")
    s = sv(2210005)
    r = s.get("/Account/Login")
    ck.see("2210005 GET /Account/Login → %d, Location %s" % (r.status_code, loc(r)))
    ck.expect(r.status_code == 302 and loc(r) == "/DangKy", "sinh viên không về /DangKy")


@testcase("TC_GR1_11", "Root_Url")
def _(ck):
    c = Client("anon")
    r = c.get("/")
    if r.status_code in (301, 302):
        ck.see("GET / → %d, Location %s" % (r.status_code, loc(r)))
        r = c.follow(r)
    has_form = r is not None and 'name="Username"' in r.text and 'name="Password"' in r.text
    ck.see("trang nhận được: HTTP %s, tiêu đề '%s', có form Tên đăng nhập/Mật khẩu: %s" % (
        r.status_code if r is not None else "-", h2(r.text) if r is not None else "", has_form))
    ck.expect(has_form, "không hiển thị trang Đăng nhập")


@testcase("TC_GR1_12", "Login_No_Token")
def _(ck):
    c = Client("anon")
    r = c.post("/Account/Login", {"Username": "admin", "Password": ADMIN_PW}, with_token=False)
    ck.see("POST /Account/Login không token → HTTP %d, Location '%s', cookie QLSV.Auth: %s" % (
        r.status_code, loc(r), "có" if c.has_auth() else "không"))
    if r.status_code >= 400:
        ck.see("nội dung lỗi: %s" % (h2(r.text) or text(r.text)[:120]))
    ck.expect(not c.has_auth() and loc(r) != "/AdminSinhVien", "đăng nhập thành công dù không có token")


@testcase("TC_GR1_13", "SQL_Like_Input")
def _(ck):
    c = Client("anon")
    r = c.login("' OR '1'='1", "' OR '1'='1")
    errs = all_errors(r.text)
    ck.see("HTTP %d; thông báo: %s; cookie QLSV.Auth: %s" % (r.status_code, errs, "có" if c.has_auth() else "không"))
    ck.expect(r.status_code == 200 and MSG_BAD_LOGIN in errs, "không báo sai đăng nhập")
    ck.expect(not c.has_auth(), "cấp cookie đăng nhập")


# ====================================================================== GR_02
_gr2 = {}


@testcase("TC_GR2_02", "Logout_Student")
def _(ck):
    s = sv(2210005)
    r = s.post("/Account/Logout", {}, token_from="/DangKy")
    sc = r.headers.get("Set-Cookie", "")
    cleared = "QLSV.Auth=;" in sc and "1970" in sc
    ck.see("POST /Account/Logout → %d, Location %s; Set-Cookie xóa QLSV.Auth (rỗng, hết hạn 1970): %s" % (
        r.status_code, loc(r), cleared))
    ck.expect(r.status_code == 302 and loc(r) == "/Account/Login", "không chuyển về /Account/Login")
    ck.expect(cleared, "không xóa cookie QLSV.Auth")
    p = s.follow(r)
    a = alerts(p.text)
    ck.see("trang sau: thông báo %s" % a["success"])
    ck.expect("Bạn đã đăng xuất." in a["success"], "thiếu 'Bạn đã đăng xuất.'")
    _gr2["client"] = s


@testcase("TC_GR2_03", "Access_After_Logout")
def _(ck):
    s = _gr2.get("client")
    if s is None:
        raise RuntimeError("Cần chạy TC_GR2_02 trước trong cùng lần chạy")
    ck.see("cookie QLSV.Auth còn trong phiên: %s" % ("có" if s.has_auth() else "không"))
    redirect_to_login(ck, s.get("/DangKy"), "/DangKy")


@testcase("TC_GR2_04", "Logout_Via_GET")
def _(ck):
    a = admin()
    r = a.get("/Account/Logout")
    ck.see("GET /Account/Logout → HTTP %d, Location '%s', Set-Cookie: %s" % (
        r.status_code, loc(r), "có xóa QLSV.Auth" if "QLSV.Auth=;" in r.headers.get("Set-Cookie", "") else "không"))
    r2 = a.get("/AdminSinhVien")
    ck.see("sau đó GET /AdminSinhVien → HTTP %d, tiêu đề '%s'" % (r2.status_code, h2(r2.text)))
    ck.expect(r2.status_code == 200 and h2(r2.text) == "Danh sách sinh viên", "phiên bị mất sau GET /Account/Logout")


@testcase("TC_GR2_05", "Logout_No_Token")
def _(ck):
    a = admin()
    r = a.post("/Account/Logout", {}, with_token=False)
    ck.see("POST /Account/Logout không token → HTTP %d, Location '%s'" % (r.status_code, loc(r)))
    r2 = a.get("/AdminSinhVien")
    ck.see("sau đó GET /AdminSinhVien → HTTP %d, tiêu đề '%s'" % (r2.status_code, h2(r2.text)))
    ck.expect(not (r.status_code == 302 and loc(r) == "/Account/Login"), "đăng xuất được dù không có token")
    ck.expect(r2.status_code == 200, "phiên bị mất")


# ====================================================================== GR_03
@testcase("TC_GR3_01", "Anon_AdminSinhVien")
def _(ck):
    r = Client("anon").get("/AdminSinhVien")
    ck.see("GET /AdminSinhVien → %d, Location %s" % (r.status_code, loc(r)))
    ck.expect(r.status_code == 302 and loc(r) == "/Account/Login?ReturnUrl=%2FAdminSinhVien", "không chuyển về Login?ReturnUrl=%2FAdminSinhVien")


@testcase("TC_GR3_02", "Anon_Admin_Class_Pages")
def _(ck):
    c = Client("anon")
    for p in ("/AdminLopHocPhan", "/AdminLopSinhVien/Index/101"):
        redirect_to_login(ck, c.get(p), p)


@testcase("TC_GR3_03", "Anon_Student_Pages")
def _(ck):
    c = Client("anon")
    for p in ("/DangKy", "/DangKy/DaDangKy", "/HoSo"):
        redirect_to_login(ck, c.get(p), p)


@testcase("TC_GR3_04", "Anon_Register_POST")
def _(ck):
    before = dk_count()
    c = Client("anon")
    r = c.post("/DangKy/Register", {"classId": "101"}, token_from="/Account/Login")
    after = dk_count()
    ck.see("POST /DangKy/Register (ẩn danh, token từ trang Đăng nhập) → %d, Location %s; số dòng DangKyHocPhan trước/sau: %d/%d" % (
        r.status_code, loc(r), before, after))
    ck.expect(after == before, "tạo đăng ký mới")
    ck.expect(r.status_code != 302 or loc(r).startswith("/Account/Login"), "không chuyển về trang Đăng nhập")


@testcase("TC_GR3_05", "Student_Admin_Pages")
def _(ck):
    s = sv(2210005)
    for p in ("/AdminSinhVien", "/AdminLopHocPhan", "/AdminLopSinhVien/Index/101"):
        redirect_to_login(ck, s.get(p), p)


@testcase("TC_GR3_06", "Student_Delete_POST")
def _(ck):
    s = sv(2210005)
    r = s.post("/AdminSinhVien/Delete/2210020", {}, token_from="/DangKy")
    ex = sv_exists(2210020)
    ck.see("POST /AdminSinhVien/Delete/2210020 bằng phiên 2210005 → %d, Location %s; 2210020 còn trong CSDL: %s" % (
        r.status_code, loc(r), ex))
    ck.expect(ex, "sinh viên 2210020 bị xóa")
    ck.expect(r.status_code == 302 and loc(r).startswith("/Account/Login"), "không chuyển về trang Đăng nhập")


@testcase("TC_GR3_07", "Admin_Student_Pages")
def _(ck):
    a = admin()
    for p in ("/DangKy", "/DangKy/DaDangKy", "/HoSo"):
        redirect_to_login(ck, a.get(p), p)


@testcase("TC_GR3_08", "Admin_Register_POST")
def _(ck):
    a = admin()
    before = dk_count()
    r = a.post("/DangKy/Register", {"classId": "101"}, token_from="/AdminSinhVien")
    after = dk_count()
    ck.see("POST /DangKy/Register bằng phiên admin → %d, Location %s; DangKyHocPhan trước/sau: %d/%d" % (
        r.status_code, loc(r), before, after))
    ck.expect(after == before, "tạo đăng ký mới")
    ck.expect(r.status_code == 302 and loc(r).startswith("/Account/Login"), "không chuyển về trang Đăng nhập")


# ====================================================================== GR_04
def search(ck, a, kw, label=None):
    r = a.get("/AdminSinhVien", params={"keyword": kw})
    rows = table_rows(r.text)
    ids = [int(x[0]) for x in rows if x and x[0].isdigit()]
    tot = re.search(r"Tổng: (\d+) sinh viên", text(r.text))
    ck.see("keyword=%r → HTTP %d, %d dòng %s%s" % (kw, r.status_code, len(ids), ids if len(ids) <= 12 else ids[:3] + ["…"],
                                                    ", '%s'" % tot.group(0) if tot else ""))
    return r, rows, ids


@testcase("TC_GR4_02", "Search_Exact_Id")
def _(ck):
    a = admin()
    r, rows, ids = search(ck, a, "2210005")
    ck.expect(ids == [2210005] and rows[0][1] == "Hoàng Minh Đức", "kết quả khác 2210005 – Hoàng Minh Đức")
    ck.expect("Tổng: 1 sinh viên" in text(r.text), "thiếu 'Tổng: 1 sinh viên'")


@testcase("TC_GR4_03", "Search_Partial_Id")
def _(ck):
    r, rows, ids = search(ck, admin(), "221001")
    exp = [int(x[0]) for x in db("SELECT StudentId FROM SinhVien WHERE CAST(StudentId AS VARCHAR(20)) LIKE '%221001%' ORDER BY StudentId")]
    ck.see("CSDL có %d mã chứa '221001'" % len(exp))
    ck.expect(ids == exp and ids == list(range(2210010, 2210020)), "kết quả khác 2210010–2210019")


@testcase("TC_GR4_04", "Search_Name")
def _(ck):
    r, rows, ids = search(ck, admin(), "Thị")
    exp = [int(x[0]) for x in db("SELECT StudentId FROM SinhVien WHERE TenSV LIKE N'%Thị%' ORDER BY StudentId")]
    ck.see("CSDL có %d họ tên chứa 'Thị'" % len(exp))
    ck.expect(ids == exp and len(ids) > 0, "kết quả khác truy vấn CSDL")
    ck.expect(all("thị" in row[1].lower() for row in rows), "có dòng không chứa 'Thị'")


@testcase("TC_GR4_05", "Search_Khoa")
def _(ck):
    r, rows, ids = search(ck, admin(), "KT")
    ck.see("khoa của các dòng: %s" % sorted(set(row[2] for row in rows)))
    ck.expect(ids == list(range(2210008, 2210014)), "kết quả khác 2210008–2210013")


@testcase("TC_GR4_06", "Search_Case_Insensitive")
def _(ck):
    a = admin()
    for kw in ("nguyễn văn an", "NGUYỄN VĂN AN"):
        r, rows, ids = search(ck, a, kw)
        ck.expect(ids == [2210001], "%r không trả 2210001" % kw)


@testcase("TC_GR4_07", "Search_Whitespace")
def _(ck):
    r, rows, ids = search(ck, admin(), "   ")
    n = sv_count()
    has_clear = "Xóa lọc" in text(r.text)
    ck.see("CSDL có %d sinh viên; có nút 'Xóa lọc': %s" % (n, has_clear))
    ck.expect(len(ids) == n, "không hiển thị đủ danh sách")
    ck.expect(not has_clear, "hiện nút Xóa lọc")


@testcase("TC_GR4_08", "Search_No_Result")
def _(ck):
    r, rows, ids = search(ck, admin(), "zzzzkhongco")
    a = alerts(r.text)
    ck.see("thông báo: %s; có bảng: %s" % (a["info"], "<tbody>" in r.text))
    ck.expect("Không tìm thấy sinh viên phù hợp." in a["info"] and "<tbody>" not in r.text, "không hiện 'Không tìm thấy sinh viên phù hợp.'")


@testcase("TC_GR4_10", "Search_Special_Chars")
def _(ck):
    a = admin()
    for kw in ("%", "'", "_"):
        r, rows, ids = search(ck, a, kw)
        ck.expect(r.status_code == 200, "%r gây lỗi HTTP %d" % (kw, r.status_code))
        ck.expect("Không tìm thấy sinh viên phù hợp." in alerts(r.text)["info"], "%r không hiện 'Không tìm thấy sinh viên phù hợp.'" % kw)


# ====================================================================== GR_05
BASE_SV = {"TenSV": "Kiểm Thử Lỗi", "Khoa": "", "Gender": "", "SoDT": "", "Email": "", "MatKhau": TEST_PW}


def create(a, sid, **over):
    d = dict(BASE_SV)
    d["StudentId"] = str(sid)
    d.update(over)
    order = ["StudentId", "TenSV", "Khoa", "Gender", "SoDT", "Email", "MatKhau"]
    return a.post("/AdminSinhVien/Create", [(k, d[k]) for k in order], token_from="/AdminSinhVien/Create")


def expect_rejected(ck, a, sid, field, msg, **over):
    before = sv_count()
    r = create(a, sid, **over)
    f, s = val_errors(r.text)
    after = sv_count()
    ck.see("HTTP %d; lỗi theo trường: %s; lỗi chung: %s; số SinhVien trước/sau: %d/%d" % (r.status_code, f, s, before, after))
    ck.expect(r.status_code == 200, "không trả lại form")
    if msg:
        ck.expect(f.get(field) == msg, "trường %s không báo '%s'" % (field, msg))
    else:
        ck.expect(bool(f.get(field)), "trường %s không có thông báo lỗi" % field)
    ck.expect(after == before, "đã tạo bản ghi")
    return r


def expect_created(ck, a, sid, name, **over):
    r = create(a, sid, TenSV=name, **over)
    ck.see("POST Create %s → %d, Location %s" % (sid, r.status_code, loc(r)))
    ck.expect(r.status_code == 302 and loc(r) == "/AdminSinhVien", "không redirect về /AdminSinhVien")
    if r.status_code == 302:
        p = a.follow(r)
        msg = alerts(p.text)["success"]
        ck.see("thông báo: %s" % msg)
        ck.expect(("Đã thêm sinh viên %s – %s." % (sid, name)) in msg, "thông báo thêm không đúng")
    else:
        ck.see("lỗi: %s" % all_errors(r.text))
    row = db("SELECT TenSV, ISNULL(Khoa,'NULL'), ISNULL(Gender,'NULL'), ISNULL(SoDT,'NULL'), ISNULL(Email,'NULL'), LEN(TenSV), LEN(Khoa), LEN(Email) FROM SinhVien WHERE StudentId=%s" % sid)
    tk = db("SELECT Username, VaiTro, StudentId, CASE WHEN MatKhau='%s' THEN 'plain' ELSE 'hashed' END FROM TaiKhoan WHERE Username='%s'" % (TEST_PW, sid))
    ck.see("CSDL SinhVien: %s; TaiKhoan: %s" % (row, tk))
    ck.expect(len(row) == 1, "không có dòng SinhVien")
    ck.expect(len(tk) == 1 and tk[0][1] == "SinhVien" and tk[0][2] == str(sid) and tk[0][3] == "hashed", "TaiKhoan sai hoặc mật khẩu lưu dạng chữ")
    return row


@testcase("TC_GR5_02", "Create_Required_Only")
def _(ck):
    row = expect_created(ck, admin(), 9900002, "Trần Tối Thiểu")
    ck.expect(row and row[0][1:5] == ["NULL", "NULL", "NULL", "NULL"], "trường không bắt buộc không rỗng")


@testcase("TC_GR5_03", "Login_New_Account")
def _(ck):
    c = Client("sv9900001")
    r = c.login("9900001", TEST_PW)
    ck.see("POST đăng nhập 9900001 → %d, Location %s, cookie QLSV.Auth: %s" % (r.status_code, loc(r), "có" if c.has_auth() else "không"))
    ck.expect(r.status_code == 302 and loc(r) == "/DangKy" and c.has_auth(), "không đăng nhập được")
    p = c.follow(r)
    ck.see("GET /DangKy → %d, tiêu đề '%s'" % (p.status_code, h2(p.text)))
    ck.expect(p.status_code == 200 and h2(p.text) == "Lớp học phần đang mở", "không vào được trang sinh viên")


@testcase("TC_GR5_04", "Create_Valid_Boundaries_Low")
def _(ck):
    name = ("Nguyễn Biên " * 10)[:99] + "X"
    assert len(name) == 100
    row = expect_created(ck, admin(), 9900004, name, Khoa="ABCDEFGHIJ", SoDT="091234567", MatKhau="abc123")
    ck.expect(row and row[0][5] == "100" and row[0][6] == "10" and row[0][3] == "091234567", "CSDL không lưu đủ giá trị biên")


@testcase("TC_GR5_05", "Create_Valid_Boundaries_High")
def _(ck):
    email = "a" * 89 + "@test.local"
    assert len(email) == 100
    row = expect_created(ck, admin(), 2147483647, "Biên Trên", SoDT="091234567890123", Email=email)
    ck.expect(row and row[0][3] == "091234567890123" and row[0][7] == "100", "CSDL không lưu đúng SĐT 15 số / Email 100 ký tự")


@testcase("TC_GR5_07", "Create_Empty_Server")
def _(ck):
    a = admin()
    before = sv_count()
    r = a.post("/AdminSinhVien/Create", [("StudentId", ""), ("TenSV", ""), ("Khoa", ""), ("Gender", ""), ("SoDT", ""), ("Email", ""), ("MatKhau", "")],
               token_from="/AdminSinhVien/Create")
    f, s = val_errors(r.text)
    after = sv_count()
    ck.see("HTTP %d; lỗi theo trường: %s; SinhVien trước/sau: %d/%d" % (r.status_code, f, before, after))
    ck.expect(f.get("StudentId") == "Vui lòng nhập mã sinh viên.", "thiếu 'Vui lòng nhập mã sinh viên.'")
    ck.expect(f.get("TenSV") == "Vui lòng nhập họ tên.", "thiếu 'Vui lòng nhập họ tên.'")
    ck.expect(f.get("MatKhau") == "Vui lòng nhập mật khẩu.", "thiếu 'Vui lòng nhập mật khẩu.'")
    ck.expect(after == before, "tạo bản ghi")


@testcase("TC_GR5_08", "Create_Id_Zero")
def _(ck):
    expect_rejected(ck, admin(), 0, "StudentId", "Mã sinh viên phải là số nguyên dương.")


@testcase("TC_GR5_09", "Create_Id_Negative")
def _(ck):
    expect_rejected(ck, admin(), -5, "StudentId", "Mã sinh viên phải là số nguyên dương.")


@testcase("TC_GR5_10", "Create_Id_NonNumeric")
def _(ck):
    expect_rejected(ck, admin(), "abc", "StudentId", None)


@testcase("TC_GR5_11", "Create_Id_Overflow")
def _(ck):
    expect_rejected(ck, admin(), "2147483648", "StudentId", None)


@testcase("TC_GR5_12", "Create_Name_101")
def _(ck):
    expect_rejected(ck, admin(), 9900012, "TenSV", "Họ tên tối đa 100 ký tự.", TenSV=("Nguyễn Biên " * 10)[:100] + "Y")


@testcase("TC_GR5_13", "Create_Khoa_11")
def _(ck):
    expect_rejected(ck, admin(), 9900013, "Khoa", "Khoa tối đa 10 ký tự.", Khoa="ABCDEFGHIJK")


@testcase("TC_GR5_14", "Create_Phone_8")
def _(ck):
    expect_rejected(ck, admin(), 9900014, "SoDT", "Số điện thoại chỉ gồm 9–15 chữ số.", SoDT="09123456")


@testcase("TC_GR5_15", "Create_Phone_16")
def _(ck):
    expect_rejected(ck, admin(), 9900015, "SoDT", "Số điện thoại chỉ gồm 9–15 chữ số.", SoDT="0912345678901234")


@testcase("TC_GR5_16", "Create_Phone_NonDigit")
def _(ck):
    a = admin()
    for v in ("0912-345-67", "+84912345678"):
        expect_rejected(ck, a, 9900016, "SoDT", "Số điện thoại chỉ gồm 9–15 chữ số.", SoDT=v)


@testcase("TC_GR5_17", "Create_Email_Invalid")
def _(ck):
    a = admin()
    for v in ("abc@", "abc.test.local"):
        expect_rejected(ck, a, 9900017, "Email", "Email không đúng định dạng.", Email=v)


@testcase("TC_GR5_18", "Create_Email_101")
def _(ck):
    email = "a" * 90 + "@test.local"
    assert len(email) == 101
    expect_rejected(ck, admin(), 9900018, "Email", "Email tối đa 100 ký tự.", Email=email)


@testcase("TC_GR5_19", "Create_Password_5")
def _(ck):
    expect_rejected(ck, admin(), 9900019, "MatKhau", "Mật khẩu tối thiểu 6 ký tự.", MatKhau="abc12")


@testcase("TC_GR5_20", "Create_Duplicate_Id")
def _(ck):
    a = admin()
    before = sv_count()
    r = create(a, 2210001, TenSV="Trùng Mã")
    f, s = val_errors(r.text)
    name = db1("SELECT TenSV FROM SinhVien WHERE StudentId=2210001")
    ck.see("HTTP %d; lỗi chung: %s; lỗi theo trường: %s; họ tên 2210001 trong CSDL: '%s'; SinhVien trước/sau %d/%d" % (
        r.status_code, s, f, name, before, sv_count()))
    ck.expect("Mã sinh viên đã tồn tại." in s + list(f.values()), "thiếu 'Mã sinh viên đã tồn tại.'")
    ck.expect(name == "Nguyễn Văn An", "dữ liệu cũ bị ghi đè")


@testcase("TC_GR5_21", "Create_Duplicate_Username")
def _(ck):
    db_exec("INSERT INTO TaiKhoan (Username, MatKhau, VaiTro, StudentId) VALUES ('9900050', 'khong-phai-hash', 'SinhVien', NULL)")
    ck.see("tiền điều kiện: thêm TaiKhoan 9900050 (StudentId NULL) bằng SQL")
    try:
        r = create(admin(), 9900050, TenSV="Trùng Tài Khoản")
        f, s = val_errors(r.text)
        ex = sv_exists(9900050)
        ck.see("HTTP %d, Location '%s'; lỗi chung: %s; SinhVien 9900050 trong CSDL: %s" % (r.status_code, loc(r), s, ex))
        ck.expect("Tên đăng nhập 9900050 đã tồn tại." in s + list(f.values()), "thiếu 'Tên đăng nhập 9900050 đã tồn tại.'")
        ck.expect(not ex, "đã tạo SinhVien 9900050 (tạo nửa chừng)")
    finally:
        db_exec("DELETE FROM SinhVien WHERE StudentId=9900050; DELETE FROM TaiKhoan WHERE Username='9900050'")
        ck.see("đã xóa dữ liệu tiền điều kiện")


@testcase("TC_GR5_24", "Create_No_Token")
def _(ck):
    a = admin()
    r = a.post("/AdminSinhVien/Create", [("StudentId", "9900024"), ("TenSV", "Không Token"), ("MatKhau", TEST_PW)], with_token=False)
    ex = sv_exists(9900024)
    ck.see("POST Create không token → HTTP %d, Location '%s'; 9900024 trong CSDL: %s" % (r.status_code, loc(r), ex))
    ck.expect(not ex, "tạo sinh viên dù không có token")


@testcase("TC_GR5_25", "Create_Html_Name")
def _(ck):
    a = admin()
    name = "<b>X</b><script>alert(1)</script>"
    expect_created(ck, a, 9900025, name)
    r = a.get("/AdminSinhVien", params={"keyword": "9900025"})
    raw = "<script>alert(1)</script>" in r.text
    enc = "&lt;script&gt;alert(1)&lt;/script&gt;" in r.text
    ck.see("danh sách keyword=9900025: HTML chứa thẻ <script> thô: %s; chứa bản mã hóa &lt;script&gt;: %s; ô họ tên hiển thị: '%s'" % (
        raw, enc, (table_rows(r.text) or [["", ""]])[0][1]))
    ck.expect(not raw and enc, "họ tên không được mã hóa HTML")


# ====================================================================== GR_06
def sv_row(sid):
    r = db("SELECT TenSV, ISNULL(Khoa,'NULL'), ISNULL(Gender,'NULL'), ISNULL(SoDT,'NULL'), ISNULL(Email,'NULL') FROM SinhVien WHERE StudentId=%d" % sid)
    return r[0] if r else None


def edit(a, sid, fields, hidden_id=True):
    """Gửi form Sửa như trình duyệt: form thật có input ẩn StudentId = mã trên URL.
    hidden_id=False: gửi đúng danh sách trường trong docs/04-api/B.md (không có StudentId) – dùng cho TC_GR6_12."""
    data = ([("StudentId", str(sid))] if hidden_id else []) + list(fields.items())
    return a.post("/AdminSinhVien/Edit/%s" % sid, data, token_from="/AdminSinhVien")


def edit_rejected(ck, sid, field, msg, fields):
    a = admin()
    before = sv_row(sid)
    r = edit(a, sid, fields)
    f, s = val_errors(r.text)
    after = sv_row(sid)
    ck.see("HTTP %d; lỗi theo trường: %s; CSDL trước=%s sau=%s" % (r.status_code, f, before, after))
    ck.expect(r.status_code == 200 and f.get(field) == msg, "không báo '%s'" % msg)
    ck.expect(before == after, "CSDL bị thay đổi")


@testcase("TC_GR6_03", "Edit_Get_NotFound")
def _(ck):
    a = admin()
    r = a.get("/AdminSinhVien/Edit/9999999")
    ck.see("GET /AdminSinhVien/Edit/9999999 → %d, Location %s" % (r.status_code, loc(r)))
    ck.expect(r.status_code == 302 and loc(r) == "/AdminSinhVien", "không redirect về danh sách")
    p = a.follow(r)
    e = alerts(p.text)["danger"] if p is not None else []
    ck.see("thông báo lỗi: %s" % e)
    ck.expect("Không tìm thấy sinh viên." in e, "thiếu 'Không tìm thấy sinh viên.'")


@testcase("TC_GR6_04", "Edit_Post_NotFound")
def _(ck):
    a = admin()
    r = edit(a, 9999999, {"TenSV": "Không Tồn Tại", "Khoa": "", "Gender": "", "SoDT": "", "Email": ""})
    ck.see("POST /AdminSinhVien/Edit/9999999 → %d, Location %s" % (r.status_code, loc(r)))
    p = a.follow(r)
    e = alerts(p.text)["danger"] if p is not None else []
    ck.see("thông báo lỗi: %s; 9999999 trong CSDL: %s" % (e, sv_exists(9999999)))
    ck.expect(r.status_code == 302 and loc(r) == "/AdminSinhVien" and "Không tìm thấy sinh viên." in e, "không báo 'Không tìm thấy sinh viên.'")
    ck.expect(not sv_exists(9999999), "tạo bản ghi mới")


@testcase("TC_GR6_05", "Edit_Phone_Invalid")
def _(ck):
    edit_rejected(ck, 9900002, "SoDT", "Số điện thoại chỉ gồm 9–15 chữ số.",
                  {"TenSV": "Trần Tối Thiểu", "Khoa": "", "Gender": "", "SoDT": "12345678", "Email": ""})


@testcase("TC_GR6_06", "Edit_Name_Empty")
def _(ck):
    edit_rejected(ck, 9900002, "TenSV", "Vui lòng nhập họ tên.", {"TenSV": "", "Khoa": "", "Gender": "", "SoDT": "", "Email": ""})


@testcase("TC_GR6_07", "Edit_Email_Invalid")
def _(ck):
    edit_rejected(ck, 9900002, "Email", "Email không đúng định dạng.",
                  {"TenSV": "Trần Tối Thiểu", "Khoa": "", "Gender": "", "SoDT": "", "Email": "sai@@test"})


@testcase("TC_GR6_08", "Edit_Tamper_StudentId")
def _(ck):
    a = admin()
    r = a.post("/AdminSinhVien/Edit/9900002", [("StudentId", "9900099"), ("TenSV", "Đổi Mã Thử"), ("Khoa", ""), ("Gender", ""), ("SoDT", ""), ("Email", "")],
               token_from="/AdminSinhVien")
    p = a.follow(r)
    ck.see("POST Edit/9900002 kèm StudentId=9900099 → %d, Location %s, thông báo %s" % (
        r.status_code, loc(r), alerts(p.text)["success"] if p is not None else "-"))
    row = sv_row(9900002)
    ck.see("CSDL 9900002: %s; 9900099 tồn tại: %s" % (row, sv_exists(9900099)))
    ck.expect(row and row[0] == "Đổi Mã Thử", "9900002 không được cập nhật")
    ck.expect(not sv_exists(9900099), "xuất hiện mã 9900099")
    # Khôi phục họ tên để các test case sau (TC_GR7_01) dùng đúng dữ liệu.
    edit(a, 9900002, {"TenSV": "Trần Tối Thiểu", "Khoa": "", "Gender": "", "SoDT": "", "Email": ""})
    ck.see("đã khôi phục họ tên 9900002 = '%s'" % sv_row(9900002)[0])


@testcase("TC_GR6_09", "Edit_Clear_Optional")
def _(ck):
    a = admin()
    name = sv_row(9900004)[0]
    r = edit(a, 9900004, {"TenSV": name, "Khoa": "", "Gender": "", "SoDT": "", "Email": ""})
    p = a.follow(r)
    msg = alerts(p.text)["success"] if p is not None else []
    row = sv_row(9900004)
    ck.see("POST Edit/9900004 → %d, thông báo %s; CSDL Khoa/Gender/SoDT/Email: %s" % (r.status_code, msg, row[1:] if row else None))
    ck.expect("Đã cập nhật sinh viên 9900004." in msg, "thiếu 'Đã cập nhật sinh viên 9900004.'")
    ck.expect(row and all(v in ("NULL", "") for v in row[1:]), "các trường không rỗng")


@testcase("TC_GR6_11", "Edit_Id_NonNumeric")
def _(ck):
    r = admin().get("/AdminSinhVien/Edit/abc")
    has_form = 'name="TenSV"' in r.text
    ck.see("GET /AdminSinhVien/Edit/abc → HTTP %d, Location '%s', tiêu đề/lỗi: '%s', có form sửa: %s" % (
        r.status_code, loc(r), h2(r.text) or (re.search(r"<title>(.*?)</title>", r.text, re.S).group(1).strip()[:120] if "<title>" in r.text else ""), has_form))
    ck.expect(not has_form, "hiển thị form sửa")


@testcase("TC_GR6_12", "Edit_Per_API_Contract")
def _(ck):
    a = admin()
    before = sv_row(9900001)
    fields = {"TenSV": "Theo Hợp Đồng API", "Khoa": before[1] if before[1] != "NULL" else "", "Gender": before[2] if before[2] != "NULL" else "",
              "SoDT": before[3] if before[3] != "NULL" else "", "Email": before[4] if before[4] != "NULL" else ""}
    r = edit(a, 9900001, fields, hidden_id=False)
    f, s = val_errors(r.text)
    after = sv_row(9900001)
    ck.see("POST /AdminSinhVien/Edit/9900001 chỉ gồm token + TenSV, Khoa, Gender, SoDT, Email (đúng bảng API B, không có StudentId) → HTTP %d, Location '%s'; tiêu đề '%s'; lỗi theo trường %s; lỗi chung %s; mọi thông báo đỏ trên trang %s" % (
        r.status_code, loc(r), h2(r.text), f, s, alerts(r.text)["danger"]))
    ck.see("CSDL họ tên trước='%s' sau='%s'" % (before[0], after[0]))
    ck.expect(r.status_code == 302 and loc(r) == "/AdminSinhVien", "không redirect về /AdminSinhVien")
    ck.expect(after[0] == "Theo Hợp Đồng API", "CSDL không được cập nhật")
    if after[0] == "Theo Hợp Đồng API":  # trả lại tên cũ cho các test case sau
        edit(a, 9900001, dict(fields, TenSV=before[0]))
    if r.status_code == 200 and not f and not s:
        ck.see("form được trả lại mà không có thông báo lỗi nào")


# ====================================================================== GR_07
@testcase("TC_GR7_04", "Login_Deleted_Account")
def _(ck):
    c = Client("sv9900002")
    r = c.login("9900002", TEST_PW)
    errs = all_errors(r.text)
    ck.see("POST đăng nhập 9900002 → HTTP %d; thông báo %s; cookie: %s" % (r.status_code, errs, "có" if c.has_auth() else "không"))
    ck.expect(MSG_BAD_LOGIN in errs and not c.has_auth(), "tài khoản đã xóa vẫn đăng nhập được")


@testcase("TC_GR7_05", "Delete_Replay")
def _(ck):
    a = admin()
    ck.see("9900002 trong CSDL trước khi gửi: %s" % sv_exists(9900002))
    r = a.post("/AdminSinhVien/Delete/9900002", {}, token_from="/AdminSinhVien")
    p = a.follow(r)
    e = alerts(p.text)["danger"] if p is not None else []
    ck.see("POST Delete/9900002 → %d, Location %s; thông báo lỗi %s" % (r.status_code, loc(r), e))
    ck.expect(r.status_code == 302 and "Không tìm thấy sinh viên." in e, "không báo 'Không tìm thấy sinh viên.'")


@testcase("TC_GR7_06", "Delete_Via_GET")
def _(ck):
    r = admin().get("/AdminSinhVien/Delete/9900004")
    ex = sv_exists(9900004)
    ck.see("GET /AdminSinhVien/Delete/9900004 → HTTP %d; 9900004 còn trong CSDL: %s" % (r.status_code, ex))
    ck.expect(ex, "sinh viên bị xóa bằng GET")


@testcase("TC_GR7_07", "Delete_No_Token")
def _(ck):
    r = admin().post("/AdminSinhVien/Delete/9900004", {}, with_token=False)
    ex = sv_exists(9900004)
    ck.see("POST Delete/9900004 không token → HTTP %d, Location '%s'; 9900004 còn: %s" % (r.status_code, loc(r), ex))
    ck.expect(ex, "sinh viên bị xóa dù không có token")


# ====================================================================== GR_08
@testcase("TC_GR8_02", "Class_No_Lecturer")
def _(ck):
    db_exec("IF NOT EXISTS (SELECT 1 FROM LopHocPhan WHERE ClassId=9901) INSERT INTO LopHocPhan (ClassId, TenMon, SoTinChi, ThoiGianHoc, SiSoToiDa, GiangVienId) VALUES (9901, N'Lớp kiểm thử tạm', 1, N'Chủ nhật', 5, NULL)")
    ck.see("tiền điều kiện: thêm lớp tạm 9901 (GiangVienId NULL, sĩ số 5) bằng SQL")
    r = admin().get("/AdminLopHocPhan")
    row = [x for x in table_rows(r.text) if x and x[0] == "9901"]
    ck.see("GET /AdminLopHocPhan → %d; dòng 9901: %s" % (r.status_code, row))
    ck.expect(row and row[0][4] == "Chưa phân công", "cột giảng viên không phải 'Chưa phân công'")
    ck.expect(row and row[0][5] == "0/5", "sĩ số không phải 0/5")


@testcase("TC_GR8_03", "Class_Students_101")
def _(ck):
    r = admin().get("/AdminLopSinhVien/Index/101")
    t = text(r.text)
    rows = table_rows(r.text)
    ids = [int(x[1]) for x in rows if len(x) > 1 and x[1].isdigit()]
    exp = [int(x[0]) for x in db("SELECT StudentId FROM DangKyHocPhan WHERE ClassId=101 ORDER BY StudentId")]
    dates_ok = all(re.fullmatch(r"\d{2}/\d{2}/\d{4} \d{2}:\d{2}", x[5]) for x in rows if len(x) > 5)
    siso = "%d/40" % len(exp)
    ck.see("HTTP %d; tiêu đề '%s'; có giảng viên 'Nguyễn Thị Hương': %s; có sĩ số '%s': %s; mã SV trong bảng %s (CSDL %s); dòng đầu %s" % (
        r.status_code, h2(r.text), "Nguyễn Thị Hương" in t, siso, siso in t, ids, exp, rows[0] if rows else None))
    ck.expect(h2(r.text) == "Sinh viên lớp 101 – Lập trình C#", "tiêu đề sai")
    ck.expect("Nguyễn Thị Hương" in t and siso in t, "thiếu giảng viên hoặc sĩ số")
    ck.expect(ids == exp, "danh sách sinh viên khác CSDL hoặc không sắp theo mã")
    ck.expect(rows and dates_ok, "ngày đăng ký không theo dd/MM/yyyy HH:mm")


@testcase("TC_GR8_04", "Class_No_Students")
def _(ck):
    try:
        r = admin().get("/AdminLopSinhVien/Index/9901")
        a = alerts(r.text)
        t = text(r.text)
        ck.see("GET /AdminLopSinhVien/Index/9901 → %d; tiêu đề '%s'; có 'Lớp chưa có sinh viên đăng ký.': %s" % (
            r.status_code, h2(r.text), "Lớp chưa có sinh viên đăng ký." in t))
        ck.expect("Lớp chưa có sinh viên đăng ký." in t, "không hiện 'Lớp chưa có sinh viên đăng ký.'")
    finally:
        db_exec("DELETE FROM LopHocPhan WHERE ClassId=9901")
        ck.see("đã xóa lớp tạm 9901")


@testcase("TC_GR8_05", "Class_NotFound")
def _(ck):
    a = admin()
    r = a.get("/AdminLopSinhVien/Index/9999")
    p = a.follow(r)
    e = alerts(p.text)["danger"] if p is not None else []
    ck.see("GET /AdminLopSinhVien/Index/9999 → %d, Location %s; thông báo lỗi %s" % (r.status_code, loc(r), e))
    ck.expect(r.status_code == 302 and loc(r) == "/AdminLopHocPhan", "không redirect về /AdminLopHocPhan")
    ck.expect("Không tìm thấy lớp học phần." in e, "thiếu 'Không tìm thấy lớp học phần.'")


@testcase("TC_GR8_06", "Class_Id_NonNumeric")
def _(ck):
    r = admin().get("/AdminLopSinhVien/Index/abc")
    shows = "Sinh viên lớp" in (h2(r.text) or "")
    ck.see("GET /AdminLopSinhVien/Index/abc → HTTP %d, Location '%s', tiêu đề '%s', hiển thị dữ liệu lớp: %s" % (
        r.status_code, loc(r), (re.search(r"<title>(.*?)</title>", r.text, re.S).group(1).strip()[:120] if "<title>" in r.text else ""), shows))
    ck.expect(not shows, "hiển thị dữ liệu lớp")


# ====================================================================== GR_09
def hoso_fields(body):
    m = re.search(r"<table[^>]*>(.*?)</table>", body or "", re.S)
    out = {}
    if m:
        for th, td in re.findall(r"<th[^>]*>(.*?)</th>\s*<td[^>]*>(.*?)</td>", m.group(1), re.S):
            out[text(th)] = text(td)
    return out


def hoso_edit(c, soDT, email, extra=()):
    return c.post("/HoSo/Edit", list(extra) + [("SoDT", soDT), ("Email", email)], token_from="/HoSo/Edit")


def contact(sid):
    return db("SELECT ISNULL(SoDT,'NULL'), ISNULL(Email,'NULL'), TenSV, ISNULL(Khoa,'NULL') FROM SinhVien WHERE StudentId=%d" % sid)[0]


def hoso_ok(ck, sid, soDT, email):
    c = sv(sid)
    r = hoso_edit(c, soDT, email)
    p = c.follow(r)
    msg = alerts(p.text)["success"] if p is not None else []
    row = contact(sid)
    ck.see("POST /HoSo/Edit SoDT=%r Email=%r → %d, Location %s; thông báo %s; CSDL SoDT/Email: %s" % (
        soDT, email, r.status_code, loc(r), msg, row[:2]))
    ck.expect(r.status_code == 302 and loc(r) == "/HoSo" and "Cập nhật hồ sơ thành công." in msg, "không cập nhật thành công")
    return c, p, row


def hoso_rejected(ck, field, msg, soDT, email):
    c = sv(2210010)
    before = contact(2210010)
    r = hoso_edit(c, soDT, email)
    f, s = val_errors(r.text)
    after = contact(2210010)
    ck.see("POST /HoSo/Edit SoDT=%r Email=%r → HTTP %d; lỗi %s; ô SĐT='%s', Email='%s'; CSDL trước=%s sau=%s" % (
        soDT, email, r.status_code, f, input_value(r.text, "SoDT"), input_value(r.text, "Email"), before[:2], after[:2]))
    ck.expect(r.status_code == 200 and f.get(field) == msg, "không báo '%s'" % msg)
    ck.expect(before == after, "CSDL bị thay đổi")
    return r


@testcase("TC_GR9_02", "Profile_Empty_Fields")
def _(ck):
    r = sv(9900004, "abc123").get("/HoSo")  # mật khẩu biên 6 ký tự đặt ở TC_GR5_04
    f = hoso_fields(r.text)
    ck.see("GET /HoSo (9900004) → %d; hồ sơ: %s" % (r.status_code, f))
    for k in ("Khoa", "Giới tính", "Số điện thoại", "Email"):
        ck.expect(f.get(k) == "—", "ô %s không hiện '—'" % k)


@testcase("TC_GR9_05", "Profile_Phone_9")
def _(ck):
    c, p, row = hoso_ok(ck, 2210010, "098877766", "lan.moi@test.local")
    ck.expect(row[0] == "098877766", "CSDL không lưu SĐT 9 số")


@testcase("TC_GR9_06", "Profile_Phone_15")
def _(ck):
    c, p, row = hoso_ok(ck, 2210010, "098877766655544", "lan.moi@test.local")
    ck.expect(row[0] == "098877766655544", "CSDL không lưu SĐT 15 số")


@testcase("TC_GR9_07", "Profile_Phone_8")
def _(ck):
    r = hoso_rejected(ck, "SoDT", "Số điện thoại chỉ gồm 9–15 chữ số.", "09887776", "lan.8so@test.local")
    ck.expect(input_value(r.text, "SoDT") == "09887776" and input_value(r.text, "Email") == "lan.8so@test.local", "không giữ dữ liệu đã nhập")


@testcase("TC_GR9_08", "Profile_Phone_16")
def _(ck):
    hoso_rejected(ck, "SoDT", "Số điện thoại chỉ gồm 9–15 chữ số.", "0988777666555444", "lan.moi@test.local")


@testcase("TC_GR9_09", "Profile_Phone_Letters")
def _(ck):
    hoso_rejected(ck, "SoDT", "Số điện thoại chỉ gồm 9–15 chữ số.", "09887abcde", "lan.moi@test.local")


@testcase("TC_GR9_10", "Profile_Email_Invalid")
def _(ck):
    hoso_rejected(ck, "Email", "Email không đúng định dạng.", "0988777666", "lan@@test")


@testcase("TC_GR9_11", "Profile_Email_101")
def _(ck):
    email = "b" * 90 + "@test.local"
    assert len(email) == 101
    hoso_rejected(ck, "Email", "Email tối đa 100 ký tự.", "0988777666", email)


@testcase("TC_GR9_12", "Profile_Tamper")
def _(ck):
    other_before = contact(2210011)
    me_before = contact(2210010)
    c = sv(2210010)
    r = hoso_edit(c, "0911000111", "gia@test.local", extra=[("StudentId", "2210011"), ("TenSV", "Tên Giả"), ("Khoa", "XX")])
    p = c.follow(r)
    me, other = contact(2210010), contact(2210011)
    ck.see("POST /HoSo/Edit kèm StudentId=2210011, TenSV, Khoa → %d, thông báo %s" % (r.status_code, alerts(p.text)["success"] if p is not None else "-"))
    ck.see("CSDL 2210010 trước=%s sau=%s; 2210011 trước=%s sau=%s" % (me_before, me, other_before, other))
    ck.expect(me[0] == "0911000111" and me[1] == "gia@test.local", "2210010 không được cập nhật SĐT/Email")
    ck.expect(me[2:] == me_before[2:], "họ tên/khoa 2210010 bị đổi")
    ck.expect(other == other_before, "dữ liệu 2210011 bị đổi")


@testcase("TC_GR9_13", "Profile_Clear")
def _(ck):
    c, p, row = hoso_ok(ck, 2210010, "", "")
    f = hoso_fields(c.get("/HoSo").text)
    ck.see("hồ sơ sau khi lưu: SĐT '%s', Email '%s'" % (f.get("Số điện thoại"), f.get("Email")))
    ck.expect(f.get("Số điện thoại") == "—" and f.get("Email") == "—", "không hiện '—'")


@testcase("TC_GR9_15", "Profile_Deleted_While_Logged_In")
def _(ck):
    a = admin()
    if not sv_exists(9900003):
        r = create(a, 9900003, TenSV="Bị Xóa Giữa Phiên")
        ck.see("tiền điều kiện: Admin tạo 9900003 → %d %s" % (r.status_code, loc(r)))
    s = sv(9900003, TEST_PW)
    r0 = s.get("/HoSo")
    ck.see("9900003 GET /HoSo trước khi bị xóa → %d (tiêu đề '%s')" % (r0.status_code, h2(r0.text)))
    rd = a.post("/AdminSinhVien/Delete/9900003", {}, token_from="/AdminSinhVien")
    ck.see("Admin xóa 9900003 → %d; còn trong CSDL: %s" % (rd.status_code, sv_exists(9900003)))
    r = s.get("/HoSo")
    sc = r.headers.get("Set-Cookie", "")
    ck.see("9900003 GET /HoSo sau khi bị xóa → %d, Location %s, Set-Cookie xóa QLSV.Auth: %s" % (
        r.status_code, loc(r), "QLSV.Auth=;" in sc))
    ck.expect(r.status_code == 302 and loc(r) == "/Account/Login", "không chuyển về /Account/Login")
    ck.expect("QLSV.Auth=;" in sc, "không đăng xuất (không xóa cookie)")
    p = s.follow(r)
    e = alerts(p.text)["danger"] if p is not None else []
    ck.see("thông báo: %s" % e)
    ck.expect("Tài khoản không còn tồn tại." in e, "thiếu 'Tài khoản không còn tồn tại.'")


# ====================================================================== GR_10
def register(c, class_id, extra=(), with_token=True):
    data = [("classId", str(class_id))] + list(extra) if class_id is not None else list(extra)
    return c.post("/DangKy/Register", data, token_from="/DangKy", with_token=with_token)


def reg_result(ck, c, r, label):
    p = c.follow(r) if r.status_code == 302 else None
    a = alerts(p.text) if p is not None else {"success": [], "danger": []}
    ck.see("%s → %d, Location '%s'; thông báo xanh %s, đỏ %s" % (label, r.status_code, loc(r), a["success"], a["danger"]))
    return a


@testcase("TC_GR10_03", "Register_Duplicate")
def _(ck):
    c = sv(2210005)
    before = dk_count(103)
    a = reg_result(ck, c, register(c, 103), "POST Register classId=103 (lần 2)")
    ck.see("sĩ số 103 trước/sau %d/%d; số dòng (2210005,103): %d" % (before, dk_count(103), dk_count(103, 2210005)))
    ck.expect("Bạn đã đăng ký lớp này rồi." in a["danger"], "thiếu 'Bạn đã đăng ký lớp này rồi.'")
    ck.expect(dk_count(103, 2210005) == 1 and dk_count(103) == before, "sĩ số/dữ liệu thay đổi")


@testcase("TC_GR10_04", "Register_NotFound")
def _(ck):
    c = sv(2210005)
    before = dk_count()
    a = reg_result(ck, c, register(c, 9999), "POST Register classId=9999")
    ck.see("DangKyHocPhan trước/sau %d/%d" % (before, dk_count()))
    ck.expect("Không tìm thấy lớp học phần." in a["danger"], "thiếu 'Không tìm thấy lớp học phần.'")
    ck.expect(dk_count() == before, "có dữ liệu mới")


@testcase("TC_GR10_05", "Register_Last_Seat")
def _(ck):
    c = sv(2210005)
    before = dk_count(106)
    a = reg_result(ck, c, register(c, 106), "POST Register classId=106 (sĩ số trước %d/3)" % before)
    ck.see("sĩ số 106 sau: %d/3" % dk_count(106))
    ck.expect(before == 2, "tiền điều kiện: lớp 106 không ở 2/3")
    ck.expect("Đăng ký lớp Tiếng Anh chuyên ngành thành công." in a["success"], "không báo đăng ký thành công")
    ck.expect(dk_count(106) == 3, "sĩ số không thành 3/3")


@testcase("TC_GR10_07", "Register_Full_Class")
def _(ck):
    c = sv(2210006)
    before = dk_count(106)
    a = reg_result(ck, c, register(c, 106), "POST Register classId=106 (2210006, sĩ số %d/3)" % before)
    ck.see("sĩ số 106 sau: %d/3" % dk_count(106))
    ck.expect("Lớp Tiếng Anh chuyên ngành đã đầy." in a["danger"], "thiếu 'Lớp Tiếng Anh chuyên ngành đã đầy.'")
    ck.expect(dk_count(106) == 3 and dk_count(106, 2210006) == 0, "vượt sĩ số")


@testcase("TC_GR10_08", "Register_Tamper_StudentId")
def _(ck):
    c = sv(2210006)
    a = reg_result(ck, c, register(c, 104, extra=[("StudentId", "2210010")]), "POST Register classId=104&StudentId=2210010 (phiên 2210006)")
    mine, other = dk_count(104, 2210006), dk_count(104, 2210010)
    ck.see("CSDL: (2210006,104)=%d, (2210010,104)=%d" % (mine, other))
    ck.expect(mine == 1 and other == 0, "đăng ký không ghi cho người đang đăng nhập")


@testcase("TC_GR10_09", "Register_Bad_ClassId")
def _(ck):
    c = sv(2210006)
    for label, extra in (("không có classId", []), ("classId=abc", [("classId", "abc")])):
        before = dk_count()
        r = register(c, None, extra=extra)
        a = alerts(c.follow(r).text) if r.status_code == 302 else {"success": []}
        ck.see("POST Register %s → HTTP %d, Location '%s', thông báo xanh %s; DangKyHocPhan trước/sau %d/%d" % (
            label, r.status_code, loc(r), a["success"], before, dk_count()))
        ck.expect(dk_count() == before and not a["success"], "%s tạo đăng ký" % label)


@testcase("TC_GR10_10", "Register_No_Token")
def _(ck):
    c = sv(2210006)
    r = register(c, 105, with_token=False)
    n = dk_count(105, 2210006)
    ck.see("POST Register classId=105 không token → HTTP %d, Location '%s'; (2210006,105)=%d" % (r.status_code, loc(r), n))
    ck.expect(n == 0, "đăng ký được dù không có token")


@testcase("TC_GR10_11", "Register_Via_GET")
def _(ck):
    c = sv(2210006)
    r = c.get("/DangKy/Register?classId=105")
    n = dk_count(105, 2210006)
    ck.see("GET /DangKy/Register?classId=105 → HTTP %d; (2210006,105)=%d" % (r.status_code, n))
    ck.expect(n == 0, "đăng ký được bằng GET")


@testcase("TC_GR10_12", "Register_Concurrent_Last_Seat")
def _(ck):
    # Chuẩn bị: 2210005 hủy lớp 106 để lớp về 2/3.
    c5 = sv(2210005)
    rc = c5.post("/DangKy/Cancel", [("classId", "106")], token_from="/DangKy/DaDangKy")
    ck.see("chuẩn bị: 2210005 hủy 106 → %d; sĩ số 106 = %d/3" % (rc.status_code, dk_count(106)))
    if dk_count(106) != 2:
        raise RuntimeError("Không đưa được lớp 106 về 2/3")
    ids = [2210007, 2210011, 2210012, 2210013, 2210016, 2210017, 2210018, 2210019]
    clients = [sv(i) for i in ids]
    toks = [token(c.get("/DangKy").text) for c in clients]
    barrier = threading.Barrier(len(ids))
    results = [None] * len(ids)

    def worker(i):
        barrier.wait()
        results[i] = clients[i].s.post("http://localhost:39357/DangKy/Register",
                                       data=[("__RequestVerificationToken", toks[i]), ("classId", "106")],
                                       allow_redirects=False, timeout=120)

    th = [threading.Thread(target=worker, args=(i,)) for i in range(len(ids))]
    [t.start() for t in th]
    [t.join() for t in th]
    outcome = {}
    for i, r in enumerate(results):
        a = alerts(clients[i].follow(r).text)
        outcome[ids[i]] = (a["success"] + a["danger"] + ["HTTP %d" % r.status_code])[0]
    ok = [k for k, v in outcome.items() if "thành công" in v]
    allowed = {"Lớp Tiếng Anh chuyên ngành đã đầy.", "Hệ thống đang bận, vui lòng thử lại."}
    others_ok = all(v in allowed for k, v in outcome.items() if k not in ok)
    final = dk_count(106)
    ck.see("8 request song song: %s" % "; ".join("%s: %s" % kv for kv in outcome.items()))
    ck.see("số thành công: %d; sĩ số 106 trong CSDL sau cùng: %d/3" % (len(ok), final))
    ck.expect(len(ok) == 1, "số request thành công khác 1")
    ck.expect(others_ok, "có request nhận thông báo ngoài 'đã đầy'/'đang bận'")
    ck.expect(final == 3, "sĩ số khác 3 (vượt hoặc thiếu)")


# ====================================================================== GR_11
def cancel(c, class_id, extra=(), with_token=True):
    return c.post("/DangKy/Cancel", [("classId", str(class_id))] + list(extra), token_from="/DangKy/DaDangKy", with_token=with_token)


@testcase("TC_GR11_05", "Reregister_After_Cancel")
def _(ck):
    c = sv(2210001)
    row = [x for x in table_rows(c.get("/DangKy").text) if x and x[0] == "102"]
    ck.see("trước khi bấm: dòng lớp 102 ở /DangKy: %s" % row)
    ck.expect(row and row[0][-1] == "Đăng ký", "lớp 102 không có nút Đăng ký")
    a = reg_result(ck, c, register(c, 102), "POST Register classId=102")
    ck.expect("Đăng ký lớp Cơ sở dữ liệu thành công." in a["success"], "không báo đăng ký thành công")
    ck.expect(dk_count(102, 2210001) == 1, "CSDL không có (2210001,102)")


@testcase("TC_GR11_06", "Cancel_Not_Registered")
def _(ck):
    c = sv(2210001)
    before = db("SELECT StudentId FROM DangKyHocPhan WHERE ClassId=105 ORDER BY StudentId")
    r = cancel(c, 105)
    a = reg_result(ck, c, r, "POST Cancel classId=105")
    after = db("SELECT StudentId FROM DangKyHocPhan WHERE ClassId=105 ORDER BY StudentId")
    ck.see("đăng ký lớp 105 trước=%s sau=%s" % (before, after))
    ck.expect(loc(r) == "/DangKy/DaDangKy" and "Bạn chưa đăng ký lớp này." in a["danger"], "không báo 'Bạn chưa đăng ký lớp này.'")
    ck.expect(before == after, "đăng ký lớp 105 bị đổi")


@testcase("TC_GR11_07", "Cancel_Tamper_StudentId")
def _(ck):
    c = sv(2210001)
    a = reg_result(ck, c, cancel(c, 105, extra=[("StudentId", "2210008")]), "POST Cancel classId=105&StudentId=2210008 (phiên 2210001)")
    n = dk_count(105, 2210008)
    ck.see("(2210008,105) còn: %d" % n)
    ck.expect("Bạn chưa đăng ký lớp này." in a["danger"], "không báo 'Bạn chưa đăng ký lớp này.'")
    ck.expect(n == 1, "hủy được đăng ký của người khác")


@testcase("TC_GR11_08", "Cancel_Twice")
def _(ck):
    c = sv(2210001)
    a1 = reg_result(ck, c, cancel(c, 102), "Lần 1 POST Cancel classId=102")
    a2 = reg_result(ck, c, cancel(c, 102), "Lần 2 POST Cancel classId=102")
    ck.expect("Đã hủy đăng ký lớp Cơ sở dữ liệu." in a1["success"], "lần 1 không hủy thành công")
    ck.expect("Bạn chưa đăng ký lớp này." in a2["danger"], "lần 2 không báo 'Bạn chưa đăng ký lớp này.'")


@testcase("TC_GR11_09", "Cancel_NotFound_Class")
def _(ck):
    c = sv(2210001)
    a = reg_result(ck, c, cancel(c, 9999), "POST Cancel classId=9999")
    ck.expect("Bạn chưa đăng ký lớp này." in a["danger"], "không báo 'Bạn chưa đăng ký lớp này.'")


@testcase("TC_GR11_10", "Cancel_No_Token")
def _(ck):
    c = sv(2210001)
    r = cancel(c, 101, with_token=False)
    n = dk_count(101, 2210001)
    ck.see("POST Cancel classId=101 không token → HTTP %d, Location '%s'; (2210001,101) còn: %d" % (r.status_code, loc(r), n))
    ck.expect(n == 1, "hủy được dù không có token")


# ====================================================================== GR_12
@testcase("TC_GR12_01", "E2E_Student_Lifecycle")
def _(ck):
    a = admin()
    expect_created(ck, a, 9900030, "Vòng Đời")
    s = sv(9900030, TEST_PW)
    ck.see("9900030 đăng nhập thành công")
    before = dk_count(104)
    ra = reg_result(ck, s, register(s, 104), "9900030 POST Register classId=104")
    ck.expect("Đăng ký lớp Lập trình Web thành công." in ra["success"], "đăng ký 104 không thành công")
    p = a.get("/AdminLopSinhVien/Index/104")
    ids = [x[1] for x in table_rows(p.text)]
    siso = re.search(r"(\d+)/45", text(p.text))
    ck.see("Admin xem lớp 104: có 9900030: %s; sĩ số hiển thị %s (trước %d)" % ("9900030" in ids, siso.group(0) if siso else None, before))
    ck.expect("9900030" in ids and siso and int(siso.group(1)) == before + 1, "Admin không thấy 9900030 trong lớp 104 hoặc sĩ số sai")
    rd = a.post("/AdminSinhVien/Delete/9900030", {}, token_from="/AdminSinhVien")
    msg = alerts(a.follow(rd).text)["success"]
    ck.see("Admin xóa 9900030 → %d, thông báo %s" % (rd.status_code, msg))
    ck.expect("Đã xóa sinh viên 9900030." in msg, "không báo đã xóa")
    p = a.get("/AdminLopSinhVien/Index/104")
    ids = [x[1] for x in table_rows(p.text)]
    siso = re.search(r"(\d+)/45", text(p.text))
    ck.see("sau khi xóa, lớp 104: có 9900030: %s; sĩ số %s" % ("9900030" in ids, siso.group(0) if siso else None))
    ck.expect("9900030" not in ids and siso and int(siso.group(1)) == before, "9900030 vẫn trong lớp hoặc sĩ số không giảm")
    c = Client("sv9900030-relogin")
    r = c.login("9900030", TEST_PW)
    ck.see("9900030 đăng nhập lại → HTTP %d, thông báo %s" % (r.status_code, all_errors(r.text)))
    ck.expect(MSG_BAD_LOGIN in all_errors(r.text), "vẫn đăng nhập được")


@testcase("TC_GR12_02", "E2E_Profile_To_Admin")
def _(ck):
    hoso_ok(ck, 2210010, "0977000111", "lan.e2e@test.local")
    r = admin().get("/AdminSinhVien", params={"keyword": "2210010"})
    rows = table_rows(r.text)
    ck.see("Admin tìm 2210010: %s" % rows)
    ck.expect(rows and rows[0][4] == "0977000111" and rows[0][5] == "lan.e2e@test.local", "Admin không thấy SĐT/Email mới")


@testcase("TC_GR12_03", "E2E_Admin_Rename")
def _(ck):
    a = admin()
    row = sv_row(9900001)
    vals = [None if v == "NULL" else v for v in row]
    r = edit(a, 9900001, {"TenSV": "Kiểm Thử Đổi Tên", "Khoa": vals[1] or "", "Gender": vals[2] or "", "SoDT": vals[3] or "", "Email": vals[4] or ""})
    msg = alerts(a.follow(r).text)["success"]
    ck.see("Admin sửa họ tên 9900001 → %d, thông báo %s" % (r.status_code, msg))
    ck.expect("Đã cập nhật sinh viên 9900001." in msg, "không cập nhật được")
    f = hoso_fields(sv(9900001, TEST_PW).get("/HoSo").text)
    ck.see("hồ sơ 9900001: Họ tên '%s'" % f.get("Họ tên"))
    ck.expect(f.get("Họ tên") == "Kiểm Thử Đổi Tên", "hồ sơ không hiện họ tên mới")


# ====================================================================== prep
def prep_gr7():
    """TC_GR7_03: 9900002 đăng ký lớp 105 trước khi bị xóa."""
    s = sv(9900002, TEST_PW)
    r = register(s, 105)
    log_line("PREP gr7: 9900002 đăng ký 105 → %d; (9900002,105)=%d; sĩ số 105=%d" % (r.status_code, dk_count(105, 9900002), dk_count(105)))
    print("prep gr7: (9900002,105)=%d, sĩ số 105=%d" % (dk_count(105, 9900002), dk_count(105)))


PREPS = {"prep:gr7": prep_gr7}


if __name__ == "__main__":
    if not ADMIN_PW or not SV_PW:
        sys.exit("Cần đặt QLSV_ADMIN_PW và QLSV_SV_PW (mật khẩu mẫu trong README).")
    args = sys.argv[1:]
    for a in args:
        if a in PREPS:
            PREPS[a]()
    sel = [x for x in args if x not in PREPS]
    for tcid, label, fn in REGISTRY:
        if any(tcid == x or tcid.startswith("TC_" + x + "_") for x in sel):
            run(tcid, label, fn)

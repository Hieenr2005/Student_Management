# -*- coding: utf-8 -*-
"""Thư viện dùng chung cho script kiểm thử API hộp đen.

- Mọi request đi qua Burp Proxy (127.0.0.1:8080) để có trong HTTP history.
- Mỗi test case ghi lại toàn bộ request/response của nó (đã che cookie, token, mật khẩu thật).
- Kiểm chứng CSDL bằng sqlcmd, chỉ SELECT (trừ hàm db_exec dùng cho tiền điều kiện/dọn dẹp có ghi rõ).
"""
import datetime
import html
import json
import os
import re
import subprocess
import tempfile
import traceback

import requests

BASE = "http://localhost:39357"
PROXIES = {"http": "http://127.0.0.1:8080", "https": "http://127.0.0.1:8080"}
SQL_SERVER = r".\SQL2022"
DB_NAME = "QuanLySinhVien"

ADMIN_PW = os.environ.get("QLSV_ADMIN_PW", "")
SV_PW = os.environ.get("QLSV_SV_PW", "")
TEST_PW = "Test@123"
SECRETS = [p for p in (ADMIN_PW, SV_PW) if p]

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))  # Test/Blackbox Testing
REQ_DIR = os.path.join(ROOT, "Evidence", "API_Requests")
RES_DIR = os.path.join(ROOT, "Evidence", "API_Responses")
LOG_DIR = os.path.join(ROOT, "Evidence", "Logs")
RESULTS = os.path.join(ROOT, "Test Execution", "Actual_Results", "results.json")

_recorder = None  # list các response của test case đang chạy


# ---------------------------------------------------------------- HTTP client
class Client:
    def __init__(self, name):
        self.name = name
        self.s = requests.Session()
        self.s.trust_env = False  # không để biến môi trường/registry bỏ qua proxy cho localhost
        self.s.proxies = PROXIES
        self.s.headers["User-Agent"] = "QLSV-BlackBox-Test/1.0 (%s)" % name
        self.s.hooks["response"].append(self._hook)

    def _hook(self, r, *a, **k):
        if _recorder is not None:
            _recorder.append((self.name, r))

    def get(self, path, **kw):
        return self.s.get(BASE + path, allow_redirects=False, timeout=60, **kw)

    def post(self, path, data, token_from=None, with_token=True, **kw):
        """POST form. Token lấy từ trang token_from (mặc định chính path) nếu with_token."""
        data = list(data.items()) if isinstance(data, dict) else list(data)
        if with_token:
            page = self.get(token_from or path)
            tok = token(page.text)
            if tok is None:
                raise RuntimeError("Không tìm thấy anti-forgery token ở %s (HTTP %s)" % (token_from or path, page.status_code))
            data = [("__RequestVerificationToken", tok)] + data
        return self.s.post(BASE + path, data=data, allow_redirects=False, timeout=60, **kw)

    def follow(self, r):
        l = loc(r)
        return self.get(l) if l else None

    def login(self, username, password, return_url=None):
        data = {"Username": username, "Password": password}
        if return_url is not None:
            data["ReturnUrl"] = return_url
        return self.post("/Account/Login", data)

    def has_auth(self):
        return any(c.name == "QLSV.Auth" and c.value for c in self.s.cookies)


def login_as(username, password, name=None):
    c = Client(name or username)
    r = c.login(username, password)
    if r.status_code != 302 or not c.has_auth():
        raise RuntimeError("Đăng nhập %s thất bại (HTTP %s)" % (username, r.status_code))
    return c


# ---------------------------------------------------------------- HTML parsing
def token(body):
    m = re.search(r'name="__RequestVerificationToken" type="hidden" value="([^"]+)"', body or "")
    return m.group(1) if m else None


def text(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment or ""))).strip()


def alerts(body):
    """{'success': [...], 'danger': [...], 'info': [...]} từ các div.alert."""
    out = {"success": [], "danger": [], "info": []}
    for kind, inner in re.findall(r'<div class="alert alert-(success|danger|info)[^"]*"[^>]*>(.*?)</div>', body or "", re.S):
        out[kind].append(text(inner))
    return out


def val_errors(body):
    """Thông báo lỗi validation: theo trường (field-validation-error) và tổng (validation-summary-errors)."""
    fields = {}
    for name, inner in re.findall(r'<span class="field-validation-error[^"]*" data-valmsg-for="([^"]+)"[^>]*>(.*?)</span>', body or "", re.S):
        fields[name] = text(inner)
    summary = []
    m = re.search(r'<div class="validation-summary-errors[^"]*"[^>]*>(.*?)</div>', body or "", re.S)
    if m:
        summary = [text(li) for li in re.findall(r"<li>(.*?)</li>", m.group(1), re.S) if text(li)]
    return fields, summary


def all_errors(body):
    f, s = val_errors(body)
    return list(f.values()) + s


def input_value(body, name):
    m = re.search(r'<input[^>]*name="%s"[^>]*>' % re.escape(name), body or "")
    if not m:
        return None
    v = re.search(r'value="([^"]*)"', m.group(0))
    return html.unescape(v.group(1)) if v else ""


def table_rows(body):
    m = re.search(r"<tbody>(.*?)</tbody>", body or "", re.S)
    if not m:
        return []
    rows = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", m.group(1), re.S):
        rows.append([text(td) for td in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)])
    return rows


def h2(body):
    m = re.search(r"<h2[^>]*>(.*?)</h2>", body or "", re.S)
    return text(m.group(1)) if m else None


def loc(r):
    """Location của redirect, bỏ phần http://localhost:39357 nếu server trả URL tuyệt đối (OWIN làm vậy)."""
    l = r.headers.get("Location", "") if r is not None else ""
    return l[len(BASE):] if l.startswith(BASE) else l


# ---------------------------------------------------------------- Database
def _sqlcmd(sql):
    # Ghi kết quả ra file (-o): khi xuất ra stdout, sqlcmd làm hỏng ký tự tiếng Việt dù có -f 65001.
    fd, tmp = tempfile.mkstemp(suffix=".txt")
    os.close(fd)
    try:
        cmd = ["sqlcmd", "-S", SQL_SERVER, "-E", "-C", "-d", DB_NAME, "-h", "-1", "-W", "-s", "\t",
               "-f", "65001", "-b", "-o", tmp, "-Q", "SET NOCOUNT ON; " + sql]
        p = subprocess.run(cmd, capture_output=True)
        with open(tmp, encoding="utf-8-sig", errors="replace") as f:
            out = f.read()
    finally:
        os.remove(tmp)
    if p.returncode != 0:
        raise RuntimeError("sqlcmd lỗi: %s %s" % (out, p.stderr.decode("utf-8", "replace")))
    return out


def db(sql):
    """SELECT → list các dòng (list chuỗi). NULL trả về 'NULL'."""
    return [line.split("\t") for line in _sqlcmd(sql).splitlines() if line.strip() != ""]


def db1(sql):
    rows = db(sql)
    return rows[0][0] if rows else None


def db_exec(sql):
    """Chỉ dùng cho tiền điều kiện/dọn dẹp đã ghi trong Test Plan mục 6.6."""
    _sqlcmd(sql)
    log_line("DB_EXEC: " + sql)


def dk_count(class_id=None, student_id=None):
    w = []
    if class_id is not None:
        w.append("ClassId=%d" % class_id)
    if student_id is not None:
        w.append("StudentId=%d" % student_id)
    return int(db1("SELECT COUNT(*) FROM DangKyHocPhan" + (" WHERE " + " AND ".join(w) if w else "")))


def sv_exists(sid):
    return int(db1("SELECT COUNT(*) FROM SinhVien WHERE StudentId=%d" % sid)) == 1


def sv_count():
    return int(db1("SELECT COUNT(*) FROM SinhVien"))


# ---------------------------------------------------------------- Evidence
def _redact(s):
    s = re.sub(r"(QLSV\.Auth|__RequestVerificationToken|ASP\.NET_SessionId)=([^;\s&]+)", r"\1=[REDACTED]", s)
    s = re.sub(r'(name="__RequestVerificationToken" type="hidden" value=")[^"]+', r"\1[REDACTED]", s)
    for sec in SECRETS:
        s = s.replace("Password=" + requests.utils.quote(sec, safe=""), "Password=[REDACTED]")
    return s


def _fmt_req(req):
    path = req.path_url
    lines = ["%s %s HTTP/1.1" % (req.method, path), "Host: localhost:39357"]
    for k, v in req.headers.items():
        lines.append("%s: %s" % (k, v))
    body = req.body or ""
    if isinstance(body, bytes):
        body = body.decode("utf-8", "replace")
    readable = requests.utils.unquote_unreserved(body) if body else ""
    out = "\n".join(lines) + "\n\n" + body
    if body:
        out += "\n\n# Body đã giải mã URL để dễ đọc:\n# " + requests.utils.unquote(readable.replace("+", " "))
    return _redact(out)


def _fmt_res(r):
    lines = ["HTTP/1.1 %d %s" % (r.status_code, r.reason)]
    for k, v in r.headers.items():
        lines.append("%s: %s" % (k, v))
    body = r.content.decode("utf-8", "replace")
    return _redact("\n".join(lines) + "\n\n" + body)


def save_evidence(tcid, label, records, note=""):
    req_name = "%s_%s_Request.txt" % (tcid, label)
    res_name = "%s_%s_Response.txt" % (tcid, label)
    head = "# Test Case: %s\n# Thời điểm: %s\n# Gửi qua Burp Proxy 127.0.0.1:8080 tới %s\n# Cookie, anti-forgery token và mật khẩu thật đã che bằng [REDACTED].\n" % (
        tcid, datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), BASE)
    if note:
        head += "# " + note + "\n"
    reqs, ress = [head], [head]
    for i, (who, r) in enumerate(records, 1):
        sep = "\n==================== Bước %d (%s) ====================\n" % (i, who)
        reqs.append(sep + _fmt_req(r.request))
        ress.append(sep + _fmt_res(r))
    with open(os.path.join(REQ_DIR, req_name), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(reqs))
    with open(os.path.join(RES_DIR, res_name), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(ress))
    return ["Evidence/API_Requests/" + req_name, "Evidence/API_Responses/" + res_name]


# ---------------------------------------------------------------- Results
_LOG_FILE = os.path.join(LOG_DIR, "API_Run_%s.log" % datetime.datetime.now().strftime("%Y%m%d"))


def log_line(s):
    with open(_LOG_FILE, "a", encoding="utf-8") as f:
        f.write("[%s] %s\n" % (datetime.datetime.now().strftime("%H:%M:%S"), _redact(s)))


def load_results():
    if os.path.exists(RESULTS):
        with open(RESULTS, encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_result(tcid, status, actual, evidence, defect=None):
    res = load_results()
    res[tcid] = {"status": status, "actual": actual, "evidence": evidence,
                 "defect": defect or res.get(tcid, {}).get("defect"),
                 "executed_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    with open(RESULTS, "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)


class Check:
    """Gom quan sát và điều kiện của một test case."""

    def __init__(self):
        self.obs = []
        self.fails = []

    def see(self, s):
        self.obs.append(s)

    def expect(self, cond, desc):
        if not cond:
            self.fails.append(desc)
        return cond


REGISTRY = []


def testcase(tcid, label):
    def deco(fn):
        REGISTRY.append((tcid, label, fn))
        return fn
    return deco


def run(tcid, label, fn):
    global _recorder
    _recorder = []
    ck = Check()
    status, note = None, ""
    try:
        fn(ck)
        status = "FAIL" if ck.fails else "PASS"
    except Exception as e:  # lỗi của script hoặc môi trường, không phải kết quả test
        status = "BLOCKED"
        ck.see("Script dừng do lỗi: %s" % e)
        note = traceback.format_exc().replace("\n", " | ")
    actual = "; ".join(ck.obs)
    if ck.fails:
        actual += ". Khác kỳ vọng: " + "; ".join(ck.fails)
    ev = save_evidence(tcid, label, _recorder, note) if _recorder else []
    _recorder = None
    save_result(tcid, status, actual, ev)
    log_line("%s %s – %s" % (tcid, status, actual))
    print("%-11s %-7s %s" % (tcid, status, actual[:220]))
    return status

# -*- coding: utf-8 -*-
"""Sinh Test Cases/Blackbox_Test_Cases.md từ tc_defs.py và Actual_Results/results.json.

Chạy: python gen_docs.py   (từ bất kỳ thư mục nào)
Test case chưa có trong results.json được ghi "Chưa thực thi" / NOT RUN.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from tc_defs import GROUPS, TCS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))  # Test/Blackbox Testing
RESULTS = os.path.join(ROOT, "Test Execution", "Actual_Results", "results.json")
OUT = os.path.join(ROOT, "Test Cases", "Blackbox_Test_Cases.md")

TECH = {
    "EP": "Phân vùng tương đương", "BVA": "Phân tích giá trị biên", "DT": "Bảng quyết định",
    "ST": "Chuyển trạng thái", "UC": "Ca sử dụng", "EG": "Đoán lỗi", "API": "API hộp đen",
}


def cell(s):
    return (s or "").replace("|", "\\|").replace("\n", "<br>")


def load_results():
    if not os.path.exists(RESULTS):
        return {}
    with open(RESULTS, encoding="utf-8") as f:
        return json.load(f)


def main():
    res = load_results()
    out = []
    w = out.append
    w("# Test Case – Kiểm thử hộp đen hệ thống Quản lý Sinh viên\n")
    w("Tài liệu này sinh tự động từ `Test Execution/Scripts/tc_defs.py` (định nghĩa test case) và "
      "`Test Execution/Actual_Results/results.json` (kết quả thực thi). Sửa test case ở `tc_defs.py`, "
      "rồi chạy `python gen_docs.py` để cập nhật file này.\n")
    w("- Mật khẩu mẫu ghi là `<MK_ADMIN>` / `<MK_SV>`: xem mục *Tài khoản mẫu* trong `README.md` ở gốc repo.")
    w("- Sinh viên kiểm thử do tester tạo có mã `99000xx`, mật khẩu `Test@123` (dữ liệu giả, chỉ dùng trên máy local).")
    w("- Cột *Kết quả thực tế* bắt đầu bằng trạng thái: **PASS**, **FAIL**, **BLOCKED**, **NOT RUN**, **NEEDS CLARIFICATION**.")
    w("- Ký hiệu kỹ thuật: " + "; ".join("`%s` = %s" % kv for kv in TECH.items()) + ".\n")

    w("## Tổng quan Test Group\n")
    w("| Test Group ID | Mô tả | Số test case |")
    w("|---|---|---:|")
    total = 0
    for g, d in GROUPS:
        n = len(TCS[g]); total += n
        w("| %s | %s | %d |" % (g, d, n))
    w("| **Tổng** | | **%d** |\n" % total)

    for g, d in GROUPS:
        w("## %s – %s\n" % (g, d))
        w("| Test GR | Mô tả | TestcaseID | Mô tả Test Case | Đầu vào | Kết quả kỳ vọng | Kết quả thực tế |")
        w("|---|---|---|---|---|---|---|")
        for t in TCS[g]:
            r = res.get(t["id"])
            actual = "**%s** – %s" % (r["status"], r["actual"]) if r else "Chưa thực thi"
            w("| %s | %s | %s | %s | %s | %s | %s |" % (
                g, cell(d), t["id"], cell(t["desc"]), cell(t["input"]), cell(t["expected"]), cell(actual)))
        w("")
        w("**Thông tin bổ sung**\n")
        w("| TestcaseID | Kỹ thuật | Ưu tiên | Cách thực thi | Nguồn yêu cầu | Trạng thái | Bằng chứng | Defect ID |")
        w("|---|---|---|---|---|---|---|---|")
        for t in TCS[g]:
            r = res.get(t["id"]) or {}
            ev = "<br>".join("`%s`" % e for e in r.get("evidence", [])) or "—"
            w("| %s | %s | %s | %s | %s | %s | %s | %s |" % (
                t["id"], t["tech"], t["prio"],
                "Trình duyệt (Playwright)" if t["mode"] == "UI" else "HTTP qua Burp",
                cell(t["ref"]), r.get("status", "NOT RUN"), ev, r.get("defect", "—") or "—"))
        w("")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print("Wrote", OUT, "-", total, "test cases,", len(res), "results")


if __name__ == "__main__":
    main()

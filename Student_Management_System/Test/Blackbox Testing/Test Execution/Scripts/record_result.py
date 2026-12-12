# -*- coding: utf-8 -*-
"""Ghi kết quả một test case chạy trên giao diện (Playwright) vào results.json.

    python record_result.py TC_GR1_01 PASS "Kết quả thực tế quan sát được" Evidence/Screenshots/TC_GR1_01_PASS.png [...]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlsv import save_result, log_line  # noqa: E402

STATUSES = {"PASS", "FAIL", "BLOCKED", "NOT RUN", "NEEDS CLARIFICATION"}

if __name__ == "__main__":
    tcid, status, actual, *evidence = sys.argv[1:]
    if status not in STATUSES:
        sys.exit("Trạng thái không hợp lệ: " + status)
    # Ảnh chụp tạm "<tên>_tmp.png" được đổi tên theo trạng thái: TC_GR1_01_PASS.png
    shots = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "Evidence", "Screenshots")
    final = []
    for e in evidence:
        if e.endswith("_tmp.png"):
            src = os.path.join(shots, os.path.basename(e))
            dst_name = os.path.basename(e)[:-len("_tmp.png")] + "_%s.png" % status.replace(" ", "_")
            os.replace(src, os.path.join(shots, dst_name))
            e = "Evidence/Screenshots/" + dst_name
        final.append(e)
    evidence = final
    save_result(tcid, status, actual, evidence)
    log_line("%s %s – %s (UI)" % (tcid, status, actual))
    print(tcid, status)

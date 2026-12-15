import json
import os
import subprocess
import datetime
import xml.etree.ElementTree as ET

root = ET.parse("reports/junit.xml").getroot()
suites = root.findall("testsuite") if root.tag == "testsuites" else [root]

tests = []
for suite in suites:
    for tc in suite.findall("testcase"):
        if tc.find("failure") is not None or tc.find("error") is not None:
            status = "failed"
        elif tc.find("skipped") is not None:
            status = "skipped"
        else:
            status = "passed"
        tests.append({
            "name": f'{tc.get("classname", "")}.{tc.get("name", "")}',
            "status": status,
            "time_seconds": float(tc.get("time", 0)),
        })

try:
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
except Exception:
    commit = "unknown"

passed = sum(t["status"] == "passed" for t in tests)
failed = sum(t["status"] == "failed" for t in tests)
skipped = sum(t["status"] == "skipped" for t in tests)

report = {
    "student_reg_no": "FA23-BSE-056",
    "status": "failed" if failed > 0 else "passed",
    "commit_sha": commit,
    "job_name": os.environ.get("JOB_NAME", "unknown"),
    "build_number": os.environ.get("BUILD_NUMBER", "unknown"),
    "agent_name": os.environ.get("NODE_NAME", "unknown"),
    "timestamp": datetime.datetime.now().isoformat(timespec="seconds"),
    "total": len(tests),
    "passed": passed,
    "failed": failed,
    "skipped": skipped,
    "tests": tests,
}

os.makedirs("reports", exist_ok=True)
with open("reports/report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2)
print(json.dumps(report, indent=2))
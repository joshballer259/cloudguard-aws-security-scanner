

import json
from datetime import datetime, timezone
from pathlib import Path

from iam_checker import check_iam_policy
from scanner import run_s3_scan


def generate_report():
    sample_policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": "*",
                "Resource": "*"
            }
        ]
    }

    iam_findings = check_iam_policy(sample_policy)
    s3_results = run_s3_scan()

    checks = {
        "s3_public_access": s3_results["public_access"],
        "s3_encryption": s3_results["encryption"],
        "iam_sample_policy": {
            "source": "sample_policy",
            "status": "FAIL" if iam_findings else "PASS",
            "findings": iam_findings
        }
    }

    report = {
        "project": "CloudGuard",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "bucket": s3_results["bucket"],
        "checks": checks,
        "summary": {
            "total_checks": len(checks),
            "passed": sum(
                c["status"] == "PASS"
                for c in checks.values()
            ),
            "failed": sum(
                c["status"] == "FAIL"
                for c in checks.values()
            ),
            "errors": sum(
                c["status"] == "ERROR"
                for c in checks.values()
            ),
            "high_severity": sum(
                f["severity"] == "HIGH"
                for f in iam_findings
            )
        }
    }

    output_dir = Path("reports")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "security_report.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"Report saved to: {output_file}")
    print(json.dumps(report["summary"], indent=4))


if __name__ == "__main__":
    generate_report()

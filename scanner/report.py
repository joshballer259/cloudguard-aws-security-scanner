
import json
from datetime import datetime, timezone
from pathlib import Path

from iam_checker import check_iam_policy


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

    report = {
        "project": "CloudGuard",
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "checks": {
            "iam_sample_policy": {
                "source": "sample_policy",
                "status": (
                    "FAIL" if iam_findings else "PASS"
                ),
                "findings": iam_findings
            }
        },
        "summary": {
            "total_findings": len(iam_findings),
            "high_severity": sum(
                1 for finding in iam_findings
                if finding["severity"] == "HIGH"
            )
        }
    }

    output_dir = Path("reports")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "security_report.json"

    with output_file.open(
        "w", encoding="utf-8"
    ) as file:
        json.dump(report, file, indent=4)

    print(f"Report saved to: {output_file}")


if __name__ == "__main__":
    generate_report()

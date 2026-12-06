
import json


def check_iam_policy(policy):
    """
    Check an IAM policy for overly broad permissions.
    Returns a list of security findings.
    """

    findings = []

    statements = policy.get("Statement", [])

    if isinstance(statements, dict):
        statements = [statements]

    for statement in statements:
        if statement.get("Effect") != "Allow":
            continue

        actions = statement.get("Action", [])
        resources = statement.get("Resource", [])

        if isinstance(actions, str):
            actions = [actions]

        if isinstance(resources, str):
            resources = [resources]

        if "*" in actions and "*" in resources:
            findings.append({
                "severity": "HIGH",
                "issue": "Full wildcard permissions",
                "description": (
                    "Policy allows all actions on all resources."
                )
            })

        elif "*" in actions:
            findings.append({
                "severity": "HIGH",
                "issue": "Wildcard actions",
                "description": (
                    "Policy allows all actions on specified resources."
                )
            })

        elif "*" in resources:
            findings.append({
                "severity": "MEDIUM",
                "issue": "Wildcard resources",
                "description": (
                    "Policy uses Resource '*'. "
                    "Review whether this is necessary."
                )
            })

    return findings


def main():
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

    findings = check_iam_policy(sample_policy)

    print("\nCLOUDGUARD - IAM POLICY CHECK")

    if findings:
        for finding in findings:
            print(
                f"[{finding['severity']}] "
                f"{finding['issue']}"
            )
            print(f"  {finding['description']}")
    else:
        print("[PASS] No wildcard issues detected.")

    print("\nIAM check complete!")


if __name__ == "__main__":
    main()

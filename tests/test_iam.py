
import sys
import unittest
from pathlib import Path

# Allow tests to import the scanner module
sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "scanner")
)

from iam_checker import check_iam_policy


class TestIAMChecker(unittest.TestCase):

    def test_admin_permissions(self):
        policy = {
            "Statement": [{
                "Effect": "Allow",
                "Action": "*",
                "Resource": "*"
            }]
        }

        findings = check_iam_policy(policy)

        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "HIGH")

    def test_restricted_permissions(self):
        policy = {
            "Statement": [{
                "Effect": "Allow",
                "Action": "s3:GetObject",
                "Resource": "arn:aws:s3:::example-bucket/*"
            }]
        }

        findings = check_iam_policy(policy)

        self.assertEqual(len(findings), 0)

    def test_wildcard_resources(self):
        policy = {
            "Statement": [{
                "Effect": "Allow",
                "Action": "s3:ListAllMyBuckets",
                "Resource": "*"
            }]
        }

        findings = check_iam_policy(policy)

        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "MEDIUM")

    def test_explicit_deny(self):
        policy = {
            "Statement": [{
                "Effect": "Deny",
                "Action": "*",
                "Resource": "*"
            }]
        }

        findings = check_iam_policy(policy)

        self.assertEqual(len(findings), 0)


if __name__ == "__main__":
    unittest.main()

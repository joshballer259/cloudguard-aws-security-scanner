
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "scanner")
)

from scanner import check_public_access, check_encryption


class TestS3Scanner(unittest.TestCase):

    def test_secure_public_access(self):
        s3 = Mock()
        s3.get_public_access_block.return_value = {
            "PublicAccessBlockConfiguration": {
                "BlockPublicAcls": True,
                "IgnorePublicAcls": True,
                "BlockPublicPolicy": True,
                "RestrictPublicBuckets": True
            }
        }

        result = check_public_access(s3, "test-bucket")
        self.assertEqual(result["status"], "PASS")

    def test_insecure_public_access(self):
        s3 = Mock()
        s3.get_public_access_block.return_value = {
            "PublicAccessBlockConfiguration": {
                "BlockPublicAcls": False,
                "IgnorePublicAcls": True,
                "BlockPublicPolicy": True,
                "RestrictPublicBuckets": True
            }
        }

        result = check_public_access(s3, "test-bucket")
        self.assertEqual(result["status"], "FAIL")

    def test_encryption_enabled(self):
        s3 = Mock()
        s3.get_bucket_encryption.return_value = {
            "ServerSideEncryptionConfiguration": {
                "Rules": [
                    {
                        "ApplyServerSideEncryptionByDefault": {
                            "SSEAlgorithm": "AES256"
                        }
                    }
                ]
            }
        }

        result = check_encryption(s3, "test-bucket")
        self.assertEqual(result["status"], "PASS")

    def test_encryption_missing(self):
        s3 = Mock()
        s3.get_bucket_encryption.return_value = {
            "ServerSideEncryptionConfiguration": {
                "Rules": []
            }
        }

        result = check_encryption(s3, "test-bucket")
        self.assertEqual(result["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()

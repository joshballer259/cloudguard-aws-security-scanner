
import boto3
from botocore.exceptions import ClientError

# CloudGuard configuration
BUCKET_NAME = "josh-uvu-terraform-lab-2026"
AWS_PROFILE = "terraform-lab"

session = boto3.Session(
    profile_name=AWS_PROFILE,
    region_name="us-west-2"
)

s3 = session.client("s3")


def check_public_access():
    print("\n[1] Checking S3 Public Access...")

    try:
        response = s3.get_public_access_block(
            Bucket=BUCKET_NAME
        )

        settings = response["PublicAccessBlockConfiguration"]

        for setting, enabled in settings.items():
            status = "PASS" if enabled else "FAIL"
            print(f"  [{status}] {setting}: {enabled}")

    except ClientError as error:
        print(f"  [ERROR] {error}")


def check_encryption():
    print("\n[2] Checking S3 Encryption...")

    try:
        response = s3.get_bucket_encryption(
            Bucket=BUCKET_NAME
        )

        rules = response[
            "ServerSideEncryptionConfiguration"
        ]["Rules"]

        for rule in rules:
            algorithm = rule[
                "ApplyServerSideEncryptionByDefault"
            ]["SSEAlgorithm"]

            print(f"  [PASS] Encryption: {algorithm}")

    except ClientError as error:
        print(f"  [ERROR] {error}")


def main():
    print("=" * 45)
    print("CLOUDGUARD - AWS SECURITY SCANNER")
    print("=" * 45)

    check_public_access()
    check_encryption()

    print("\nScan complete!")


if __name__ == "__main__":
    main()

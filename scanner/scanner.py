
import boto3
from botocore.exceptions import ClientError, BotoCoreError

BUCKET_NAME = "josh-uvu-terraform-lab-2026"
AWS_PROFILE = "terraform-lab"
AWS_REGION = "us-west-2"


def check_public_access(s3, bucket):
    """Check the four S3 Block Public Access settings."""

    try:
        response = s3.get_public_access_block(Bucket=bucket)
        settings = response["PublicAccessBlockConfiguration"]

        required = [
            "BlockPublicAcls",
            "IgnorePublicAcls",
            "BlockPublicPolicy",
            "RestrictPublicBuckets"
        ]

        results = {
            name: settings.get(name, False)
            for name in required
        }

        return {
            "status": "PASS" if all(results.values()) else "FAIL",
            "settings": results
        }

    except (ClientError, BotoCoreError) as error:
        return {
            "status": "ERROR",
            "error": str(error)
        }


def check_encryption(s3, bucket):
    """Check the bucket's default encryption configuration."""

    try:
        response = s3.get_bucket_encryption(Bucket=bucket)

        rules = response[
            "ServerSideEncryptionConfiguration"
        ]["Rules"]

        algorithms = [
            rule["ApplyServerSideEncryptionByDefault"]["SSEAlgorithm"]
            for rule in rules
        ]

        return {
            "status": "PASS" if algorithms else "FAIL",
            "algorithms": algorithms
        }

    except (ClientError, BotoCoreError) as error:
        return {
            "status": "ERROR",
            "error": str(error)
        }


def run_s3_scan():
    """Run the S3 security checks and return their results."""

    session = boto3.Session(
        profile_name=AWS_PROFILE,
        region_name=AWS_REGION
    )

    s3 = session.client("s3")

    return {
        "bucket": BUCKET_NAME,
        "source": "live_aws",
        "public_access": check_public_access(s3, BUCKET_NAME),
        "encryption": check_encryption(s3, BUCKET_NAME)
    }


if __name__ == "__main__":
    import json

    print("CLOUDGUARD - AWS SECURITY SCANNER")
    print("=" * 45)

    try:
        results = run_s3_scan()
        print(json.dumps(results, indent=4))
        print("\nScan complete!")
    except (ClientError, BotoCoreError) as error:
        print(f"Scan failed: {error}")
        raise SystemExit(1)


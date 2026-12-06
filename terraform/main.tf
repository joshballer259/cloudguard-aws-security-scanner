
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

# AWS configuration
provider "aws" {
  region  = "us-west-2"
  profile = "terraform-lab"
}

# Create the S3 bucket
resource "aws_s3_bucket" "cloudguard" {
  bucket = "josh-uvu-terraform-lab-2026"

  tags = {
    Project = "CloudGuard"
    Purpose = "IT3200-Final"
  }
}

# Block public access to the bucket
resource "aws_s3_bucket_public_access_block" "cloudguard" {
  bucket = aws_s3_bucket.cloudguard.id

  block_public_acls       = true
  ignore_public_acls      = true
  block_public_policy     = true
  restrict_public_buckets = true
}

# Enable server-side encryption
resource "aws_s3_bucket_server_side_encryption_configuration" "cloudguard" {
  bucket = aws_s3_bucket.cloudguard.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

# Display the bucket name after deployment
output "cloudguard_bucket_name" {
  description = "Name of the CloudGuard S3 bucket"
  value       = aws_s3_bucket.cloudguard.id
}

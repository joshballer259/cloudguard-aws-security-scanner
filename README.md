

\# CloudGuard — AWS Cloud Security Scanner



An AWS cloud security scanner built with Python, Boto3,

Terraform, and GitHub Actions.



\*\*Course:\*\* IT 3200 — Cloud Computing

\*\*Project:\*\* Final Project

\*\*Region:\*\* us-west-2 (Oregon)



\## 1. Project Overview



CloudGuard is an educational cloud security project that

demonstrates how infrastructure as code, automated security

checks, and CI/CD can work together.



The project provisions an S3 bucket using Terraform,

inspects its security configuration using Python and Boto3,

and analyzes sample IAM policies for risky permissions.



CloudGuard generates a JSON report containing security

check results, findings, and severity information.



\## 2. Project Objectives



\- Deploy AWS infrastructure using Terraform.

\- Configure S3 public-access protections and encryption.

\- Inspect AWS resources using Python and Boto3.

\- Identify risky IAM wildcard permissions.

\- Generate structured JSON security reports.

\- Automate tests and Terraform validation using GitHub Actions.



\## 3. Technologies Used



| Technology | Purpose |

|---|---|

| AWS S3 | Cloud storage resource being inspected |

| AWS IAM | Authentication and permission management |

| Python | Security scanning logic |

| Boto3 | AWS SDK for Python |

| Terraform | Infrastructure as code |

| GitHub | Version control |

| GitHub Actions | CI/CD automation |

| unittest | Automated Python testing |



\## 4. System Architecture



!\[CloudGuard Architecture](docs/CloudGuard%20AWS%20Security%20Architecture.png)



CloudGuard has five main components:



1\. Terraform defines and deploys AWS infrastructure.

2\. AWS hosts the S3 bucket with security protections.

3\. Python and Boto3 inspect the deployed bucket.

4\. An IAM analyzer evaluates sample policy documents.

5\. A report generator combines findings into JSON.



GitHub Actions independently runs Python unit tests

and Terraform validation whenever code is pushed.



The CI/CD pipeline does not deploy AWS resources.



\## 5. Infrastructure Deployment



Terraform provisions three AWS resources:



\- An S3 bucket named `josh-uvu-terraform-lab-2026`.

\- An S3 Block Public Access configuration.

\- A server-side encryption configuration using AES256.



The AWS region is `us-west-2`.



To initialize and validate Terraform:



```powershell

cd terraform

terraform init

terraform fmt

terraform validate

terraform plan

```



Review the plan before applying:



```powershell

terraform apply

```



Deployment requires an authorized AWS identity.



Do not use root credentials for routine deployment.



\## 6. Security Scanner Features



\### S3 Public Access



CloudGuard checks these four bucket-level settings:



\- BlockPublicAcls

\- IgnorePublicAcls

\- BlockPublicPolicy

\- RestrictPublicBuckets



All four must be enabled for this check to pass.



\### S3 Encryption



CloudGuard retrieves the bucket's default server-side

encryption configuration.



It reports the configured encryption algorithm,

such as AES256.



\### IAM Policy Analysis



CloudGuard analyzes supplied IAM policy documents for:



\- Full wildcard permissions.

\- Wildcard actions.

\- Wildcard resources.



The current IAM analyzer uses sample policy data.



It does not retrieve live IAM policies from AWS.



\## 7. Installation and Setup



Requirements:



\- Python 3

\- AWS CLI

\- Terraform

\- Git



Clone the repository:



```powershell

git clone https://github.com/joshballer259/cloudguard-aws-security-scanner.git

cd cloudguard-aws-security-scanner

```



Install Python dependencies:



```powershell

python -m pip install boto3

```



Configure an authorized AWS CLI profile.



The current local scanner uses a profile named

`terraform-lab`.



Update the scanner configuration if your AWS profile,

region, or bucket name is different.



\## 8. Running CloudGuard



Run the live S3 security scanner:



```powershell

python scanner/scanner.py

```



Run the sample IAM policy analyzer:



```powershell

python scanner/iam\_checker.py

```



Generate the combined JSON report:



```powershell

python scanner/report.py

```



The generated report is saved at:



`reports/security\_report.json`



Generated reports are excluded from Git tracking.



\## 9. Testing and Validation



CloudGuard includes eight Python unit tests.



Four tests verify IAM policy analysis:



\- Full administrative wildcard permissions.

\- Restricted permissions.

\- Wildcard resources.

\- Explicit deny statements.



Four tests verify S3 scanning:



\- Secure public-access configuration.

\- Insecure public-access configuration.

\- Encryption enabled.

\- Missing encryption rules.



Run all tests:



```powershell

python -m unittest discover -s tests -v

```



The tests use sample policies and mocked AWS responses.

They do not require live AWS access.



\## 10. CI/CD with GitHub Actions



The GitHub Actions workflow is located at:



`.github/workflows/cloudguard.yml`



It automatically runs on pushes and pull requests.



The pipeline includes two jobs:



\*\*Python Tests\*\*

\- Set up Python.

\- Install Boto3.

\- Execute automated unit tests.



\*\*Terraform Validation\*\*

\- Initialize Terraform without a backend.

\- Check Terraform formatting.

\- Validate the Terraform configuration.



GitHub Actions does not run Terraform apply or

deploy infrastructure.



\## 11. Results and Security Findings



During local testing, CloudGuard generated a report

containing three security checks.



Results:



| Check | Result | Source |

|---|---|---|

| S3 public-access configuration | PASS | Live AWS |

| S3 encryption configuration | PASS | Live AWS |

| IAM wildcard policy | FAIL | Sample policy |



Summary:



\- Total checks: 3

\- Passed: 2

\- Failed: 1

\- Errors: 0

\- High-severity findings: 1



The high-severity IAM finding comes from an intentionally

insecure sample policy. It does not represent a discovered

vulnerability in the live AWS account.



\## 12. Security Considerations and Limitations



\- The IAM analyzer uses sample policies, not live IAM data.

\- S3 public-access checks inspect bucket-level settings.

\- The scanner does not calculate effective AWS permissions.

\- Wildcard resources can be legitimate for some IAM actions.

\- The encryption check confirms configured default encryption.

\- AWS API errors are reported separately from failed checks.

\- AWS credentials must never be committed to GitHub.

\- Terraform state files must remain outside version control.



CloudGuard is intended for educational use and is not a

complete cloud security auditing solution.



\## 13. Future Improvements



Potential improvements include:



\- Live IAM policy analysis with read-only permissions.

\- Additional S3 bucket security checks.

\- CloudTrail configuration checks.

\- JSON and HTML report exports.

\- Severity-based exit codes.

\- Expanded unit test coverage.

\- Support for scanning multiple AWS accounts.



\## 14. AWS Resource Cleanup



After the project has been graded, AWS resources can

be removed using Terraform.



From the Terraform directory:



```powershell

terraform plan -destroy

terraform destroy

```



Review the proposed destruction carefully.



Only destroy resources owned by this project.



Terraform state must be retained until cleanup is complete.



\## 15. Conclusion



CloudGuard demonstrates a basic cloud security workflow

combining AWS infrastructure, Python security analysis,

automated testing, and CI/CD.



The project provides practical experience with Terraform,

AWS IAM, S3 security, Boto3, GitHub, and GitHub Actions.




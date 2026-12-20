# LLM-Powered Security Snapshot Assistant for AWS Environments

Reconstruction of a collaborative 2025 AWS Tech Challenge prototype. The original source files were unavailable, so this repository recreates the documented AWS workflow rather than the exact historical implementation.

## Overview
An AWS security assistant that converts security log exports into readable summaries and answers questions using Amazon Lex and Amazon Bedrock. Original project sources discussed: CloudTrail, GuardDuty, IAM, VPC Flow Logs and AWS Config. In this reconstruction, the ingestion Lambda reads JSON exports placed into an S3 bucket; it does not directly stream every AWS log source.

## Architecture
```mermaid
flowchart TD
 A[AWS security log JSON exports] --> B[S3 raw-logs]
 B --> C[Ingestor Lambda]
 C --> D[S3 daily security snapshot]
 D --> E[Summarizer Lambda]
 E <--> F[Amazon Bedrock]
 E --> G[S3 daily security summary]
 H[Amazon Lex V2] <--> I[Fulfillment Lambda]
 G --> I
 I <--> F
```

## Technologies
Python, AWS Lambda, Amazon S3, Amazon Bedrock, Amazon Lex V2, AWS IAM and Amazon CloudWatch. No Terraform, GitHub Actions or CI/CD infrastructure has been added.

## Setup
See [Manual AWS Console deployment guide](docs/deployment-guide.md).

## Repository contents
- `lambda-functions/`: three reconstructed Python AWS Lambda handlers.
- `sample-logs/`: **synthetic** log examples for the original AWS security sources.
- `iam-policies/`: example least-privilege policy templates with placeholders.
- `lex-configuration/`: example intent and utterance configurations.
- `sample-output/`: synthetic demonstration outputs.
- `docs/`: manual deployment instructions.

## Contributors
Vinay Acharya Kandala and an original project teammate (name and profile to be added with permission).

## Important limitations
This is a reconstruction, **not a verified recovery of the original 2025 source code**. It has not been deployed or verified against a live AWS account. The ingestion demonstration is manual/batch, with no continuous source integration, autonomous remediation or verified threat-detection accuracy. AI output requires human review. Never commit AWS access keys, real sensitive logs or confidential challenge materials.

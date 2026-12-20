# CTF Forensics - Disk and Memory Analysis - Cloud Storage Forensics (AWS S3 / GCP / Azure)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E613A7C48FF2DC7`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-and-memory.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#cloud-storage-forensics-aws-s3-gcp-azure
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Key insight: Cloud storage versioning preserves deleted objects. Even if a flag file is deleted from the bucket, previous versions may still be accessible via list-object-versions. Always check for versioning-enabled buckets.

## Concept

Apply the documented Cloud Storage Forensics (AWS S3 / GCP / Azure) technique when a challenge shows the same pattern.

## Objective

Apply the documented Cloud Storage Forensics (AWS S3 / GCP / Azure) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Key insight: Cloud storage versioning preserves deleted objects. Even if a flag file is deleted from the bucket, previous versions may still be accessible via list-object-versions.
- Cloud Storage Forensics (AWS S3 / GCP / Azure)

## Tools

file

## Phases

### analysis: Recognize Cloud Storage Forensics (AWS S3 / GCP / Azure)

Key insight: Cloud storage versioning preserves deleted objects. Even if a flag file is deleted from the bucket, previous versions may still be accessible via list-object-versions. Always check for versioning-enabled buckets.

### exploitation: Cloud Storage Forensics (AWS S3 / GCP / Azure)

Apply the documented cloud storage forensics (aws s3 / gcp / azure) technique with challenge-specific parameters and inspect the result.

```bash
# Enumerate public S3 buckets
aws s3 ls s3://target-bucket/ --no-sign-request
aws s3 cp s3://target-bucket/flag.txt . --no-sign-request

# Check bucket versioning (previous versions may contain deleted flags)
aws s3api list-object-versions --bucket target-bucket --no-sign-request
aws s3api get-object --bucket target-bucket --key secret.txt --version-id VERSION_ID out.txt

# GCP Cloud Storage
gsutil ls gs://target-bucket/
gsutil cp gs://target-bucket/flag.txt .

# Azure Blob Storage
az storage blob list --container-name target --account-name storageaccount
az storage blob download --container-name target --name flag.txt --account-name storageaccount
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-and-memory.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#cloud-storage-forensics-aws-s3-gcp-azure

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

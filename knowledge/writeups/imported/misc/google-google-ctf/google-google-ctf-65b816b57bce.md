# License of this file

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8FCED6C4B43E8062`
> Repository: google/google-ctf
> Original path: 2021/quals/web-empty-ls/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/web-empty-ls/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** 2021
**Difficulty:** 

## Description

The flag is configured in these configs, but the flag file itself is in empty-ls-admin, since that's the deployment that actually has the flag.

## Concept

The flag is configured in these configs, but the flag file itself is in empty-ls-admin, since that's the deployment that actually has the flag.

## Objective

Reproduce the documented solution for License of this file and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- IAM
- IAM (command 2)

## Tools

file

## Phases

### analysis: IAM

Give the service account the reCAPTCHA Enterprise > reCAPTCHA Enterprise Agent role on the project. Give the service account the DNS > DNS Administrator role on the project. Those are both done with We better hope the challenge has no RCE or SSRF vuln. The reCAPTCHA Enterprise role is pretty benign, attackers can't use it for much. But the DNS Administrator role is pretty powerful, attackers can take down our DNS. Give the kubernetes service account the ability to become this challenge's service

Documented artifact:
gcloud projects add-iam-policy-binding \
    --role roles/recaptchaenterprise.agent your-project \
    --member "serviceAccount:empty-ls@your-project.iam.gserviceaccount.com"
gcloud projects add-iam-policy-binding your-project \
    --role roles/dns.admin \
    --member "serviceAccount:empty-ls@your-project.iam.gserviceaccount.com"

### analysis: IAM (command 2)

Give the service account the reCAPTCHA Enterprise > reCAPTCHA Enterprise Agent role on the project. Give the service account the DNS > DNS Administrator role on the project. Those are both done with We better hope the challenge has no RCE or SSRF vuln. The reCAPTCHA Enterprise role is pretty benign, attackers can't use it for much. But the DNS Administrator role is pretty powerful, attackers can take down our DNS. Give the kubernetes service account the ability to become this challenge's service

Documented artifact:
gcloud iam service-accounts add-iam-policy-binding \
    --role roles/iam.workloadIdentityUser \
    --member "serviceAccount:your-project.svc.id.goog[default/empty-ls]"
    empty-ls@your-project.iam.gserviceaccount.com

## Source

- Repository: `google/google-ctf`
- Path: `2021/quals/web-empty-ls/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/web-empty-ls/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

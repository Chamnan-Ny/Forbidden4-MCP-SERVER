---
id: gap-misc-aws-iam
name: AWS IAM and metadata
description: Inspect AWS credentials, IAM permissions, and instance metadata.
category: misc
triggers: [aws, iam, metadata, cloud]
tools: [curl, python3]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 82
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-saml-overview-13fe13]
references: [skill:misc-category-overview, skill:challenge-saml-overview-13fe13]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# AWS IAM

## Steps

### 1. Check instance metadata

```bash
for path in latest/meta-data/iam/security-credentials/ latest/meta-data/instance-id latest/user-data; do
  echo "== $path"
  curl -sS --max-time 5 -H 'X-aws-ec2-metadata-token: TOKEN' "http://169.254.169.254/$path" 2>/dev/null | head -c 2000
  echo
done
```

### 2. Inspect local credentials

```bash
cat ~/.aws/credentials 2>/dev/null | head -40
env | grep -iE 'AWS_|TOKEN|SECRET' | head -20
```

## Expected

Temporary AWS credentials or an IAM role with flag access.

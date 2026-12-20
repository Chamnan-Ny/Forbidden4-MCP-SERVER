---
id: cloudtrail-reconstruct-an-attacker-session-from-a-cold-event-dump
name: CloudTrail - reconstruct an attacker session from a cold event dump
description: Turn a large CloudTrail lookup-events dump into a readable attacker timeline: split internal from external traffic, anchor on the rarest destructive API call, reconstruct the IAM-to-AssumedRole pivot, and cross-reference S3 access logs for the exfiltration operation.
category: forensics
triggers: [cloudtrail lookup-events json, thousands of events, mixed internal and external source ips, assumerole or purgequeue in the dataset, s3 access logs available separately, cloudtrail forensics, aws incident reconstruction, assumerole pivot, s3 access log rest.get.object, cloudtrail]
tools: [jq, grep, sort, uniq]
artifacts: [.json]
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: imported
source_playbook: forensics-cloudtrail-session-reconstruction-solver
source_type: technique
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [aws cli]
---
# CloudTrail - reconstruct an attacker session from a cold event dump

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `forensics-cloudtrail-session-reconstruction-solver.json` (`TECH-5227D1068AD25AC5`)
**Source validation:** `imported`

## When to use

- cloudtrail lookup-events JSON
- thousands of events
- mixed internal and external source IPs
- AssumeRole or PurgeQueue in the dataset
- S3 access logs available separately

**Not for:**
- No CloudTrail export and no access to the account
- Single-event challenges with no timeline

## Steps

### 1. Export the event dump

Pull every recorded event and confirm the volume before filtering.

```bash
aws cloudtrail lookup-events --output json > events.json; jq '.Events | length' events.json
```

**Expected:** Event count in the thousands

### 2. Build a condensed timeline

Flatten CloudTrailEvent JSON and print time, event, source IP, identity, and error code, excluding loopback.

```bash
jq -r '.Events[] | (.CloudTrailEvent | fromjson) | select(.sourceIPAddress != "127.0.0.1") | [.eventTime, .eventName, (.sourceIPAddress // "?"), (.userIdentity.userName // (.userIdentity.sessionContext.sessionIssuer.userName // "?")), (.errorCode // "")] | join("  ")' events.json | sort | head -50
```

**Expected:** Chronological event lines with internal and external IPs

### 3. Count by source IP and identity

Separate the high-volume internal shift traffic from external addresses and identify identities that span both.

```bash
jq -r '.Events[] | (.CloudTrailEvent | fromjson) | .sourceIPAddress' events.json | sort | uniq -c | sort -rn
```

**Expected:** Internal 10.x addresses dominate; a small set of external IPs stands out

### 4. Anchor on the rarest destructive API call

Find the destructive call that occurs exactly once and use its source IP as the attacker anchor.

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | select(.eventName == "PurgeQueue")] | first | .sourceIPAddress' events.json
```

**Expected:** Single attacker IP owning PurgeQueue

### 5. Reconstruct the attacker session in order

Filter to the anchor IP, sort by time, and read the identity pivot from IAMUser to AssumedRole.

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | select(.sourceIPAddress == "<ATTACKER_IP>")] | sort_by(.eventTime)[] | [.eventTime, .eventName, (.userIdentity.sessionContext.sessionIssuer.userName // .userIdentity.userName // "?"), (.errorCode // "ok")] | join("  ")' events.json
```

**Expected:** Ordered session including denied reads, AssumeRole, queue operations, Decrypt, Publish, GetObject, and PurgeQueue

### 6. Cross-reference the exfiltration in S3 access logs

List and sync the scoped access-log bucket, then grep for the exact object key and attacker IP to recover the S3 operation field.

```bash
aws s3 sync s3://<LOG_BUCKET>/<PREFIX>/ /tmp/access-logs/; grep <OBJECT_KEY> /tmp/access-logs/* | grep <ATTACKER_IP>
```

**Expected:** S3 access-log line with REST.GET.OBJECT and the caller ARN

### 7. Establish the pre-attack boundary

Find the last legitimate internal use of the affected resource before the attacker session starts.

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | select(.sourceIPAddress | startswith("10.")) | select(.eventName == "ReceiveMessage") | select((.requestParameters.queueUrl // .requestParameters.QueueUrl // "") | contains("<QUEUE_NAME>"))] | sort_by(.eventTime) | last | [.eventTime, .sourceIPAddress] | join("  ")' events.json
```

**Expected:** Last internal drain timestamp preceding the first attacker call

## Placeholders to review

`ATTACKER_IP`, `LOG_BUCKET`, `OBJECT_KEY`, `QUEUE_NAME`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

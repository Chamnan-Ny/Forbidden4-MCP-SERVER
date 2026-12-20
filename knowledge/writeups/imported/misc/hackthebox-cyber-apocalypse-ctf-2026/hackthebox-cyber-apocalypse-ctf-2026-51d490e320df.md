# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-723660315BC4B340`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: cloud/Wrong Stamp/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/cloud/Wrong%20Stamp/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Wrong Stamp 25th June 2026 Prepared By: kangwijen Challenge Author(s): kangwijen Difficulty: Very Easy

## Concept

Wrong Stamp 25th June 2026 Prepared By: kangwijen Challenge Author(s): kangwijen Difficulty: Very Easy

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Prerequisites

- Players receive a live challenge instance. Open the briefing URL from the instance card to retrieve starting credentials, then export the environment block shown there: The briefing hands out a single identity with no context on what happened before the investigator logged in. Confirm what that identity is before touching any logs: The UserId value is randomized per instance, everything else in th

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- AWS CLI basics
- CloudTrail lookup-events
- Reading identity and source IP fields in audit records

## Phases

### analysis: Environment setup

Players receive a live challenge instance. Open the briefing URL from the instance card to retrieve starting credentials, then export the environment block shown there: The briefing hands out a single identity with no context on what happened before the investigator logged in. Confirm what that identity is before touching any logs: The UserId value is randomized per instance, everything else in this challenge (account ID, IAM usernames, IP addresses, trail and bucket names) is fixed and identica

```bash
export AWS_ENDPOINT_URL=http://:
export AWS_DEFAULT_REGION=us-east-1
export AWS_ACCESS_KEY_ID=
export AWS_SECRET_ACCESS_KEY=
unset AWS_SESSION_TOKEN
```

**Expected:** $ jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | .sourceIPAddress] |
  group_by(.) | map({ip: .[0], count: length})' events.json

[
  { "ip": "{target_ip}", "count": 253 },
  { "ip": "127.0.0.1",    "count": 8 },
  { "ip": "{target_ip}",   "count": 6 }
]
...
$ jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | select(.sourceIPAddress == "{target_ip}")] |
  sort_by(.eventTime) | .[-5:][] |
  [.eventTime, .eventName, (.userAgent | split(" ")[0])] | join("  ")' events.json

### analysis: Environment setup (command 2)

Players receive a live challenge instance. Open the briefing URL from the instance card to retrieve starting credentials, then export the environment block shown there: The briefing hands out a single identity with no context on what happened before the investigator logged in. Confirm what that identity is before touching any logs: The UserId value is randomized per instance, everything else in this challenge (account ID, IAM usernames, IP addresses, trail and bucket names) is fixed and identica

```bash
aws sts get-caller-identity

{
    "UserId": "AIDAFS72ZCOMFDXV2QIS",
    "Account": "491827305948",
    "Arn": "arn:aws:iam::491827305948:user/stonepass-investigator"
}
```

**Expected:** $ jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | .sourceIPAddress] |
  group_by(.) | map({ip: .[0], count: length})' events.json

[
  { "ip": "{target_ip}", "count": 253 },
  { "ip": "127.0.0.1",    "count": 8 },
  { "ip": "{target_ip}",   "count": 6 }
]
...
$ jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | select(.sourceIPAddress == "{target_ip}")] |
  sort_by(.eventTime) | .[-5:][] |
  [.eventTime, .eventName, (.userAgent | split(" ")[0])] | join("  ")' events.json

### analysis: Environment setup (command 3)

Players receive a live challenge instance. Open the briefing URL from the instance card to retrieve starting credentials, then export the environment block shown there: The briefing hands out a single identity with no context on what happened before the investigator logged in. Confirm what that identity is before touching any logs: The UserId value is randomized per instance, everything else in this challenge (account ID, IAM usernames, IP addresses, trail and bucket names) is fixed and identica

```bash
aws cloudtrail lookup-events --output json > events.json

jq '.Events | length' events.json

267
```

**Expected:** $ jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | .sourceIPAddress] |
  group_by(.) | map({ip: .[0], count: length})' events.json

[
  { "ip": "{target_ip}", "count": 253 },
  { "ip": "127.0.0.1",    "count": 8 },
  { "ip": "{target_ip}",   "count": 6 }
]
...
$ jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | select(.sourceIPAddress == "{target_ip}")] |
  sort_by(.eventTime) | .[-5:][] |
  [.eventTime, .eventName, (.userAgent | split(" ")[0])] | join("  ")' events.json

### exploitation: Reconstructing the attack chain

Two things stand out against the internal block already isolated above: 1. There is a hard break at {target_ip}. The internal population ends on ListAccessKeys, then six events appear from a different address with no return to {target_ip}. 2. The user agent changes at the exact same break point. {target_ip} only ever uses Boto3/1.34.0. {target_ip} only ever uses Boto3/1.29.7, an older SDK build. Two different source addresses and two different client builds lining up on the same boundary is a st

**Expected:** $ jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | select(.sourceIPAddress == "{target_ip}")] |
  sort_by(.eventTime)[] |
  [.eventTime, .eventName, (.errorCode // "ok"), (.userAgent | split(" ")[0])] | join("  ")' events.json

2026-07-15T17:55:26.196Z  GetTrailStatus  ok                     Boto3/1.29.7
2026-07-15T17:55:28.444Z  DeleteTrail     AccessDeniedException  Boto3/1.29.7
2026-07-15T17:55:30.339Z  ListBucket      ok                     Boto3/1.29.7
2026-07-15T17:55:32.346Z  ListObjectsV2   ok                     Boto3/1.29.7
2026-07-15T17:55:34.154Z  GetObject       NoSuchKey              Boto3/1.29.7
2026-07-15T17:55:35.711Z  StopLogging     ok                     Boto3/1.29.7

### exploitation: [1/8] What was the last CloudTrail API action performed by the compromised user from the internal IP immediately before the attacker session began?

The internal block ends where the source address changes. Filter to {target_ip}, sort by eventTime, and take the last entry, that is the final call made before the credential started being used from somewhere else. Answer: ListAccessKeys

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | select(.sourceIPAddress == "{target_ip}")] |
  sort_by(.eventTime) | last | .eventName' events.json

ListAccessKeys
```

### exploitation: [2/8] What was the first CloudTrail API action called from the attacker IP?

Mirror the same query for {target_ip} and take the first entry instead of the last. This is the opening move once the credential shows up on the new address. Answer: GetTrailStatus

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | select(.sourceIPAddress == "{target_ip}")] |
  sort_by(.eventTime) | first | .eventName' events.json

GetTrailStatus
```

**Expected:** shows up on the new address.

### exploitation: [3/8] Which API action did the attacker attempt that was explicitly denied before the trail was stopped?

Filter the same {target_ip} events to only the ones carrying a non-null errorCode, sort by time, and take the earliest. Out of six calls only one failed, and it failed early, right after the initial status check. Answer: DeleteTrail

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson) |
  select(.sourceIPAddress == "{target_ip}" and .errorCode != null)] |
  sort_by(.eventTime) | first | [.eventName, .errorCode] | join("  ")' events.json

DeleteTrail  AccessDeniedException
```

### exploitation: [4/8] Which S3 bucket did the attacker enumerate before stopping the trail?

After the denied delete, two of the remaining {target_ip} calls have eventSource: s3.amazonaws.com. Filter to those, sort by time, and read requestParameters.bucketName off the earliest one. That is the bucket being checked before the trail goes dark. Answer: stonepass-audit-trail-logs

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson) |
  select(.sourceIPAddress == "{target_ip}" and .eventSource == "s3.amazonaws.com")] |
  sort_by(.eventTime) | first | .requestParameters.bucketName' events.json

stonepass-audit-trail-logs
```

### analysis: [5/8] What is the name of the CloudTrail trail that was stopped?

The last event in the attacker chain is StopLogging. Filter events.json down to that record and read requestParameters.name, a request parameter rather than a response field, since StopLogging takes the trail name as input: Answer: stonepass-audit-trail

```bash
jq -r '.Events[] | (.CloudTrailEvent | fromjson) |
  select(.eventName == "StopLogging" and .sourceIPAddress == "{target_ip}") |
  .requestParameters.name' events.json

stonepass-audit-trail
```

### analysis: [6/8] Which IAM username's credentials were used to execute the trail disable?

Same filter, reading userIdentity.userName instead. It is the same username seen throughout the internal {target_ip} block, confirming this is not a second account, it is one IAM user's long-lived access key being used from two different places. Answer: stonepass-warden

```bash
jq -r '.Events[] | (.CloudTrailEvent | fromjson) |
  select(.eventName == "StopLogging" and .sourceIPAddress == "{target_ip}") |
  .userIdentity.userName' events.json

stonepass-warden
```

### analysis: [7/8] From which IP address was the trail disabled?

The filter already pins sourceIPAddress to {target_ip}, the address that never appears anywhere in the internal block and the clearest single indicator that the credential was reused from outside its normal operating context. Answer: {target_ip}

```bash
jq -r '.Events[] | (.CloudTrailEvent | fromjson) |
  select(.eventName == "StopLogging" and .sourceIPAddress == "{target_ip}") |
  .sourceIPAddress' events.json

{target_ip}
```

### analysis: [8/8] Which API action was used to disable the audit trail?

eventName on the same record. This is the action the IAM policy actually permitted once the harder DeleteTrail call was rejected, disabling future logging rather than removing the trail's configuration outright. Answer: StopLogging

```bash
jq -r '.Events[] | (.CloudTrailEvent | fromjson) |
  select(.eventName == "StopLogging" and .sourceIPAddress == "{target_ip}") |
  .eventName' events.json

StopLogging
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `cloud/Wrong Stamp/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/cloud/Wrong%20Stamp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

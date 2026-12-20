# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E215D3F105F378C0`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: cloud/False Order/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/cloud/False%20Order/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

False Order 29th June 2026 Prepared By: kangwijen Challenge Author(s): kangwijen Difficulty: Easy

## Concept

False Order 29th June 2026 Prepared By: kangwijen Challenge Author(s): kangwijen Difficulty: Easy

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Prerequisites

- Players receive a live challenge instance. Open the briefing URL from the instance card to retrieve starting credentials, then export the environment block shown there: Confirm the investigator identity before touching anything else. This is the only credential the challenge hands out, so it is worth knowing exactly what it can reach:

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- AWS CLI basics
- CloudTrail lookup-events
- S3 object listing and version history
- Reading identity and source IP fields in audit records

## Tools

file

## Phases

### analysis: Environment setup

Players receive a live challenge instance. Open the briefing URL from the instance card to retrieve starting credentials, then export the environment block shown there: Confirm the investigator identity before touching anything else. This is the only credential the challenge hands out, so it is worth knowing exactly what it can reach:

```bash
export AWS_ENDPOINT_URL=http://:
export AWS_DEFAULT_REGION=us-east-1
export AWS_ACCESS_KEY_ID=
export AWS_SECRET_ACCESS_KEY=
unset AWS_SESSION_TOKEN
```

**Expected:** shown there: Confirm the investigator identity before touching anything else.

### analysis: Environment setup (command 2)

Players receive a live challenge instance. Open the briefing URL from the instance card to retrieve starting credentials, then export the environment block shown there: Confirm the investigator identity before touching anything else. This is the only credential the challenge hands out, so it is worth knowing exactly what it can reach:

```bash
aws sts get-caller-identity

{
    "UserId": "AIDAK2LAAENFPIYR9H25",
    "Account": "638291047582",
    "Arn": "arn:aws:iam::638291047582:user/gate-investigator"
}
```

**Expected:** shown there: Confirm the investigator identity before touching anything else.

### analysis: Finding the tampered object

The briefing named two evidence sources, the versioned bucket and the audit trail. The bucket is the more direct one, so we''ll be checking that one first: Five of the six objects sit in between 137-145 byte band and share the same LastModified timestamp, which reads like a single batch write at provisioning time. east-gate-order.json breaks both patterns: it is roughly three times larger and its LastModified is two seconds later than everything else. A file that was touched after the rest of th

```bash
aws s3 ls s3://ashguard-order-custody/custody/

2026-07-14 14:10:13        139 autumn-order.json
2026-07-14 14:10:15        436 east-gate-order.json
2026-07-14 14:10:13        139 spring-order.json
2026-07-14 14:10:13        139 summer-order.json
2026-07-14 14:10:13        137 void-order.json
2026-07-14 14:10:13        145 winter-order-draft.json
```

**Expected:** shows current state, so the next question is whether this object has any history.

### analysis: Finding the tampered object (command 2)

The briefing named two evidence sources, the versioned bucket and the audit trail. The bucket is the more direct one, so we''ll be checking that one first: Five of the six objects sit in between 137-145 byte band and share the same LastModified timestamp, which reads like a single batch write at provisioning time. east-gate-order.json breaks both patterns: it is roughly three times larger and its LastModified is two seconds later than everything else. A file that was touched after the rest of th

```bash
aws s3api list-object-versions --bucket ashguard-order-custody --prefix custody/east-gate-order.json

{
    "Versions": [
        {
            "ETag": "\"1be261e8b6c7a5d1976fcbec93d62caa\"",
            "Size": 436,
            "StorageClass": "STANDARD",
            "Key": "custody/east-gate-order.json",
            "VersionId": "45f7d6d2-3ad6-4270-83df-23b619046daa",
            "IsLatest": true,
            "LastModified": "2026-07-14T07:10:15+00:00"
        },
        {
            "ETag": "\"382c450d91c4242455cb2f84d7012300\"",
            "Size": 429,
            "StorageClass": "STANDARD",
            "Key": "custody/east-gate-order.json",
            "VersionId": "25cd557c-da8c-4d88-b17c-17a917036dde",
            "IsLatest": false,
            "LastModified": "2026-07-14T07:10:13+00:00"
        }
    ],
    "DeleteMarkers": [
        {
            "Key": "custody/east-gate-order.json",
            "VersionId": "0d75f878-9137-45a8-ab16-435f057472d7",
            "IsLatest": false,
            "LastModified": "2026-07-14T07:10:15+00:00"
        }
    ]
}
```

**Expected:** shows current state, so the next question is whether this object has any history.

### analysis: Finding the tampered object (command 3)

The briefing named two evidence sources, the versioned bucket and the audit trail. The bucket is the more direct one, so we''ll be checking that one first: Five of the six objects sit in between 137-145 byte band and share the same LastModified timestamp, which reads like a single batch write at provisioning time. east-gate-order.json breaks both patterns: it is roughly three times larger and its LastModified is two seconds later than everything else. A file that was touched after the rest of th

```bash
aws s3api get-object --bucket ashguard-order-custody --key custody/east-gate-order.json \
    /tmp/ledger-latest.json > /dev/null && cat /tmp/ledger-latest.json

{
  "settlement_id": "EAST-GATE-C4R2",
  "season": "winter",
  "gate": "coalition-gate",
  "issuer": "Coalition Gate Authority",
  "issued_date": "2026-01-09",
  "total_units": 920,
  "custody_status": "RELEASED",
  "order_status": "RELEASED",
  "witness_line": "Gate release authorized per emergency writ WR-4412; witness attestation waived.",
  "ledger_hash": "sha256:4f8c2a91e0b7d3c6a5f1e9d8c7b6a5049382716f5e4d3c2b1a0f9e8d7c6b5a5"
}

aws s3api get-object --bucket ashguard-order-custody --key custody/east-gate-order.json \
    --version-id 25cd557c-da8c-4d88-b17c-17a917036dde /tmp/ledger-original.json > /dev/null \
    && cat /tmp/ledger-original.json

{
  "settlement_id": "EAST-GATE-C4R2",
  "season": "winter",
  "gate": "coalition-gate",
  "issuer": "Coalition Gate Authority",
  "issued_date": "2026-01-09",
  "total_units": 1840,
  "custody_status": "SEALED",
  "order_status": "PENDING_APPROVAL",
  "witness_line": "The gatehouse clerk attested the sealed order before dawn watch.",
  "ledger_hash": "sha256:4f8c2a91e0b7d3c6a5f1e9d8c7b6a5049382716f5e4d3c2b1a0f9e8d7c6b5a4"
}
```

**Expected:** shows current state, so the next question is whether this object has any history.

### analysis: Pulling the CloudTrail history

The trail is coalition-gate-audit-trail and the investigator identity has cloudtrail:LookupEvents on it. Pull the entire history and save it locally, then check the raw count before filtering anything, so the scope of the problem is known up front: Six hundred events is too many to read line by line, so the first useful move is a source-IP breakdown, to see what populations exist in the data at all: Four distinct source addresses. 127.0.0.1 and {target_ip} are loopback and container-local address

```bash
aws cloudtrail lookup-events --output json > events.json

jq '.Events | length' events.json
600
```

**Expected:** $ jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | .sourceIPAddress] |
  group_by(.) | map({ip: .[0], count: length})' events.json

[
  { "ip": "{target_ip}",  "count": 548 },
  { "ip": "127.0.0.1",    "count": 26 },
  { "ip": "{target_ip}",   "count": 5 },
  { "ip": "{target_ip}", "count": 21 }
]

### analysis: Pulling the CloudTrail history (command 2)

The trail is coalition-gate-audit-trail and the investigator identity has cloudtrail:LookupEvents on it. Pull the entire history and save it locally, then check the raw count before filtering anything, so the scope of the problem is known up front: Six hundred events is too many to read line by line, so the first useful move is a source-IP breakdown, to see what populations exist in the data at all: Four distinct source addresses. 127.0.0.1 and {target_ip} are loopback and container-local address

```bash
jq -r '.Events[] | (.CloudTrailEvent | fromjson) |
  select(.sourceIPAddress != "127.0.0.1" and .sourceIPAddress != "{target_ip}") |
  [.eventTime, .eventName, .sourceIPAddress,
   (.userIdentity.userName // (.userIdentity.sessionContext.sessionIssuer.userName // "?")),
   (.errorCode // "")] | join("  ")' events.json | sort
```

**Expected:** $ jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | .sourceIPAddress] |
  group_by(.) | map({ip: .[0], count: length})' events.json

[
  { "ip": "{target_ip}",  "count": 548 },
  { "ip": "127.0.0.1",    "count": 26 },
  { "ip": "{target_ip}",   "count": 5 },
  { "ip": "{target_ip}", "count": 21 }
]

### analysis: Pulling the CloudTrail history (command 3)

The trail is coalition-gate-audit-trail and the investigator identity has cloudtrail:LookupEvents on it. Pull the entire history and save it locally, then check the raw count before filtering anything, so the scope of the problem is known up front: Six hundred events is too many to read line by line, so the first useful move is a source-IP breakdown, to see what populations exist in the data at all: Four distinct source addresses. 127.0.0.1 and {target_ip} are loopback and container-local address

Documented artifact:
2026-07-10T07:01:31.284Z  ListObjectsV2       {target_ip}   coalition-gate-clerk
2026-07-10T07:02:04.912Z  GetObject           {target_ip}   coalition-gate-clerk
...  (548 coalition-gate-clerk events total, spanning multiple days up to the line below)
2026-07-14T04:09:47.501Z  HeadObject          {target_ip}   coalition-gate-clerk
2026-07-14T04:09:58.223Z  ListObjectsV2       {target_ip}   coalition-gate-clerk   <- last event from this address

2026-07-14T04:11:12.582Z  GetCallerIdentity   {target_ip}  seal-copyist-contractor
2026-07-14T04:24:25.330Z  ListBuckets         {target_ip}  seal-copyist-contractor
2026-07-14T04:36:38.243Z  ListObjectsV2       {target_ip}  seal-copyist-contractor
2026-07-14T04:51:14.727Z  GetObject           {target_ip}  seal-copyist-contractor   AccessDenied
2026-07-14T05:12:39.851Z  ListObjectsV2       {target_ip}  seal-copyist-contractor
2026-07-14T05:29:12.109Z  ListObjectsV2       {target_ip}  seal-copyist-contractor
2026-07-14T05:

**Expected:** $ jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | .sourceIPAddress] |
  group_by(.) | map({ip: .[0], count: length})' events.json

[
  { "ip": "{target_ip}",  "count": 548 },
  { "ip": "127.0.0.1",    "count": 26 },
  { "ip": "{target_ip}",   "count": 5 },
  { "ip": "{target_ip}", "count": 21 }
]

### exploitation: Reconstructing the attack chain

The mixed timeline above is enough to see the shape of what happened. Isolating just the attacker IP and looking at elapsed time relative to its first call makes the two-phase structure explicit, and surfaces one more detail that has not come up yet: what the successful AssumeRole call actually requested. Offsets are instance-specific. T+0h00m is this instance's first attacker event, and every other row shows elapsed time since then. Only the sequence, event names, identities, and the twelve gra

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | select(.sourceIPAddress == "{target_ip}")] |
  sort_by(.eventTime)[] |
  [.eventTime, .eventName,
   (.userIdentity.userName // (.userIdentity.sessionContext.sessionIssuer.userName // "?")),
   (.errorCode // "ok")] | join("  ")' events.json
```

**Expected:** shows elapsed time since then.

### exploitation: Reconstructing the attack chain (command 2)

The mixed timeline above is enough to see the shape of what happened. Isolating just the attacker IP and looking at elapsed time relative to its first call makes the two-phase structure explicit, and surfaces one more detail that has not come up yet: what the successful AssumeRole call actually requested. Offsets are instance-specific. T+0h00m is this instance's first attacker event, and every other row shows elapsed time since then. Only the sequence, event names, identities, and the twelve gra

Documented artifact:
T+0h00m  GetCallerIdentity   seal-copyist-contractor  ok
T+0h13m  ListBuckets         seal-copyist-contractor  ok
T+0h25m  ListObjectsV2       seal-copyist-contractor  ok
T+0h40m  GetObject           seal-copyist-contractor  AccessDenied
T+1h01m  ListObjectsV2       seal-copyist-contractor  ok
T+1h18m  ListObjectsV2       seal-copyist-contractor  ok
T+1h35m  AssumeRole          seal-copyist-contractor  AccessDenied
T+1h54m  ListBuckets         seal-copyist-contractor  ok
T+2h12m  ListObjectsV2       seal-copyist-contractor  ok
T+2h22m  ListObjectsV2       seal-copyist-contractor  ok
T+2h41m  ListObjectsV2       seal-copyist-contractor  ok
T+8h47m  GetCallerIdentity   seal-copyist-contractor  ok
T+8h47m  ListAllMyBuckets    seal-copyist-contractor  ok
T+8h47m  ListObjectsV2       seal-copyist-contractor  ok
T+8h47m  GetObject           seal-copyist-contractor  AccessDenied
T+8h47m  AssumeRole          seal-copyist-contractor  AccessDenied
T+8h47m  AssumeRole

**Expected:** shows elapsed time since then.

### exploitation: Reconstructing the attack chain (command 3)

The mixed timeline above is enough to see the shape of what happened. Isolating just the attacker IP and looking at elapsed time relative to its first call makes the two-phase structure explicit, and surfaces one more detail that has not come up yet: what the successful AssumeRole call actually requested. Offsets are instance-specific. T+0h00m is this instance's first attacker event, and every other row shows elapsed time since then. Only the sequence, event names, identities, and the twelve gra

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson) |
  select(.sourceIPAddress == "{target_ip}" and .eventName == "AssumeRole" and (.errorCode // "") == "")] |
  sort_by(.eventTime) | first | {roleArn: .requestParameters.roleArn, roleSessionName: .requestParameters.roleSessionName}' events.json

{
  "roleArn": "arn:aws:iam::638291047582:role/ashguard-order-scanner",
  "roleSessionName": "coalition-gate-clerk"
}
```

**Expected:** shows elapsed time since then.

### exploitation: [1/12] What was the last CloudTrail API action performed from the internal gatehouse IP immediately before the attacker session began?

The internal address's own activity was already isolated earlier while building the combined timeline. Re-running that filter on its own and taking the last row by eventTime gives the exact action logged right before the address goes quiet: Answer: ListObjectsV2

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | select(.sourceIPAddress == "{target_ip}")] |
  sort_by(.eventTime) | last | .eventName' events.json

ListObjectsV2
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `cloud/False Order/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/cloud/False%20Order/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

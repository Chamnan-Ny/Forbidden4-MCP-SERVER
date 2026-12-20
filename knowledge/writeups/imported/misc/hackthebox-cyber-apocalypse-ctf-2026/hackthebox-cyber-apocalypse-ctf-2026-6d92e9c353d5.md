# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8552164327E1083`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: cloud/Empty Chairs/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/cloud/Empty%20Chairs/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Empty Chairs 30th June 2026 Prepared By: kangwijen Challenge Author(s): kangwijen Difficulty: Medium

## Concept

Empty Chairs 30th June 2026 Prepared By: kangwijen Challenge Author(s): kangwijen Difficulty: Medium

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Prerequisites

- The instance card exposes an AWS-compatible endpoint and a set of investigator credentials. Export them and confirm identity before touching CloudTrail: The account only grants this identity read access to CloudTrail, one S3 log bucket, and nothing else. That scoping rules out live inspection of the resources themselves: everything from here on has to come from audit records.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- AWS CLI basics
- CloudTrail lookup-events
- S3 server access log listing and parsing
- Reading identity, IP, and request fields in audit records

## Tools

python

## Phases

### analysis: Environment setup

The instance card exposes an AWS-compatible endpoint and a set of investigator credentials. Export them and confirm identity before touching CloudTrail: The account only grants this identity read access to CloudTrail, one S3 log bucket, and nothing else. That scoping rules out live inspection of the resources themselves: everything from here on has to come from audit records.

```bash
export AWS_ENDPOINT_URL=http://:
export AWS_DEFAULT_REGION=us-east-1
export AWS_ACCESS_KEY_ID=
export AWS_SECRET_ACCESS_KEY=
unset AWS_SESSION_TOKEN
```

### analysis: Environment setup (command 2)

The instance card exposes an AWS-compatible endpoint and a set of investigator credentials. Export them and confirm identity before touching CloudTrail: The account only grants this identity read access to CloudTrail, one S3 log bucket, and nothing else. That scoping rules out live inspection of the resources themselves: everything from here on has to come from audit records.

```bash
aws sts get-caller-identity

{
    "UserId": "AIDAY5NN1XSCXSPUSIG9",
    "Account": "719384620571",
    "Arn": "arn:aws:iam::719384620571:user/eastreach-investigator"
}
```

### analysis: Finding a starting point in three thousand events

A cold pull of every recorded event is the obvious first move: Over three thousand records with no filter applied is not something a human can read line by line. A condensed view sorted by time makes the shape of the traffic visible without drowning in it: Two patterns stand out immediately. First, a cluster of 10.23.x source IPs generates the bulk of the volume, all under a handful of usernames: this reads like normal internal shift traffic. Second, eastreach-contractor also shows up from IPs o

```bash
aws cloudtrail lookup-events --output json > events.json
jq '.Events | length' events.json

3381
```

**Expected:** shows up from IPs outside that range, and its calls there are almost all denied.

### analysis: Finding a starting point in three thousand events (command 2)

A cold pull of every recorded event is the obvious first move: Over three thousand records with no filter applied is not something a human can read line by line. A condensed view sorted by time makes the shape of the traffic visible without drowning in it: Two patterns stand out immediately. First, a cluster of 10.23.x source IPs generates the bulk of the volume, all under a handful of usernames: this reads like normal internal shift traffic. Second, eastreach-contractor also shows up from IPs o

```bash
jq -r '.Events[] | (.CloudTrailEvent | fromjson) | select(.sourceIPAddress != "127.0.0.1") |
  [.eventTime, .eventName, (.sourceIPAddress // "?"),
   (.userIdentity.userName // (.userIdentity.sessionContext.sessionIssuer.userName // "?")),
   (.errorCode // "")] | join("  ")' events.json | sort | head -8

2026-06-30T13:33:28.912Z  ListObjectsV2        {target_ip}    eastreach-dispatch-lead
2026-06-30T13:33:28.998Z  GetSecretValue       {target_ip}    eastreach-supply-clerk   AccessDeniedException
2026-06-30T13:33:29.104Z  ListSecrets          {target_ip}  eastreach-contractor
2026-06-30T13:33:29.211Z  GetQueueAttributes   {target_ip}    eastreach-dispatcher
2026-06-30T13:33:29.340Z  GetSecretValue       {target_ip}  eastreach-contractor     AccessDeniedException
2026-06-30T13:33:29.402Z  ListSecrets          {target_ip}    eastreach-supply-clerk
2026-06-30T13:33:29.501Z  GetCallerIdentity    {target_ip}   eastreach-contractor
2026-06-30T13:33:29.512Z  ListRoles            {target_ip}    eastreach-dispatch-lead
2026-06-30T13:33:29.512Z  ListRoles            {target_ip}   eastreach-contractor    AccessDenied
```

**Expected:** shows up from IPs outside that range, and its calls there are almost all denied.

### analysis: Finding a starting point in three thousand events (command 3)

A cold pull of every recorded event is the obvious first move: Over three thousand records with no filter applied is not something a human can read line by line. A condensed view sorted by time makes the shape of the traffic visible without drowning in it: Two patterns stand out immediately. First, a cluster of 10.23.x source IPs generates the bulk of the volume, all under a handful of usernames: this reads like normal internal shift traffic. Second, eastreach-contractor also shows up from IPs o

```bash
jq -r '.Events[] | (.CloudTrailEvent | fromjson) | .sourceIPAddress' events.json | sort | uniq -c | sort -rn

    548 {target_ip}
    487 {target_ip}
    257 {target_ip}
    241 {target_ip}
    205 {target_ip}
    201 {target_ip}
    184 {target_ip}
    160 {target_ip}
    141 {target_ip}
    109 {target_ip}
     83 {target_ip}
     41 {target_ip}
    273 {target_ip}
    147 {target_ip}
     50 {target_ip}
     19 {target_ip}
```

**Expected:** shows up from IPs outside that range, and its calls there are almost all denied.

### exploitation: Reconstructing the attacker's session

With one IP identified, pulling every event attributed to it and sorting by time turns three thousand unrelated records into a single readable session: Timestamps are per-instance. The absolute times above came from one live run. Every other instance shifts the clock but keeps the same nineteen events in the same order, with the same IPs and usernames throughout. Reading top to bottom: the session opens as an IAM user (eastreach-contractor), confirms its own identity, lists available secrets, an

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson) | select(.sourceIPAddress == "{target_ip}")] |
  sort_by(.eventTime)[] |
  [.eventTime, .eventName,
   (.userIdentity.sessionContext.sessionIssuer.userName // .userIdentity.userName // "?"),
   (.errorCode // "ok")] | join("  ")' events.json

2026-07-14T07:33:29.943Z  GetCallerIdentity   eastreach-contractor      ok
2026-07-14T07:33:30.530Z  ListSecrets         eastreach-contractor      ok
2026-07-14T07:33:31.320Z  GetSecretValue      eastreach-contractor      AccessDeniedException
2026-07-14T07:33:31.325Z  GetSecretValue      eastreach-contractor      AccessDeniedException
2026-07-14T07:33:31.904Z  GetSecretValue      eastreach-contractor      AccessDeniedException
2026-07-14T07:33:32.651Z  GetSecretValue      eastreach-contractor      ok
2026-07-14T07:33:33.449Z  AssumeRole          eastreach-contractor      AccessDenied
2026-07-14T07:33:34.040Z  AssumeRole          eastreach-contractor      ok
2026-07-14T07:33:34.923Z  GetCallerIdentity   eastreach-dispatch-role   ok
2026-07-14T07:33:35.441Z  GetQueueAttributes  eastreach-dispatch-role   AccessDeniedException
2026-07-14T07:33:36.229Z  ReceiveMessage      eastreach-dispatch-role   ok
2026-07-14T07:33:37.017Z  SendMessage         eastreach-dispatch-role   ok
2026-07-14T07:33:37.555Z  Decrypt             eastreach-dispatch-role   ok
2026-07-14T07:33:37.940Z  Publish             eastreach-dispatch-role   ok
2026-07-14T07:33:38.334Z  PutItem             eastreach-dispatch-role   ok
2026-07-14T07:33:38.952Z  ListObjectsV2       eastreach-dispatch-role   ok
2026-07-14T07:33:39.574Z  GetObject           eastreach-dispatch-role   ok
2026-07-14T07:33:41.581Z  GetTrailStatus      eastreach-dispatch-role   ok
2026-07-14T07:33:42.342Z  PurgeQueue          eastreach-dispatch-role   ok
```

### exfiltration: Cross-referencing the manifest exfiltration

CloudTrail's GetObject record proves an S3 API call happened and against which bucket and key, but the control-plane audit event does not carry the same operation vocabulary that S3 server access logs use, and one of the graded questions asks for that access-log operation field specifically. The briefing scopes investigator access to a separate log-delivery bucket, so the pivot is straightforward: list it, sync it locally, and grep for the exact object key on the attacker's IP. The record ties t

```bash
aws s3 ls s3://eastreach-manifest-access-logs/eastreach-watchpost-manifests/

2026-07-14 14:33:28      97459 2026-06-30-01-33-28-2e9fad477901
2026-07-14 14:33:28      97359 2026-06-30-19-33-28-503ba3fd890a
2026-07-14 14:33:28      96728 2026-07-01-13-33-28-2e886bf6ac5e
...  (twenty log objects delivered on this instance, exact count and names vary)
2026-07-14 14:33:39        620 2026-07-14-07-33-39-ce411f797a6d4dab

mkdir -p /tmp/access-logs
aws s3 sync s3://eastreach-manifest-access-logs/eastreach-watchpost-manifests/ /tmp/access-logs/

grep signed-routing-bundle.json /tmp/access-logs/* | grep {target_ip}

/tmp/access-logs/2026-07-14-07-33-39-ce411f797a6d4dab:09778fa77b49a530a9c83b9bf3f58e799e765bc4647e7c2860ed73adb2882326 eastreach-watchpost-manifests [14/Jul/2026:07:33:39 +0000] {target_ip} arn:aws:sts::719384620571:assumed-role/eastreach-dispatch-role/dispatch-runner BBC21BB2E7BC45A0 REST.GET.OBJECT signed-routing-bundle.json "GET /eastreach-watchpost-manifests/signed-routing-bundle.json HTTP/1.1" 200 - 621 621 1 0 "-" "Boto3/1.29.7 md/Botocore#1.29.7 ua/2.0 os/linux#5.15.0-107-generic md/arch#x86_64 lang/python#3.10.12 md/pyimpl#CPython cfg/retry-mode#standard Botocore/1.29.7" - f4ac44dcbf9f4f7fb26c922d80601681== SigV4 - AuthHeader 127.0.0.1:4566 - - - us-east-1
```

### exploitation: Establishing the pre-attack boundary

One question falls outside the nineteen-event chain entirely: it asks for the last legitimate use of the pending queue before the hijack, which by definition has to come from the internal shift traffic, not from the attacker IP. Now that the target queue name is known from the live chain's ReceiveMessage call, the same query pattern used to separate internal from external traffic earlier answers it directly: filter every 10.23.x ReceiveMessage against that queue, sort by time, and take the last

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson)
  | select(.sourceIPAddress | startswith("10.23."))
  | select(.eventName == "ReceiveMessage")
  | select((.requestParameters.queueUrl // .requestParameters.QueueUrl // "") | contains("eastreach-scout-recall-pending"))] |
  sort_by(.eventTime) | last | [.eventTime, .sourceIPAddress] | join("  ")' events.json

2026-07-14T07:33:27.387Z  {target_ip}
```

### exploitation: [1/18] What is the source IP on the last ReceiveMessage before a non-internal IP performs ReceiveMessage on that same queue?

The attack chain shows the target queue is eastreach-scout-recall-pending. Filtering every internal (10.23.x) ReceiveMessage against that queue and taking the latest one by timestamp gives the final legitimate drain before the diversion begins. Answer: {target_ip}

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson)
  | select(.sourceIPAddress | startswith("10.23."))
  | select(.eventName == "ReceiveMessage")
  | select((.requestParameters.queueUrl // .requestParameters.QueueUrl // "") | contains("eastreach-scout-recall-pending"))] |
  sort_by(.eventTime) | last | .sourceIPAddress' events.json

{target_ip}
```

**Expected:** shows the target queue is eastreach-scout-recall-pending.

### exploitation: [2/18] From which external IP did the contractor perform the full scout diversion attack (including PurgeQueue)?

PurgeQueue occurs exactly once across the whole account, and it is the most reliable anchor available: reading its sourceIPAddress identifies the live attacker without having to first decide which of the four contractor IPs matters. Answer: {target_ip}

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson)
  | select(.eventName == "PurgeQueue")] |
  first | .sourceIPAddress' events.json

{target_ip}
```

### exploitation: [3/18] On the live diversion source IP, which secret name returned AccessDenied on the first denied GetSecretValue call?

The reconstructed session shows three consecutive denied GetSecretValue calls before a successful one, meaning more than one secret is in play. Filtering to denied Secrets Manager reads on the attacker IP and taking the earliest by timestamp isolates which secret was probed first. Answer: eastreach/dispatch-signing-draft

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson)
  | select(.sourceIPAddress == "{target_ip}"
           and .eventSource == "secretsmanager.amazonaws.com"
           and .eventName == "GetSecretValue"
           and (.errorCode // "") != "")] |
  sort_by(.eventTime) | first | .requestParameters.secretId' events.json

eastreach/dispatch-signing-draft
```

**Expected:** shows three consecutive denied GetSecretValue calls before a successful one, meaning more than one secret is in play.

### analysis: [4/18] Which secret name was successfully read before the role assumption?

The same filter with the error-code condition inverted (no errorCode present) isolates the one GetSecretValue call that actually succeeded, which happens immediately before the first AssumeRole attempt. Answer: eastreach/dispatch-signing

```bash
jq -r '[.Events[] | (.CloudTrailEvent | fromjson)
  | select(.sourceIPAddress == "{target_ip}"
           and .eventName == "GetSecretValue"
           and (.errorCode // "") == "")] |
  first | .requestParameters.secretId' events.json

eastreach/dispatch-signing
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `cloud/Empty Chairs/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/cloud/Empty%20Chairs/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

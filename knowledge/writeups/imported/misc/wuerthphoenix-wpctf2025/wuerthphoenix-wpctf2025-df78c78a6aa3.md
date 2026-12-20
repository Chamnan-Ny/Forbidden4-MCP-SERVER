# Charger Confessions - CTF Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-90E6E987447D2D28`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/misc/easy/charger-confessions-part-1/walkthrough.md
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/misc/easy/charger-confessions-part-1/walkthrough.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

This challenge involves a combination of MQTT message interception, credential extraction, cryptographic decoding, and web exploitation. The goal is to progressively gather information from various sources to ultimately retrieve the flag.

## Concept

This challenge involves a combination of MQTT message interception, credential extraction, cryptographic decoding, and web exploitation. The goal is to progressively gather information from various sources to ultimately retrieve the flag.

## Objective

Reproduce the documented solution for Charger Confessions - CTF Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2: MQTT Broker Connection
- Step 3: Intercepting Admin Session Token
- Step 4: Decoding the Session Token
- Step 6: Finding the Encrypted Unlock Phrase

## Tools

curl

## Phases

### analysis: Step 2: MQTT Broker Connection

Since we need credentials for the web interface, we decide to investigate the MQTT broker first. We connect to the MQTT broker and subscribe to all topics using the wildcard # to monitor all message traffic:

```bash
mqtt sub -h  -p 1883 -t '#'```
```

### exploitation: Step 3: Intercepting Admin Session Token

While monitoring MQTT traffic, we intercept an interesting authentication message containing an admin session token:

<REDACTED_SECRET> artifact:
{
  "timestamp": "2025-09-02T15:13:08.660Z", 
  "event_type": "authentication_success", 
  "severity": "warning", 
  "source": "auth-proxy", 
  "user_identity": {
    "username": "service_account", 
    "role": "service", 
    "permissions": ["read", "monitor"]
  }, 
  "request_details": {
    "method": "PATCH", 
    "endpoint": "/api/v1/users/profile", 
    "source_ip": "{target_ip}", 
    "x_forwarded_for": "{target_ip}"
  }, 
  "session_info": {
    "session_id": "sess_admin_a47e19a0", 
    "session_token": "YWRtaW5fdXNlcjpTM2N1cjNfUEBzc3cwcmRfMjAyNQ==", 
    "expires_at": "2025-09-02T15:49:46Z"
  }
}

### exploitation: Step 4: Decoding the Session Token

The session_token field contains a base64-encoded string. When decoded: This gives us MQTT admin credentials in the format username:password.

```bash
echo "YWRtaW5fdXNlcjpTM2N1cjNfUEBzc3cwcmRfMjAyNQ==" | base64 -d
# Output: admin_user:S3cur3_P@ssw0rd_2025
```

**Expected:** gives us MQTT admin credentials in the format username:password.

### analysis: Step 6: Finding the Encrypted Unlock Phrase

With admin access to MQTT, we intercept another interesting message:

Documented artifact:
{
  "service": "credential_manager", 
  "status": "awaiting unlock command", 
  "encrypted_unlock_phrase": "5573767475206e66204a20626e207569662062656e6a6f", 
  "timestamp": 1756825989
}

### recon: Step 8: Discovering the Secure Channel

We also intercept a message revealing a secure administrative channel:

Documented artifact:
{
  "notice": "Secure administrative channel available", 
  "location": "internal/admin/secure_channel", 
  "timestamp": 1756826009
}

### analysis: Step 10: Receiving Web UI Credentials

After sending the unlock phrase, we receive web UI credentials:

Documented artifact:
{
  "username": "charger_webui",
  "password": "Alm0st_ChALL3ng3_S0lv3d!"
}

### analysis: Step 11: Web UI Authentication

Using these credentials, we authenticate to the web interface using HTTP Basic Authentication:

```bash
curl -u charger_webui:Alm0st_ChALL3ng3_S0lv3d! http://:/
```

### flag_recovery: Step 13: Retrieving the Flag

Finally, we make a request to the flag endpoint using our authenticated session: This returns the flag in the format WPCTF{...}.

```bash
curl -u charger_webui:Alm0st_ChALL3ng3_S0lv3d! http://:/cgi-bin/flag.cgi
```

**Expected:** returns the flag in the format <REDACTED_FLAG>

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/misc/easy/charger-confessions-part-1/walkthrough.md`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/misc/easy/charger-confessions-part-1/walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

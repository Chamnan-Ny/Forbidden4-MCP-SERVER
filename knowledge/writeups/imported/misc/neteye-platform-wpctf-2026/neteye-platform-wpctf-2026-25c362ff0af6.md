# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7E782735F7E67095`
> Repository: neteye-platform/wpctf-2026
> Original path: challenges/misc/hard/config-confidential/walkthrough.md
> Source: https://github.com/neteye-platform/wpctf-2026/blob/6967e181b3f1ad3fe2dc382e8fadfc03006566c6/challenges/misc/hard/config-confidential/walkthrough.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Wpctf 2026
**Difficulty:** 

## Description

Public wpctf 2026 write-up for Walkthrough.

## Concept

Public wpctf 2026 write-up for Walkthrough.

## Objective

Reproduce the documented solution for Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
{"error":"parameter not visible for this role","id":1337,
 "role":"visitor","requires":["service","admin"]}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** {"username":"visitor"}  200 {"username":"visitor","temporaryPassword":"xxxx-xxxx-xxxx",
                             "expiresIn":600,"sentTo":"the charger display"}
{"username":"admin"}    202 {"username":"admin","expiresIn":600,"sentTo":"+39 *** *** **41"}
{"username":"service"}  409 {"error":"no recovery contact registered for this account"}

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** [webd] password reset for visitor: temporary password staged in
       /run/station/pwreset.tmp, delivery via display
[webd] password reset for admin: temporary password staged in
       /run/station/pwreset.tmp, delivery via sms gateway
[ui] display: drawing reset screen from /run/station/pwreset.tmp
[ui] warn: field ticket 2291, technician says the reset code on the display was
     refused for visitor, a second reset a minute later worked fine

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** 580 TerminalSubnet   613 NtpServer    627 SyslogTarget   641 RouteTableName
629 TerminalGateway  620 DnsPrimary   634 VpnPeerHost    659 TerminalEgressAllowList

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** 1337  ERROR: read-only (conditional on another parameter)

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** [ctrl] terminal route mode changed to 1 (route suffix parameter now writable)
[ctrl] running /usr/libexec/station/netroute-init.sh eth0.2

## Source

- Repository: `neteye-platform/wpctf-2026`
- Path: `challenges/misc/hard/config-confidential/walkthrough.md`
- Commit: `6967e181b3f1ad3fe2dc382e8fadfc03006566c6`
- URL: https://github.com/neteye-platform/wpctf-2026/blob/6967e181b3f1ad3fe2dc382e8fadfc03006566c6/challenges/misc/hard/config-confidential/walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

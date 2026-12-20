---
id: script-scanutmp-old-ef2669
name: scanutmp old
description: !/usr/bin/python scan utmp and remove bogus entries works only for systems that have ut_pid linux has, BSD has not ps = os.popen("ps -edf").readlines()[1:]
category: forensics
triggers: [scanutmp old, forensics, python, scanutmp, old]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf-challenges-c96c800db4be
source_type: script
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# scanutmp old

> Converted from a script record. **Reference only:** this is
> challenge-specific exploit or analysis code. Keep `auto: false`
> and `trusted: false` unless it is reviewed and tested against a
> fixture.

**Source:** `jesusgavancho-ctf-challenges-c96c800db4be.json` (`TECH-AE7A4D2EDD440A16`)
**Source validation:** `imported`

## When to use

- scanutmp old
- forensics
- Python

## Steps

### 1. Review the documented script

!/usr/bin/python scan utmp and remove bogus entries works only for systems that have ut_pid linux has, BSD has not ps = os.popen("ps -edf").readlines()[1:]

**Expected:** The script's inputs and assumptions match the target.

### 2. scanutmp old

Run the documented scanutmp old script with challenge-specific values.

```python
#!/usr/bin/python
# scan utmp and remove bogus entries
# works only for systems that have ut_pid
# linux has, BSD has not

import utmp
from UTMPCONST import *
import time, os, string

a = utmp.UtmpRecord()

print "Removing bogus entries:"
print "%-10s %-10s %5s %-25s %-20s" % ("USER", "TTY", "PID", "HOST", "LOGIN")

ps = os.popen("ps aux").readlines()[1:]
#ps = os.popen("ps -edf").readlines()[1:]
pids = {}
for i in ps:
    user, pid = string.split(i)[:2]
    pids[int(pid)] = user

while 1:
    b = a.getutent()
    if not b:
        break
    if b[0] == USER_PROCESS:
        if (not pids.has_key(b[1])) or b[4]<>pids[b[1]]:
            print "%-10s %-10s %5i %-25s %-20s" % (b[4], b[2], b[1], b[5], time.ctime(b[8][0]))
            b = list(b)
            b[0] = DEAD_PROCESS
            b[4] = ''
            b[8] = (0, 0)
            a.pututline(b)
            a.getutent() # to move to next entry
a.endutent()
```

**Expected:** The script produces the documented output or exploit result.

### 3. scanutmp

Run the documented scanutmp script with challenge-specific values.

```python
#!/usr/bin/python
# scan utmp and remove bogus entries
# works only for systems that have ut_pid
# linux has, BSD has not

import utmp
from UTMPCONST import *
import time, os, string

a = utmp.UtmpRecord()

print ("Removing bogus entries:")
print ("%-10s %-10s %5s %-25s %-20s" % ("USER", "TTY", "PID", "HOST", "LOGIN"))

ps = os.popen("ps aux").readlines()[1:]
#ps = os.popen("ps -edf").readlines()[1:]
pids = {}
for i in ps:
    user, pid = i.split()[:2]
    pids[int(pid)] = user

for b in a:
    if b.ut_type == USER_PROCESS:
        if (b.ut_pid not in pids) or b.ut_user!=pids[b.ut_pid]:
            print ("%-10s %-10s %5i %-25s %-20s" % (b.ut_user, b.ut_line, b.ut_pid, b.ut_host, time.ctime(b.ut_tv[0])))
            b.ut_type = DEAD_PROCESS
            b.ut_host = ''
            b.ut_tv = (0, 0)
            a.pututline(b)
            a.getutent() # to move to next entry
```

**Expected:** The script produces the documented output or exploit result.

## Placeholders to review

`BSD`, `UTMPCONST`, `TTY`, `PID`, `HOST`, `LOGIN`, `USER_PROCESS`, `DEAD_PROCESS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

# scanutmp old

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE7A4D2EDD440A16`
> Repository: jesusgavancho/CTF-Challenges
> Original path: Forensics/100-HackedAccount/python-utmp-0.8/examples/scanutmp-old.py
> Source: https://github.com/jesusgavancho/CTF-Challenges/blob/9fb708d1b7a64ebc8309e3559b80d96915c6ada6/Forensics/100-HackedAccount/python-utmp-0.8/examples/scanutmp-old.py
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Challenges
**Difficulty:** 

## Description

!/usr/bin/python scan utmp and remove bogus entries works only for systems that have ut_pid linux has, BSD has not ps = os.popen("ps -edf").readlines()[1:]

## Concept

!/usr/bin/python scan utmp and remove bogus entries works only for systems that have ut_pid linux has, BSD has not ps = os.popen("ps -edf").readlines()[1:]

## Objective

Use the documented scanutmp old script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- scanutmp old
- forensics
- Python
- scanutmp

## Tools

python

## Phases

### analysis: Review the documented script

!/usr/bin/python scan utmp and remove bogus entries works only for systems that have ut_pid linux has, BSD has not ps = os.popen("ps -edf").readlines()[1:]

**Expected:** The script's inputs and assumptions match the target.

### exploitation: scanutmp old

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

### exploitation: scanutmp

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

## Source

- Repository: `jesusgavancho/CTF-Challenges`
- Path: `Forensics/100-HackedAccount/python-utmp-0.8/examples/scanutmp-old.py`
- Commit: `9fb708d1b7a64ebc8309e3559b80d96915c6ada6`
- URL: https://github.com/jesusgavancho/CTF-Challenges/blob/9fb708d1b7a64ebc8309e3559b80d96915c6ada6/Forensics/100-HackedAccount/python-utmp-0.8/examples/scanutmp-old.py
- Source: https://github.com/jesusgavancho/CTF-Challenges/blob/9fb708d1b7a64ebc8309e3559b80d96915c6ada6/Forensics/100-HackedAccount/python-utmp-0.8/examples/scanutmp.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

---
id: challenge-task-2-neighborhood-watch-bypass-9fbbf5
name: TASK 2 - Neighborhood Watch Bypass
description: Assist Kyle at the old data center with a fire alarm that just won't chill.
category: misc
triggers: [task 2 - neighborhood watch bypass, general, sans holiday hack challenge 2025, task, neighborhood, watch, bypass]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2025-b34fa6caad54
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TASK 2 - Neighborhood Watch Bypass

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2025-b34fa6caad54.json` (`TECH-723770272ACB836F`)
**Source validation:** `imported`

## When to use

- TASK 2 - Neighborhood Watch Bypass
- general
- SANS Holiday Hack Challenge 2025

## Steps

### 1. PROCEDURE :

Right next to the entrance to the (Deprecated) Data Centre, we meet Kyle Parrish - a fireman who is having trouble with the building's fire alarm. It keeps going off even though there is no actual fire and it appears as though someone has intentionally locked us out of the system. Entering the terminal we are welcomed by the following banner: So first of all, let' see what powers we have (as the hint suggests) by using sudo -l to see what we are allowed to run on the system with elevated privile Documented artifact: 🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨 DOSIS NEIGHBORHOOD FIRE ALARM SYSTEM - LOCKOUT MODE 🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨🔥🚨 🚨 EMERGENCY ALERT: Fire alarm system admin access has been compromised! 🚨 The fire safety systems are experiencing interference and admin privileges have been mysteriously revoked. The neighborhood's fire protection infrastructure is at risk! ⚠️ CURRENT STATUS: Limited to standard user a

**Expected:** 🏠 chiuser @ Dosis Neighborhood ~ 🔍 $ cd bin 🏠 chiuser @ Dosis Neighborhood ~/bin 🔍 $ nano ~/bin/ps ... #!/bin/bash exec /bin/bash -p ... 🏠 chiuser @ Dosis Neighborhood ~/bin 🔍 $ chmod 755 ~/bin/ps

### 2. PROCEDURE : (command 2)

Right next to the entrance to the (Deprecated) Data Centre, we meet Kyle Parrish - a fireman who is having trouble with the building's fire alarm. It keeps going off even though there is no actual fire and it appears as though someone has intentionally locked us out of the system. Entering the terminal we are welcomed by the following banner: So first of all, let' see what powers we have (as the hint suggests) by using sudo -l to see what we are allowed to run on the system with elevated privile Documented artifact: 🏠 chiuser @ Dosis Neighborhood ~ 🔍 $ sudo -l Matching Defaults entries for chiuser on 7c50429dd2e8: env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin, use_pty, secure_path=/home/chiuser/bin\:/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin, env_keep+="API_ENDPOINT API_PORT RESOURCE_ID HHCUSERNAME", env_keep+=PATH User chiuser may run the following commands on 7c50429dd2e8: (root) NOP

**Expected:** 🏠 chiuser @ Dosis Neighborhood ~ 🔍 $ cd bin 🏠 chiuser @ Dosis Neighborhood ~/bin 🔍 $ nano ~/bin/ps ... #!/bin/bash exec /bin/bash -p ... 🏠 chiuser @ Dosis Neighborhood ~/bin 🔍 $ chmod 755 ~/bin/ps

### 3. PROCEDURE : (command 3)

Right next to the entrance to the (Deprecated) Data Centre, we meet Kyle Parrish - a fireman who is having trouble with the building's fire alarm. It keeps going off even though there is no actual fire and it appears as though someone has intentionally locked us out of the system. Entering the terminal we are welcomed by the following banner: So first of all, let' see what powers we have (as the hint suggests) by using sudo -l to see what we are allowed to run on the system with elevated privile Documented artifact: 🏠 chiuser @ Dosis Neighborhood ~ 🔍 $ cat /usr/local/bin/system_status.sh #!/bin/bash echo "=== Dosis Neighborhood Fire Alarm System Status ===" echo "Fire alarm system monitoring active..." echo "" echo "System resources (for alarm monitoring):" free -h echo -e "\nDisk usage (alarm logs and recordings):" df -h echo -e "\nActive fire department connections:" w echo -e "\nFire alarm monitoring processes:" ps aux | grep -E "(alarm|fire|monitor|safety)" | head -5 || echo "No ac

**Expected:** 🏠 chiuser @ Dosis Neighborhood ~ 🔍 $ cd bin 🏠 chiuser @ Dosis Neighborhood ~/bin 🔍 $ nano ~/bin/ps ... #!/bin/bash exec /bin/bash -p ... 🏠 chiuser @ Dosis Neighborhood ~/bin 🔍 $ chmod 755 ~/bin/ps

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

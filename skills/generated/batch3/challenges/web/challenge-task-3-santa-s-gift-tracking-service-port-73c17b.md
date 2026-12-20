---
id: challenge-task-3-santa-s-gift-tracking-service-port-73c17b
name: TASK 3 - Santa's Gift-Tracking Service Port
description: Chat with Yuri near the apartment building about Santa's mysterious gift tracker and unravel the holiday mystery.
category: web
triggers: [task 3 - santa s gift-tracking service port, general, sans holiday hack challenge 2025, task, santa, gift-tracking, service, port]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2025-7846ed47af35
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TASK 3 - Santa's Gift-Tracking Service Port

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2025-7846ed47af35.json` (`TECH-6B9E6C1B5F61ECF7`)
**Source validation:** `imported`

## When to use

- TASK 3 - Santa's Gift-Tracking Service Port
- general
- SANS Holiday Hack Challenge 2025

## Steps

### 1. PROCEDURE :

The terminal greeting tells us that the Neighborhood Santa-Tracking Service was originally intended to run on port 8080, but some gnomes have managed to change this port. The terminal also conveniently tells us to use the ss tool to identify the new port and then connect to it. Running ss with the -tlpn switch will show us what ports are open on the system and are LISTENING for a connection: From this we can see that there is an application listening on port 12321 which is an unusual port, and g Documented artifact: 🎄 tinkerer @ Santa Tracker ~ 🎅 $ curl localhost:12321 { "status": "success", "message": "\ud83c\udf84 Ho Ho Ho! Santa Tracker Successfully Connected! \ud83c\udf84", "santa_tracking_data": { "timestamp": "2025-11-07 14:19:54", "location": { "name": "Evergreen Estates", "latitude": 62.361137, "longitude": -124.692152 }, "movement": { "speed": "944 mph", "altitude": "14208 feet", "heading": "42\u00b0 E" }, "delivery_stats": { "gifts_delivered": 2305164, "cookies_eaten": 43673,

**Expected:** 🎄 tinkerer @ Santa Tracker ~ 🎅 $ ss -tlpn State Recv-Q Send-Q Local Address:Port Peer Address:Port Process LISTEN 0 5 0.0.0.0:12321 0.0.0.0:*

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

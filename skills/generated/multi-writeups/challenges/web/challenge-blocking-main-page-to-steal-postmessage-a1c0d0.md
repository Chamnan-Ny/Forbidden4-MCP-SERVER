---
id: challenge-blocking-main-page-to-steal-postmessage-a1c0d0
name: Blocking main page to steal postmessage
description: According to this Terjanq writeup blob documents created from null origins are isolated for security benefits, which means that if you maintain busy the main page, the iframe page is going to be executed. Basically in that challenge an isolated iframe is executed and right after it's loaded the parent page is going to send a post message with the flag.\ However, that postmessage communication is vulnerable to XSS (the iframe can execute JS code). Therefore, the goal of the attacker is to let the parent create the iframe, but before let the parent page send the sensitive data (flag) keep it bus
category: web
triggers: [blocking main page to steal postmessage, xss, unknown, blocking, main, page, steal, postmessage]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-299d72d75615
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Blocking main page to steal postmessage

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-299d72d75615.json` (`TECH-E5DF12EAD873A62B`)
**Source validation:** `imported`

## When to use

- Blocking main page to steal postmessage
- xss
- Unknown

## Steps

### 1. Winning RCs with Iframes

According to this Terjanq writeup blob documents created from null origins are isolated for security benefits, which means that if you maintain busy the main page, the iframe page is going to be executed. Basically in that challenge an isolated iframe is executed and right after it's loaded the parent page is going to send a post message with the flag.\ However, that postmessage communication is vulnerable to XSS (the iframe can execute JS code). Therefore, the goal of the attacker is to let the

```bash
window.addEventListener('message', (e) => {
    if (e.data == 'blob loaded') {
        $("#previewModal").modal();
    }
});
```

### 2. Winning RCs with Iframes (command 2)

According to this Terjanq writeup blob documents created from null origins are isolated for security benefits, which means that if you maintain busy the main page, the iframe page is going to be executed. Basically in that challenge an isolated iframe is executed and right after it's loaded the parent page is going to send a post message with the flag.\ However, that postmessage communication is vulnerable to XSS (the iframe can execute JS code). Therefore, the goal of the attacker is to let the

```bash
const buffer = new Uint8Array(1e7);
win?.postMessage(buffer, '*', [buffer.buffer]);
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

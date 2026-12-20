# Coffee Shop WiFi — WPA Handshake

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3891640E92F812F1`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/forensics/Coffee Shop WiFi — WPA Handshake.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/Coffee%20Shop%20WiFi%20—%20WPA%20Handshake.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** EACAS
**Difficulty:** 

## Description

Free WiFi at a tech conference in Addis Ababa was abused by an attacker. The EACA 2026 conference network team noticed unusual login attempts on their guest network and pulled a packet capture during the incident window. Your job: figure out what happened. The conference organizers set up a guest WiFi network for attendees at EACA 2026 — "EACA2026-Guest." Midway through the event, the network team noticed something strange: repeated connection attempts from a device that didn't belong to any registered attendee. They captured some traffic during the incident. See if you can recover what happened — and what the attacker found. Files: Coffeeshop_wifi.zip → coffeeshop_wifi.cap, coffeeshop_flag.zip (password-protected), wordlist.txt

## Concept

Free WiFi at a tech conference in Addis Ababa was abused by an attacker. The EACA 2026 conference network team noticed unusual login attempts on their guest network and pulled a packet capture during the incident window. Your job: figure out what happened. The conference organizers set up a guest WiFi network for attendees at EACA 2026 — "EACA2026-Guest." Midway through the event, the network team noticed something strange: repeated connection attempts from a device that didn't belong to any registered attendee. They captured some traffic during the incident. See if you can recover what happened — and what the attacker found. Files: Coffeeshop_wifi.zip → coffeeshop_wifi.cap, coffeeshop_flag.zip (password-protected), wordlist.txt

## Objective

Reproduce the documented solution for Coffee Shop WiFi — WPA Handshake and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Crack the Password-Protected ZIP
- Flag

## Phases

### analysis: 2. Crack the Password-Protected ZIP

The zip coffeeshop_flag.zip is password-protected. The provided wordlist.txt contains ~500 conference-themed passwords.

```bash
while read pwd; do
    unzip -t -P "$pwd" coffeeshop_flag.zip &>/dev/null && echo "FOUND: $pwd" && break
  done < wordlist.txt

FOUND: addis2026
```

### flag_recovery: Flag

[REDACTED]*

**Expected:** [REDACTED]

## Lessons Learned

- A captured 4-way WPA2 handshake (EAPOL 1–4 frames) can be cracked offline — the passphrase is the only secret protecting the PSK.
- Weak, guessable guest-network passwords defeat WPA2 even when the handshake exchange itself is sound.
- Password-protected archives are only as strong as their passwords: a ~500-entry themed wordlist cracked this one in seconds.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/forensics/Coffee Shop WiFi — WPA Handshake.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/Coffee%20Shop%20WiFi%20—%20WPA%20Handshake.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

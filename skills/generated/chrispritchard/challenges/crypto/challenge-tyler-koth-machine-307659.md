---
id: challenge-tyler-koth-machine-307659
name: Tyler KOTH machine
description: /root/root.txt /home/narrator/user.txt /home/tdurden/user.txt /srv/public/flag.txt /centos_chroot/root/flag.txt /var/www/html/betatest/checkuser.php (thanks to mug3njutsu on discord for this)
category: crypto
triggers: [tyler koth machine, rsa, tryhackme, tyler, koth, machine]
tools: [curl, wget, file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: chrispritchard-ctf-writeups-c47fa5b36729
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Tyler KOTH machine

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-c47fa5b36729.json` (`TECH-5620552CFF8700E9`)
**Source validation:** `imported`

## When to use

- Tyler KOTH machine
- rsa
- TryHackMe

## Steps

### 1. Keys

TDurden's id_rsa: Narrator's id_rsa: Documented artifact: -----BEGIN RSA PRIVATE KEY----- MIIEowIBAAKCAQEAvtKk2o/D5bl3eKcmDTBjy2z9mU8IeCPIVQjZ5M2i+6F122aJ VbXoTgmsMvgzoJ3HCBB1KjIBLzhBLPtrv/lKVsS+7dUEp8i7zKzCgJy1wUA869ri cey44ZYvML+5yF/NxHKc1OzNm1YhhqV4cTgEGulHe6UVV3pIe9amSNtiO2YPzTz0 s7DG5tAkKyfUPidpLoLvxCuFULEdQjjLPu7LHdIJB0PD6KCx69fseE63/g0W/x9N oY5dU2mefPQosZUEDVHx8y41557hO6rJXF/HOjnu7L+3vNPDPO2aJHYa4n1ma38A sWmeeA+sVmHUknGMzCqi4dB0MTtyqJInEYEycQIDAQABAoIBACrKQX1hT6Rr+oZr tPSwLTCouBVwy41lOL8YxQOxuSKEClGwpIs7x2P4d0zWq30Q5FjCmANmQy27h6H2 nyrlU+4xID9kzS5yrOows0zz1y4GoaKh6rVxR+QOMXbVB2wPT60FpnV4xIJYxhvT bza0QPdn6EeptSdwnGBoudEMoPKAhVCvPx//oGK7FNH/OYp7iLIrgIi5cb0xCKUC X/ZuifgBoYKim1hnLRnLVJPIn6ZZ3ZUYgaEo2TnMe5adtyEbPq1E/HwuHM4JAINu QHoWEWPaLUKaekdV18sbiF6i1Bpc+V8CbesYZBXvvDs8uI6RIzXUSXD5ul7MZ4oK 89RxwgECgYEA40O7hIpZdUiuavnUr9LWknxK8xhQzqoffi8nVibJGmS7u/qDGBWO ceC0iGpFxnAzpFYDAtL92LOD2sb83bLCHwhWVCctlE568D5P2XE84S7IWbRHLoEs bBLaaHHI90XAGrhRvTFKMQHEl9tRykpnq6Ip9HqgB5KDHXGed45J9UkCgYEA1vNW 

### 2. Keys (command 2)

TDurden's id_rsa: Narrator's id_rsa: Documented artifact: -----BEGIN RSA PRIVATE KEY----- MIIEpAIBAAKCAQEA1K2sm2qTl2aSKcmkCrUWXS9e090v6UvxF/W9Cpm/0ycPcmij zvLltqIyM3j4ZtmFfpAUQ+Xg7YvE3SRRBZVw2G+x+QbIM6JgzkC5o5uD02FJGvOT ouCiDb9QOtRCMNQ6r6H7QXNufX+yJ4L3bTi7UnhBtSn5oCjhfUhBkHxfYQt672gm z4vjn2Ndtlov0poX5eaNeyyMLiohzDQv2I5dK+OvV+H50ZLD3esnRS7PsPG4k3lf kB4lQp7NKrMF/Ye6c3CY9gGL8pAeDMTDYpBNDfLcBgz/cSLZUg4SYc6F0y/EKybT 1F3z6qK3spAuurOVQvSDqw4+1ZSPQSP23WtXyQIDAQABAoIBABh2SW4u2f8GCzXH PZkFrybUtgGEZWheFcL9vtqjSI8O5RXxtzWsdoOFMGT/OwMJbfNauxn8LNzlwKT2 8mLEB5C9eCj+gLR/rsbKZw/MaWM8w13YOlj3oWwXXzEFDP/0yTM+XFnw3vqMX39v 7umfJtybfGNMCqxDR3xTfUcTJx1QMN8GjeFgNAAWYM7i7E83QfWfwWo/rcaNx1KN FjJSmn0Qd7lcTLdgA2oHPAe6BvEq2P3EDY1ecWEvsMIbmM/cZsJLSdi/9HlqkRF8 xsrlB9Cz019o3mMog8356ibM2TOPik+cWumzLqu09ddza4VEfxT30xsXYnaYKDxu wBPxaUkCgYEA/RQBzDU/Fy3nq1UYCTJMtni9Z6rOLzm3X1uAKNJmKq5mMEERnx6m MA4YYun3yvkQbG4Mq2Mptm1uw3Yph8wQmKIszNrfNc97CVb0h20S6XSxOD3SXN49 Xut4GiKPMjS9gh/k/56l2j+yy366hOdkiNDj+C0oMBN9k+M5r+++g4sCgYEA1yJD 

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

# Example: show forensic working directory

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8E9EAE28479F116`
> Repository: JoeLipinski/CTF-Writeups
> Original path: markdown/Huntress '25/Day 21/🕵️ Follow The Money.md
> Source: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/Huntress%20'25/Day%2021/🕵️%20Follow%20The%20Money.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Introduction 2. Setup 3. Reconnaissance 4. Enumeration 5. Exploitation 6. Privilege Escalation 7. Post-Exploitation/Flag 8. Lessons Learned 9. References

## Concept

1. Introduction 2. Setup 3. Reconnaissance 4. Enumeration 5. Exploitation 6. Privilege Escalation 7. Post-Exploitation/Flag 8. Lessons Learned 9. References

## Objective

Reproduce the documented solution for Example: show forensic working directory and recover the flag.

## Prerequisites

- Operating System: Kali (or your preferred analysis OS) Tools Used: #strings, #ripgrep, #munpack, #openssl (base64), web browser, curl, jq Network Configuration: Offline analysis of .eml files; web access used to follow decoded links (no VPN required)

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

curl, python, strings, file, openssl

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
---
## Reconnaissance

### Initial Scanning
The starting point was extracting and inspecting the five `.eml` files. We looked for attachments, inline bodies, and MIME-encoded data.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
**Findings:**
- **`Attachments`**: Base64-encoded images (headshots) — no steganographic payload found.
- **`Embedded Links`**: Several MIME/quoted-printable encoded URLs, including a Googleusercontent link (403) and links to the bank and title company sites.

---
## Enumeration

### Web Enumeration (if applicable)
The title company website included a **Transfer Closing Funds** button that triggered a modal with a matrix-like backdrop. Submitting arbitrary data to the modal produced a response containing a Base64 string and a Retrieval ID.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
**Interesting Discoveries:**
- **Discovery**: Submitting nonsense data to the title company form returned a Base64 payload `aHR0cHM6Ly9uMHRydXN0eC1ibG9nLm5ldGxpZnkuYXBwLw==` and `Retrieval ID: 471082`.
- **Decoded Payload**: `https://n0trustx-blog.netlify.app/` — a Netlify blog controlled by the actor `N0TrustX`.

---
## Exploitation

### Vulnerability Identification
There was no classic exploit — the attack flow was social/OSINT oriented. The key "exploitation" step in this CTF was following artifacts: decode MIME, visit decoded links, and interact with the title-company form which intentionally exposed a pointer to attacker infrastructure.

**Exploitation Steps:**
1. Decode quoted-printable / MIME encoded links from `.eml` files.
2. Visit the decoded Netlify blog and follow links to the GitHub account `https://github.com/N0TrustX`.
3. Download the HTML payload from the repository as instructed in the README.
4. Open the HTML locally and enter the provided `Retrieval ID`.

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
---
## Privilege Escalation

### Enumerating for Privilege Escalation
This CTF did not include host compromise or privilege escalation — the challenge was focused on OSINT, artifact parsing, and following an investigation chain to a hosted resource that yielded the flag.

**Steps to Escalate Privileges:**
1. N/A in this challenge — no system-level access was required.

---
## Post-Exploitation/Flag
### Capturing the Flag
The GitHub repo README instructed to download an HTML file and input the Retrieval ID obtained from the title company modal (`471082`). Doing so displayed the flag.

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
> [!success] Flag
> `<REDACTED_FLAG>`

---
## Lessons Learned
- OSINT and careful decoding of MIME/quoted-printable strings can reveal hidden routes to attacker infrastructure.
- Web forms and developer/test pages on organizations' websites can leak pointers (IDs, encoded URLs) when manipulated — always treat unexpected form responses as potential leads.
- Follow the chain of evidence: attachments → encoded links → decoded domains → GitHub/hosted resources.

---
## References
- Base64 decoding: `base64` CLI / `openssl base64 -d`
- Quoted-printable decoding: Python `quopri` module or `ripmime`/`munpack`
- GitHub: `https://github.com/N0TrustX`
- Netlify blog discovered: `https://n0trustx-blog.netlify.app/`

---
**Disclaimer** 
This write-up is for educational purposes only. Always obtain proper authorization before testing or exploiting any system.

## Source

- Repository: `JoeLipinski/CTF-Writeups`
- Path: `markdown/Huntress '25/Day 21/🕵️ Follow The Money.md`
- Commit: `5252d88d73c4d69499573bae113eeee6ccca2699`
- URL: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/Huntress%20'25/Day%2021/🕵️%20Follow%20The%20Money.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

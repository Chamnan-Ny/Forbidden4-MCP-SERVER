# Lian Yu

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3005CBB419E0AED6`
> Repository: Aymwvn/CTF-Writeups
> Original path: web/thm_lian_yu/README.md
> Source: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/web/thm_lian_yu/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** ually yield an SSH password and, from there, a straightforward sudo/GTFOBins root escalation.
**Difficulty:** easy

## Description

An Arrow-themed CTF box, no guided tasks — just a target IP and a handful of questions to answer along the way. The whole chain is a scavenger hunt: a hidden web directory leads to a hidden sub-directory, which leads to a Base58-encoded ticket file, which leads to FTP credentials, which leads to three files — two of them deliberately corrupted or steganographically loaded — that eventually yield an SSH password and, from there, a straightforward sudo/GTFOBins root escalation.

## Concept

An Arrow-themed CTF box, no guided tasks — just a target IP and a handful of questions to answer along the way. The whole chain is a scavenger hunt: a hidden web directory leads to a hidden sub-directory, which leads to a Base58-encoded ticket file, which leads to FTP credentials, which leads to three files — two of them deliberately corrupted or steganographically loaded — that eventually yield an SSH password and, from there, a straightforward sudo/GTFOBins root escalation.

## Objective

An Arrow-themed CTF box, no guided tasks — just a target IP and a handful of questions to answer along the way. The whole chain is a scavenger hunt: a hidden web directory leads to a hidden sub-directory, which leads to a Base58-encoded ticket file, which leads to FTP credentials, which leads to three files — two of them deliberately corrupted or steganographically loaded — that eventually yield an SSH password and, from there, a straightforward sudo/GTFOBins root escalation.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 7/7 snippets parsed; none executed.

## Indicators

- Web Directory Enumeration (gobuster) Extension-Based Brute Forcing HTML Source Inspection Base58 Decoding FTP Enumeration File Signature Repair (hexedit) Steganography (steghide) S

## Tools

nmap, gobuster, dirb, strings, file, steghide, cyberchef

## Phases

### recon: 1. Nmap Scan

FTP and a web server are the two obvious starting points; rpcbind without a paired NFS port in this scan suggests it's likely not the intended path here (unlike VulnNet Internal).

```bash
nmap -sV -O {target_ip}
```

**Expected:** 21/tcp  open  ftp     vsftpd 3.0.2
22/tcp  open  ssh     OpenSSH 6.7p1 Debian 5+deb8u8
80/tcp  open  http    Apache httpd
111/tcp open  rpcbind 2-4 (RPC #100000)

### recon: 2. Discovering the Hidden `/island` Directory

Perform the documented 2. Discovering the Hidden `/island` Directory step.

```bash
gobuster dir -u http://{target_ip}/ -w /usr/share/wordlists/dirb/big.txt
```

**Expected:** island   (Status: 301) [--> http://{target_ip}/island/]

### analysis: 3. The `/island` Page — A Code Word

vigilante is flagged as important immediately — it turns out to be the FTP username used later.

Documented artifact:
Ohhh Noo, Don't Talk.............
I wasn't Expecting You at this Moment. I will meet you there
You should find a way to Lian_Yu as we are planed. The Code Word is:
vigilante

### enumeration: 4. Deeper Enumeration — Finding `/island/2100`

Directories can nest — the same brute-force technique that found /island off the root needs to be repeated against every new directory discovered, not just run once at the top level.

```bash
gobuster dir -u http://{target_ip}/island/ -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt
```

**Expected:** 2100   (Status: 301) [--> http://{target_ip}/island/2100/]

### exploitation: 5. `view-source` Reveals the Next Hint

The visible page is just an embedded video — the actual clue (.ticket extension) is sitting in an HTML comment that never renders.

Documented artifact:

### exploitation: 6. Extension-Aware Brute Force Finds the Ticket File

Perform the documented 6. Extension-Aware Brute Force Finds the Ticket File step.

```bash
gobuster dir -u http://{target_ip}/island/2100/ -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -x .ticket
```

**Expected:** green_arrow.ticket   (Status: 200) [Size: 71]

### analysis: 7. Reading the Ticket — A Base58 Token

Perform the documented 7. Reading the Ticket — A Base58 Token step.

**Expected:** This is just a token to get into Queen's Gambit(Ship)

RT▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓

### analysis: 9. FTP Login and File Retrieval

Three files down — worth noting the username vigilante from step 3 and the Base58-decoded password from step 8 are both required together; neither alone gets you in.

```bash
ftp -n {target_ip}
ftp> user vigilante
ftp> [Base58-decoded password]
```

### analysis: 9. FTP Login and File Retrieval (command 2)

Three files down — worth noting the username vigilante from step 3 and the Base58-decoded password from step 8 are both required together; neither alone gets you in.

Documented artifact:
230 Login successful.
ftp> ls
Leave_me_alone.png   511720 bytes
Queen's_Gambit.png   549924 bytes
aa.jpg                191026 bytes
ftp> get Leave_me_alone.png
ftp> get Queen's_Gambit.png
ftp> get aa.jpg

### analysis: 10. A Deliberately Corrupted PNG Header

A real PNG must start with 89 50 4E 47 0D 0A 1A 0A. This isn't even close — the bytes have been deliberately scrambled, not just extension-renamed (unlike the Madness room's file-mismatch trick). Opening it with hexedit and manually correcting the first bytes:

```bash
hexdump -C -n 8 Leave_me_alone.png
```

**Expected:** 58 45 6f ae 0a 0d 1a 0a
...
89 50 4E 47 0D 0A 1A 0A   ← corrected

### analysis: 11. Viewing the Repaired Image

Another password fragment, revealed only because the header was manually patched back to a valid PNG signature first.

**Expected:** Just Leave me alone
Here take it what you want
pa▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓

### analysis: 12. Steganography on `aa.jpg`

Flavor text — the real payload is the second extracted file: The filename shado (echoing /etc/shadow) is a strong hint about what this value is for — an SSH password.

```bash
steghide extract -sf aa.jpg
```

**Expected:** wrote extracted data to "ss.zip".
...
inflating: passwd.txt
inflating: shado
...
M3▓▓▓▓▓▓▓

## Lessons Learned

- This room is a genuine scavenger hunt disguised as a pentest box, and it strings together nearly every "check the thing nobody checks" habit into one chain: 1.
- Directory brute-forcing isn't a one-shot action.
- Every newly discovered directory needs its own gobuster run — /island only led to /island/2100 because it got scanned again, not just visited once.
- view-source should be reflexive, not situational.
- The entire next step of the chain (.ticket extension) was sitting in an HTML comment on a page that otherwise looked like a dead end (just an embedded video).
- Not every encoded string is Base64.

## Source

- Repository: `Aymwvn/CTF-Writeups`
- Path: `web/thm_lian_yu/README.md`
- Commit: `ab5c7caad986ebdfcc99c1677aea89f82f12d053`
- URL: https://github.com/Aymwvn/CTF-Writeups/blob/ab5c7caad986ebdfcc99c1677aea89f82f12d053/web/thm_lian_yu/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

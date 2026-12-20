# cyber defenders bankingtroubles lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ABBA1DACE3AE5C53`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_bankingtroubles_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_bankingtroubles_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

BankingTroubles Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Hard Tools Used: Volatility 2, strings, foremost, peepdf, pdf-parser, jsunpack Summary: This lab involves investigating a compromised Windows XP host. Initial access was achieved through a phishing email containing a link to a malicious PDF that, when opened in Acrobat Reader, executed embedded JavaScript leading to infection. Analysis identified that firefox.exe spawned AcroRd32.exe which in turn, executed the malicious JavaScript. This was a challenging yet enjoyable lab, I highly recommend giving it a go. Scenario: Company X has contacted you to perform forensics work on a recent incident that occurred. One of their employees had received an e-mail from a co-worker that pointed to a PDF file. Upon opening, the employee did not notice anything; however, they recently had unusual activity in their bank

## Concept

BankingTroubles Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Hard Tools Used: Volatility 2, strings, foremost, peepdf, pdf-parser, jsunpack Summary: This lab involves investigating a compromised Windows XP host. Initial access was achieved through a phishing email containing a link to a malicious PDF that, when opened in Acrobat Reader, executed embedded JavaScript leading to infection. Analysis identified that firefox.exe spawned AcroRd32.exe which in turn, executed the malicious JavaScript. This was a challenging yet enjoyable lab, I highly recommend giving it a go. Scenario: Company X has contacted you to perform forensics work on a recent incident that occurred. One of their employees had received an e-mail from a co-worker that pointed to a PDF file. Upon opening, the employee did not notice anything; however, they recently had unusual activity in their bank

## Objective

Reproduce the documented solution for cyber defenders bankingtroubles lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:
- TLDR: (command 2)
- URL.

## Tools

python, strings, file, foremost, volatility

## Phases

### analysis: TLDR:

Run strings against the memory dump and grep for URLs, focusing on URLs that include an IP rather than a domain name. Using the pstree plugin, we can see that all svchost.exe processes are legitimate (i.e., there is no process masquerading as svchost.exe): Using the malfind plugin, we can look for injected code: • In the output, we can see many results, which is extremely suspicious: Each process contains an injected PE file, as identified through the PE file header: Let’s run the strings comman

```bash
strings Bob.vmem | grep -F '.php' | grep '^http:'
```

**Expected:** .\volatility_2.6_win64_standalone.exe -f "Bob.vmem" --
profile=WinXPSP2x86 -g 0x80544ce0 malfind | Select-String -Pattern
"Process:"
...
.\volatility_2.6_win64_standalone.exe -f "Bob.vmem" --
profile=WinXPSP2x86 -g 0x80544ce0 memdump -p 1752 -D .
...
foremost -i 1752.dmp -o banking_troubles/
...
md5sum * | grep "528afe08e437765cc"
...
peepdf 00601560.pdf
...
pdf-parser.py --raw -o 1054 -f 00601560.pdf -d mal.js
...
o

### analysis: TLDR: (command 2)

Run strings against the memory dump and grep for URLs, focusing on URLs that include an IP rather than a domain name. Using the pstree plugin, we can see that all svchost.exe processes are legitimate (i.e., there is no process masquerading as svchost.exe): Using the malfind plugin, we can look for injected code: • In the output, we can see many results, which is extremely suspicious: Each process contains an injected PE file, as identified through the PE file header: Let’s run the strings comman

```bash
strings 1752.dmp | grep "PDF.php"
```

**Expected:** .\volatility_2.6_win64_standalone.exe -f "Bob.vmem" --
profile=WinXPSP2x86 -g 0x80544ce0 malfind | Select-String -Pattern
"Process:"
...
.\volatility_2.6_win64_standalone.exe -f "Bob.vmem" --
profile=WinXPSP2x86 -g 0x80544ce0 memdump -p 1752 -D .
...
foremost -i 1752.dmp -o banking_troubles/
...
md5sum * | grep "528afe08e437765cc"
...
peepdf 00601560.pdf
...
pdf-parser.py --raw -o 1054 -f 00601560.pdf -d mal.js
...
o

### analysis: URL.

Using the following command: • We can hunt for all URLs within the memory dump. I came across the following interesting URL: Answer: http://search-network-plus.com/load.php?a=a&st=Internet Explorer 6.0&e=2 The shellcode for Acrobat v8 exploits a specific vulnerability. Provide the CVE number. Unfortunately, due to pdf-parser.py not working for me, I can’t analyse the malicious JavaScript using jsunpackn. Answer: CVE-2008-2992

```bash
strings Bob.vmem | grep "^http:"
```

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_bankingtroubles_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_bankingtroubles_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

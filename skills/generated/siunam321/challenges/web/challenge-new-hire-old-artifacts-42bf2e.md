---
id: challenge-new-hire-old-artifacts-42bf2e
name: New Hire Old Artifacts
description: Welcome to my another writeup! In this TryHackMe New Hire Old Artifacts room, you'll learn: Investigate attack via Splunk and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆
category: web
triggers: [new hire old artifacts, general, tryhackme, new, hire, old, artifacts]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-38b34b747543
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# New Hire Old Artifacts

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-38b34b747543.json` (`TECH-A0BDF8734D4DFEDC`)
**Source validation:** `imported`

## When to use

- New Hire Old Artifacts
- general
- TryHackMe

## Steps

### 1. Question 1 - A Web Browser Password Viewer executed on the infected machine. What is the name of the binary? Enter the full path.

We can go to the http://MACHINE_IP:8000 to use Splunk: Then click "Search & Reporting" to use the search function of Splunk: Now, we can go to the search bar to search everything (*), and search all time events: According to the question, we need to find a binary that infecting the machine. To do so, I'll use a filter query: This will only show table Image, distinct values, and anything value that contains .exe: The C:\Users\FINANC~1\AppData\Local\Temp\11111.exe seems weird. Answer: C:\Users\FIN Documented artifact: Image="*.exe" | dedup Image | table Image

**Expected:** show table Image, distinct values, and anything value that contains .

### 2. Question 2 - What is listed as the company name?

Let's view that event: Hmm... Nothing stands out. Let's search for it's company name: Found it! Answer: NirSoft Documented artifact: Image="C:\\Users\\FINANC~1\\AppData\\Local\\Temp\\11111.exe" | table Company | dedup Company

### 3. Question 3 - Another suspicious binary running from the same folder was executed on the workstation. What was the name of the binary? What is listed as its orig

Filter query: Note: According to Microsoft documentation, FINANC~1 is the tilde substitution convention. Found it! Let's find the original filename of that binary: Nice! Answer: IonicLarge.exe,PalitExplorer.exe Documented artifact: Image="C:\\Users\\Finance01\\AppData\\Local\\Temp\\*.exe" | table Image | dedup Image

### 4. Question 3 - Another suspicious binary running from the same folder was executed on the workstation. What was the name of the binary? What is listed as its orig

Filter query: Note: According to Microsoft documentation, FINANC~1 is the tilde substitution convention. Found it! Let's find the original filename of that binary: Nice! Answer: IonicLarge.exe,PalitExplorer.exe Documented artifact: Image="C:\\Users\\Finance01\\AppData\\Local\\Temp\\IonicLarge.exe" | table OriginalFileName | dedup OriginalFileName

### 5. Question 4 - The binary from the previous question made two outbound connections to a malicious IP address. What was the IP address? Enter the answer in a defan

Filter query: The 2[.]56[.]59[.]42 looks sussy. Answer: 2[.]56[.]59[.]42 Documented artifact: Image="C:\\Users\\Finance01\\AppData\\Local\\Temp\\IonicLarge.exe" | table DestinationIp | dedup DestinationIp

### 6. Question 5 - The same binary made some change to a registry key. What was the key path?

Filter query: Answer: HKLM\SOFTWARE\Policies\Microsoft\Windows Defender Documented artifact: Image="C:\\Users\\Finance01\\AppData\\Local\\Temp\\IonicLarge.exe" EventType="SetValue" | table TargetObject | dedup TargetObject

### 7. Question 6 - Some processes were killed and the associated binaries were deleted. What were the names of the two binaries? (format: file.xyz,file.xyz)

Filter query: Answer: WvmIOrcfsuILdX6SNwIRmGOJ.exe,phcIAmLJMAIMSa9j9MpgJo1m.exe

**Expected:** taskkill | table ParentCommandLine | dedup ParentCommandLine

### 8. Question 7 - The attacker ran several commands within a PowerShell session to change the behaviour of Windows Defender. What was the last command executed in th

Filter query: Answer: powershell WMIC /NAMESPACE:\\root\Microsoft\Windows\Defender PATH MSFT_MpPreference call Add ThreatIDDefaultAction_Ids=2147737394 ThreatIDDefaultAction_Actions=6 Force=True

**Expected:** powershell | table CommandLine,UtcTime | dedup CommandLine

### 9. Question 9 - Another malicious binary was executed on the infected workstation from another AppData location. What was the full path to the binary?

Filter query: Answer: C:\Users\Finance01\AppData\Roaming\EasyCalc\EasyCalc.exe Documented artifact: Image="C:\\Users\\*\\AppData\\*.exe" | table Image | dedup Image

### 10. Question 10 - What were the DLLs that were loaded from the binary from the previous question? Enter the answers in alphabetical order. (format: file1.dll,file2.

Answer: ffmpeg.dll,nw.dll,nw_elf.dll Documented artifact: Image="C:\\Users\\Finance01\\AppData\\Roaming\\EasyCalc\\EasyCalc.exe" ImageLoaded="*.dll" | table ImageLoaded | dedup ImageLoaded

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

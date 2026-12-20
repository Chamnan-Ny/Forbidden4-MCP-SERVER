# New Hire Old Artifacts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A0BDF8734D4DFEDC`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/New-Hire-Old-Artifacts/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/New-Hire-Old-Artifacts/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Welcome to my another writeup! In this TryHackMe New Hire Old Artifacts room, you'll learn: Investigate attack via Splunk and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this TryHackMe New Hire Old Artifacts room, you'll learn: Investigate attack via Splunk and more! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for New Hire Old Artifacts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Question 1 - A Web Browser Password Viewer executed on the infected machine. What is the name of the binary? Enter the full path.
- Question 2 - What is listed as the company name?
- Question 3 - Another suspicious binary running from the same folder was executed on the workstation. What was the name of the binary? What is listed as its original filename? (form
- Question 3 - Another suspicious binary running from the same folder was executed on the workstation. What was the name of the binary? What is listed as its original filename? (form

## Tools

file

## Phases

### analysis: Question 1 - A Web Browser Password Viewer executed on the infected machine. What is the name of the binary? Enter the full path.

We can go to the http://MACHINE_IP:8000 to use Splunk: Then click "Search & Reporting" to use the search function of Splunk: Now, we can go to the search bar to search everything (*), and search all time events: According to the question, we need to find a binary that infecting the machine. To do so, I'll use a filter query: This will only show table Image, distinct values, and anything value that contains .exe: The C:\Users\FINANC~1\AppData\Local\Temp\11111.exe seems weird. Answer: C:\Users\FIN

Documented artifact:
Image="*.exe" | dedup Image | table Image

**Expected:** show table Image, distinct values, and anything value that contains .

### analysis: Question 2 - What is listed as the company name?

Let's view that event: Hmm... Nothing stands out. Let's search for it's company name: Found it! Answer: NirSoft

Documented artifact:
Image="C:\\Users\\FINANC~1\\AppData\\Local\\Temp\\11111.exe" | table Company | dedup Company

### analysis: Question 3 - Another suspicious binary running from the same folder was executed on the workstation. What was the name of the binary? What is listed as its original filename? (format: file.xyz,file.xyz)

Filter query: Note: According to Microsoft documentation, FINANC~1 is the tilde substitution convention. Found it! Let's find the original filename of that binary: Nice! Answer: IonicLarge.exe,PalitExplorer.exe

Documented artifact:
Image="C:\\Users\\Finance01\\AppData\\Local\\Temp\\*.exe" | table Image | dedup Image

### analysis: Question 3 - Another suspicious binary running from the same folder was executed on the workstation. What was the name of the binary? What is listed as its original filename? (format: file.xyz,file.xyz) (command 2)

Filter query: Note: According to Microsoft documentation, FINANC~1 is the tilde substitution convention. Found it! Let's find the original filename of that binary: Nice! Answer: IonicLarge.exe,PalitExplorer.exe

Documented artifact:
Image="C:\\Users\\Finance01\\AppData\\Local\\Temp\\IonicLarge.exe" | table OriginalFileName | dedup OriginalFileName

### analysis: Question 4 - The binary from the previous question made two outbound connections to a malicious IP address. What was the IP address? Enter the answer in a defang format.

Filter query: The 2[.]56[.]59[.]42 looks sussy. Answer: 2[.]56[.]59[.]42

Documented artifact:
Image="C:\\Users\\Finance01\\AppData\\Local\\Temp\\IonicLarge.exe" | table DestinationIp | dedup DestinationIp

### analysis: Question 5 - The same binary made some change to a registry key. What was the key path?

Filter query: Answer: HKLM\SOFTWARE\Policies\Microsoft\Windows Defender

Documented artifact:
Image="C:\\Users\\Finance01\\AppData\\Local\\Temp\\IonicLarge.exe" EventType="SetValue" | table TargetObject | dedup TargetObject

### analysis: Question 6 - Some processes were killed and the associated binaries were deleted. What were the names of the two binaries? (format: file.xyz,file.xyz)

Filter query: Answer: WvmIOrcfsuILdX6SNwIRmGOJ.exe,phcIAmLJMAIMSa9j9MpgJo1m.exe

**Expected:** taskkill | table ParentCommandLine | dedup ParentCommandLine

### exploitation: Question 7 - The attacker ran several commands within a PowerShell session to change the behaviour of Windows Defender. What was the last command executed in the series of similar commands?

Filter query: Answer: powershell WMIC /NAMESPACE:\\root\Microsoft\Windows\Defender PATH MSFT_MpPreference call Add ThreatIDDefaultAction_Ids=2147737394 ThreatIDDefaultAction_Actions=6 Force=True

**Expected:** powershell | table CommandLine,UtcTime | dedup CommandLine

### analysis: Question 9 - Another malicious binary was executed on the infected workstation from another AppData location. What was the full path to the binary?

Filter query: Answer: C:\Users\Finance01\AppData\Roaming\EasyCalc\EasyCalc.exe

Documented artifact:
Image="C:\\Users\\*\\AppData\\*.exe" | table Image | dedup Image

### analysis: Question 10 - What were the DLLs that were loaded from the binary from the previous question? Enter the answers in alphabetical order. (format: file1.dll,file2.dll,file3.dll)

Answer: ffmpeg.dll,nw.dll,nw_elf.dll

Documented artifact:
Image="C:\\Users\\Finance01\\AppData\\Roaming\\EasyCalc\\EasyCalc.exe" ImageLoaded="*.dll" | table ImageLoaded | dedup ImageLoaded

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/New-Hire-Old-Artifacts/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/New-Hire-Old-Artifacts/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

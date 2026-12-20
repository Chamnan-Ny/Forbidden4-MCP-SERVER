# Unattended

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F37D6A24429836CF`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Unattended.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Unattended.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Use your Windows forensics knowledge to investigate an incident.

## Concept

Use your Windows forensics knowledge to investigate an incident.

## Objective

Reproduce the documented solution for Unattended and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Snooping around
- Can't simply open it
- Sending it outside

## Tools

file, autopsy

## Phases

### analysis: Snooping around

Initial investigations reveal that someone accessed the user's computer during the previously specified timeframe. Whoever this someone is, it is evident they already know what to search for. Hmm. Curious. Answer the questions below What file type was searched for using the search bar in Windows Explorer? Use the RegistryExplorer tool to check the "Windows Explorer Address/Search Bars" task in Windows Forensics 1 room. .pdf* What top-secret keyword was searched for using the search bar in Window

Documented artifact:
Open RegistryExplorer tool then load hive NTUSER.DAT 

Windows Explorer Address/Search Bars:

Another way to identify a user's recent activity is by looking at the paths typed in the Windows Explorer address bar or searches performed using the following registry keys, respectively.

NTUSER.DAT\Software\Microsoft\Windows\CurrentVersion\Explorer\TypedPaths

NTUSER.DAT\Software\Microsoft\Windows\CurrentVersion\Explorer\WordWheelQuery

**Expected:** reveal that someone accessed the user's computer during the previously specified timeframe.

### analysis: Can't simply open it

Not surprisingly, they quickly found what they are looking for in a matter of minutes. Ha! They seem to have hit a snag! They needed something first before they could continue. _Note: When using the Autopsy Tool, you can speed up the load times by only selecting "Recent Activity" when configuring the Ingest settings._ Answer the questions below What is the name of the downloaded file to the Downloads folder? Use the Autopsy tool to view the "Web Downloads" artifacts. 7z2201-x64.exe* When was the

**Expected:** using Autopsy tool

select data source type : logical files

### analysis: Sending it outside

Uh oh. They've hit the jackpot and are now preparing to exfiltrate data outside the network. There is no way to do it via USB. So what's their other option? Answer the questions below A text file was created in the Desktop folder. How many times was this file opened? 2* When was the text file from the previous question last modified? (MM/DD/YYYY HH:MM) 11/19/2022 12:12* The contents of the file were exfiltrated to pastebin.com. What is the generated URL of the exfiltrated data? https://pastebin.

Documented artifact:
c:\tools>JLECmd.exe -h
Description:
  JLECmd version {target_ip}

  Author: Eric Zimmerman (saericzimmerman@gmail.com)
  https://github.com/EricZimmerman/JLECmd

  Examples: JLECmd.exe -f "C:\Temp\f01b4d95cf55d32a.customDestinations-ms" --mp
          JLECmd.exe -f "C:\Temp\f01b4d95cf55d32a.automaticDestinations-ms" --json "D:\jsonOutput" --jsonpretty
          JLECmd.exe -d "C:\CustomDestinations" --csv "c:\temp" --html "c:\temp" -q
          JLECmd.exe -d "C:\Users\e\AppData\Roaming\Microsoft\Windows\Recent" --dt "ddd yyyy MM dd HH:mm:ss.fff"

          Short options (single letter) are prefixed with a single dash. Long commands are prefixed with two dashes

Usage:
  JLECmd [options]

Options:
  -f              File to process. Either this or -d is required
  -d              Directory to recursively process. Either this or -f is required

c:\tools>JLECmd.exe -d C:\Users\THM-RFedora\Desktop\kape-results\C\Users\THM-RFedora
JLECmd version {target_ip}

Author: Eri

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Unattended.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Unattended.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

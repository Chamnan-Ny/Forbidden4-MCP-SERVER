# Microsoft Windows Hardening

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-29CF7AAFA54C8409`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Microsoft Windows Hardening.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Microsoft%20Windows%20Hardening.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

The room aims to teach basic concepts required to harden a workstation coupled with knowledge of services/software/applications that may result in hacking a computer or data breach. Learning Objectives Identity & access management. Network management. Application management. Storage & Compute. Importance of updating Windows. Cheat sheet for hardening Windows. Connecting to the Machine We will be using Windows 10 as a development/test machine throughout the room with the following credentials: Machine IP: {target_ip} Username: Harden Password: <REDACTED_SECRET> You can start the virtual machine in split screen view by clicking Start Machine. Alternatively, you can connect with the VM using the above cr

## Concept

Services Windows Services create and manage critical functions such as network connectivity, storage, memory, sound, user credentials, and data backup and runs automatically in the background. These services are managed by the Service Control Manager panel and divided into three categories, i.e. Local, Network & System. Many applications like browsers and anti-virus software can also run their services for a seamless user experience. Type services.msc in the Run window to access Windows services. Windows Registry The Windows registry is a unified container database that stores configurational settings, essential keys and shared preferences for Windows and third-party applications. Usually, o

## Objective

Reproduce the documented solution for Microsoft Windows Hardening and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Network Management
- Network Management (command 2)
- Application Management

## Tools

file

## Phases

### analysis: Network Management

Windows Defender Firewall Windows Defender Firewall is a built-in application that protects computers from malicious attacks and blocks unauthorised traffic through inbound and outbound rules or filters. As an analogy, this is equivalent to “who is coming in and going out of your home”. Malicious actors abuse Windows Firewall by bypassing existing rules. For example, if we have configured the firewall to allow incoming connections, hackers will try to manipulate the functionality by creating a r

Documented artifact:
Administrator - Windows PowerShell

           
user@machine$ Disable-WindowsOptionalFeature -Online -FeatureName SMB1Protocol
Path          :
Online        : True
RestartNeeded : False

### analysis: Network Management (command 2)

Windows Defender Firewall Windows Defender Firewall is a built-in application that protects computers from malicious attacks and blocks unauthorised traffic through inbound and outbound rules or filters. As an analogy, this is equivalent to “who is coming in and going out of your home”. Malicious actors abuse Windows Firewall by bypassing existing rules. For example, if we have configured the firewall to allow incoming connections, hackers will try to manipulate the functionality by creating a r

Documented artifact:
Command Prompt

           
user@machine$ arp -a
Interface: {target_ip} --- 0x5
  Internet Address      Physical Address      Type
  {target_ip}       ff-ff-ff-ff-ff-ff     static
  {target_ip}             01-00-5e-00-00-02     static
  {target_ip}            01-00-5e-00-00-16     static
  {target_ip}           01-00-5e-00-00-fb     static
  {target_ip}           01-00-5e-00-00-fc     static
  {target_ip}       01-00-5e-7f-ff-fa     static

### analysis: Application Management

Trusted Application Store Microsoft Store offers a complete range of applications (games, utilities) and allows downloading non-malicious files through a single click. Malicious actors bind legitimate software with trojans and viruses and upload it on the internet to infect and access the victim's computer. Therefore, downloading applications from the Microsoft Store ensures that the downloaded software is not malicious. We can access Microsoft Application Store by typing ms-windows-store in the

Documented artifact:
Command Prompt - Administrator

           
harden@tryhackme$ office.bat (Work in Progress)
Microsoft Office Hardened Successfully.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Microsoft Windows Hardening.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Microsoft%20Windows%20Hardening.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

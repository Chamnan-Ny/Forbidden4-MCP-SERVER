# OBJECTIVE 13 - KQL Kraken Hunt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-25E52F8583A4083A`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2023
> Original path: OBJECTIVE 13 - KQL Kraken Hunt .md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2013%20-%20KQL%20Kraken%20Hunt%20.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** SANS Holiday Hack Challenge 2023
**Difficulty:** 

## Description

_Completed by 6.33% of challenge participants_

## Concept

_Completed by 6.33% of challenge participants_

## Objective

_Completed by 6.33% of challenge participants_

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ONBOARDING:
- CASE 1:
- CASE 2:
- CASE 3:

## Tools

file, cyberchef

## Phases

### analysis: ONBOARDING:

We are instructed to create a free Kusto Cluster and undergo a quick on-boarding trial by determining the number of Craftperson Elfs that are working from Laptops. We can get this answer by running the following query: Having successfully completed the onboarding session, we are entrusted with our first Case.

Documented artifact:
Employees
| where role =~ "Craftsperson Elf"
| where hostname has "LAPTOP"
| distinct hostname
| count

### analysis: CASE 1:

To complete this case, we need to determine three things: What is the email address of the employee who received the phishing email? What is the email address that was used to send this spear phishing email? What was the subject line used in the spear phishing email? Since we know that the phishing email contained the URL http://madelvesnorthpole.org/published/search/MonthlyInvoiceForReindeerFood.docx we can use this to filter for emails in the Email table and determine the recipient, sender and

Documented artifact:
Email
| where link has "http://madelvesnorthpole.org/published/search/MonthlyInvoiceForReindeerFood.docx"
| distinct recipient, sender, subject, link

### analysis: CASE 2:

Now on to the second case. For this case we are tasked with answering the following questions: What is the role of our victim in the organization? What is the hostname of the victim’s machine? What is the source IP linked to the victim? Just like the previous case, we can answer all three questions in a single, simple query to the Employees table filtering by the email address obtained in CASE 1.

Documented artifact:
Employees
| where email_addr =~ "alabaster_snowball@santaworkshopgeeseislands.org"
| distinct role, hostname, ip_addr

### analysis: CASE 3:

For our 3rd case we need to determine the following: What time did Alabaster click on the malicious link? What file is dropped to Alabaster’s machine shortly after he downloads the malicious file? To get our answer to the first question we can filter out the OutboundEvents table by the URL for the malicious link. Once we have the timestamp we can then look into the FileCreationEvents table and filter out a couple of minutes after the timestamp we just obtained – since we expect the file to be cr

Documented artifact:
OutboundNetworkEvents
|where url has "http://madelvesnorthpole.org/published/search/MonthlyInvoiceForReindeerFood.docx"
| distinct timestamp

### analysis: CASE 3: (command 2)

For our 3rd case we need to determine the following: What time did Alabaster click on the malicious link? What file is dropped to Alabaster’s machine shortly after he downloads the malicious file? To get our answer to the first question we can filter out the OutboundEvents table by the URL for the malicious link. Once we have the timestamp we can then look into the FileCreationEvents table and filter out a couple of minutes after the timestamp we just obtained – since we expect the file to be cr

Documented artifact:
FileCreationEvents
| where hostname == "Y1US-DESKTOP"
| where timestamp between (datetime(2023-12-02 10:12)..datetime(2023-12-02 10:15))
| distinct filename

### analysis: CASE 4:

We’re now starting to build a clear picture of what happened. Alabaster Snowball received an email claiming to be an invoice for reindeer food. He unwittingly downloaded the attached .docx file and opened it. The .docx file must have had some built in Macros that instructed it to download a program called giftwrap.exe to alabaster’s machine. In this 4th Case we are asked to determine what happened after this: The attacker created a reverse tunnel connection with the compromised machine. What IP

Documented artifact:
ProcessEvents
| where hostname == "Y1US-DESKTOP"
| where timestamp between (datetime(2023-12-02 10:12)..datetime(2023-12-02 23:59) )
| where process_commandline has "ligolo"
| distinct process_commandline

### analysis: CASE 4: (command 2)

We’re now starting to build a clear picture of what happened. Alabaster Snowball received an email claiming to be an invoice for reindeer food. He unwittingly downloaded the attached .docx file and opened it. The .docx file must have had some built in Macros that instructed it to download a program called giftwrap.exe to alabaster’s machine. In this 4th Case we are asked to determine what happened after this: The attacker created a reverse tunnel connection with the compromised machine. What IP

Documented artifact:
ProcessEvents
| where hostname == "Y1US-DESKTOP"
| where process_commandline has "net share"
|distinct process_commandline, timestamp

### analysis: CASE 4: (command 3)

We’re now starting to build a clear picture of what happened. Alabaster Snowball received an email claiming to be an invoice for reindeer food. He unwittingly downloaded the attached .docx file and opened it. The .docx file must have had some built in Macros that instructed it to download a program called giftwrap.exe to alabaster’s machine. In this 4th Case we are asked to determine what happened after this: The attacker created a reverse tunnel connection with the compromised machine. What IP

Documented artifact:
ProcessEvents
| where hostname == "Y1US-DESKTOP"
| where process_commandline has "net use"
|distinct process_commandline

### analysis: CASE 5:

Now it’s time for us to delve deeper into this case. We are asked to determine the following: When was the attacker’s first base64 encoded PowerShell command executed on Alabaster’s machine? What was the name of the file the attacker copied from the files hare? The attacker has likely exfiltrated data from the file share. What domain name was the data exfiltrated to? To start tackling this case we first need to see what encoded PowerShell commands we can find in the ProcessEvents table. We can f

Documented artifact:
print base64_decode_tostring('SW52b2tlLVdtaU1ldGhvZCAtQ29tcHV0ZXJOYW1lICRTZXJ2ZXIgLUNsYXNzIENDTV9Tb2Z0d2FyZVVwZGF0ZXNNYW5hZ2VyIC1OYW1lIEluc3RhbGxVcGRhdGVzIC0gQXJndW1lbnRMaXN0ICgsICRQZW5kaW5nVXBkYXRlTGlzdCkgLU5hbWVzcGFjZSByb290WyZjY20mXWNsaWVudHNkayB8IE91dC1OdWxs')
> Invoke-WmiMethod -ComputerName $Server -Class CCM_SoftwareUpdatesManager -Name InstallUpdates - ArgumentList (, $PendingUpdateList) -Namespace root[&ccm&]clientsdk | Out-Null

**Expected:** The obfuscation of the second command is a bit craftier by using ASCII references to encode the command.  But we can decode this quite easily by passing the whole thing to a variable in PowerShell and looking at the result and finding the domain the file was exfiltrated to:

### analysis: CASE 5: (command 2)

Now it’s time for us to delve deeper into this case. We are asked to determine the following: When was the attacker’s first base64 encoded PowerShell command executed on Alabaster’s machine? What was the name of the file the attacker copied from the files hare? The attacker has likely exfiltrated data from the file share. What domain name was the data exfiltrated to? To start tackling this case we first need to see what encoded PowerShell commands we can find in the ProcessEvents table. We can f

Documented artifact:
ProcessEvents
| where process_commandline  has "-enc"
| where process_commandline !has "SW52b2tlLVdtaU1ldGhvZCAtQ29tcHV0ZXJOYW1lICRTZXJ2ZXIgLUNsYXNzIENDTV9Tb2Z0d2FyZVVwZGF0ZXNNYW5hZ2VyIC1OYW1lIEluc3RhbGxVcGRhdGVzIC0gQXJndW1lbnRMaXN0ICgsICRQZW5kaW5nVXBkYXRlTGlzdCkgLU5hbWVzcGFjZSByb290WyZjY20mXWNsaWVudHNkayB8IE91dC1OdWxs"
| distinct timestamp 
| sort by timestamp asc

**Expected:** The obfuscation of the second command is a bit craftier by using ASCII references to encode the command.  But we can decode this quite easily by passing the whole thing to a variable in PowerShell and looking at the result and finding the domain the file was exfiltrated to:

### analysis: CASE 5: (command 3)

Now it’s time for us to delve deeper into this case. We are asked to determine the following: When was the attacker’s first base64 encoded PowerShell command executed on Alabaster’s machine? What was the name of the file the attacker copied from the files hare? The attacker has likely exfiltrated data from the file share. What domain name was the data exfiltrated to? To start tackling this case we first need to see what encoded PowerShell commands we can find in the ProcessEvents table. We can f

```bash
( 'txt.tsiLeciNythguaN\potkseD\:C txt.tsiLeciNythguaN\lacitirCnoissiM\$c\erahselifeloPhtroN\\ metI-ypoC c- exe.llehsrewop' -split '' | %{$_[0]}) -join
```

**Expected:** The obfuscation of the second command is a bit craftier by using ASCII references to encode the command.  But we can decode this quite easily by passing the whole thing to a variable in PowerShell and looking at the result and finding the domain the file was exfiltrated to:

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2023`
- Path: `OBJECTIVE 13 - KQL Kraken Hunt .md`
- Commit: `ca1bcfe001b310f6186a0b959ae05824e829dd6e`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2023/blob/ca1bcfe001b310f6186a0b959ae05824e829dd6e/OBJECTIVE%2013%20-%20KQL%20Kraken%20Hunt%20.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# The O365 Intrusion — Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6AAC5E0E8C5D4C9B`
> Repository: Telieou-source/Try_Hack_Me_Writeups
> Original path: Writeups/TryHackMe - The O365 Intrusion - Writeup.md
> Source: https://github.com/Telieou-source/Try_Hack_Me_Writeups/blob/9748e71cb35742cf066b7972af5ea47bd254e65f/Writeups/TryHackMe%20-%20The%20O365%20Intrusion%20-%20Writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Someone got into Vantage Dynamics' Microsoft 365 tenant and did a thorough job of it. Our role is incident responder, handed a Splunk instance loaded with O365 unified audit logs and asked to reconstruct exactly what happened. The questions walk us through the intrusion in chronological order — which turns out to be a two-account compromise with a BEC play in the middle and a data exfiltration at the end. The first thing to do in any log investigation is orient. Before touching a single question, run this to see what we're working with: Three sourcetypes. The unified audit log (o365:management:activity) is going to carry almost everything — sign-ins, mail access, inbox rules, Teams messages, SharePoint file operations. The message trace (o365:reporting:messagetrace) is a separate pipeline that tracks email delivery, which becomes important later when we need to know whether an email actu

## Concept

Someone got into Vantage Dynamics' Microsoft 365 tenant and did a thorough job of it. Our role is incident responder, handed a Splunk instance loaded with O365 unified audit logs and asked to reconstruct exactly what happened. The questions walk us through the intrusion in chronological order — which turns out to be a two-account compromise with a BEC play in the middle and a data exfiltration at the end. The first thing to do in any log investigation is orient. Before touching a single question, run this to see what we're working with: Three sourcetypes. The unified audit log (o365:management:activity) is going to carry almost everything — sign-ins, mail access, inbox rules, Teams messages, SharePoint file operations. The message trace (o365:reporting:messagetrace) is a separate pipeline that tracks email delivery, which becomes important later when we need to know whether an email actu

## Objective

Reproduce the documented solution for The O365 Intrusion — Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Q1 — What is the first timestamp at which a non-macOS device signed into Marcus Webb's account?
- Q1 — What is the first timestamp at which a non-macOS device signed into Marcus Webb's account? (command 2)
- Q2 — How many emails were accessed during the attacker's initial window?
- Q3 — What subject line does the attacker's inbox rule match on?

## Tools

file, responder

## Phases

### analysis: Q1 — What is the first timestamp at which a non-macOS device signed into Marcus Webb's account?

Answer: 2026-08-27 12:28:31 The question tells us Marcus normally uses macOS — so the attacker is the first session that isn't. Start by pulling all of Webb's sign-in events and looking for the OS field: The OS field isn't a top-level field — it lives inside a DeviceProperties array of name/value pairs nested in the raw JSON. The spath + mvexpand combo unpacks it. What comes back is a clean picture: every login from 08:19 through 09:23 is MacOS from {target_ip}. Then at 12:28, Windows 10 shows

Documented artifact:
index=* sourcetype="o365:management:activity" Operation="UserLoggedIn" 
UserId="marcus.webb@vantagedynamics.onmicrosoft.com"
| spath input=_raw path=DeviceProperties{} output=DeviceProperties
| mvexpand DeviceProperties
| spath input=DeviceProperties path=Name output=PropName
| spath input=DeviceProperties path=Value output=PropValue
| where PropName="OS"
| table _time, PropValue, ClientIP
| sort _time

**Expected:** shows up from 185.

### analysis: Q1 — What is the first timestamp at which a non-macOS device signed into Marcus Webb's account? (command 2)

Answer: 2026-08-27 12:28:31 The question tells us Marcus normally uses macOS — so the attacker is the first session that isn't. Start by pulling all of Webb's sign-in events and looking for the OS field: The OS field isn't a top-level field — it lives inside a DeviceProperties array of name/value pairs nested in the raw JSON. The spath + mvexpand combo unpacks it. What comes back is a clean picture: every login from 08:19 through 09:23 is MacOS from {target_ip}. Then at 12:28, Windows 10 shows

Documented artifact:
| spath input=_raw path=ErrorNumber output=ErrorNumber
| where PropValue="Windows10"
| table _time, ErrorNumber, ClientIP

**Expected:** shows up from 185.

### exploitation: Q2 — How many emails were accessed during the attacker's initial window?

Answer: 22 A competent attacker's first move after getting into a mailbox is reconnaissance — read the inbox, understand who this person is, what they're working on, what's sensitive. We'd expect to see a burst of mail access right after login. The operation to look for is MailItemsAccessed. But there's a subtlety: each event can cover multiple emails in one shot, and the raw event has an OperationCount field that tells you exactly how many items were touched: Four events in the window: That las

Documented artifact:
index=* sourcetype="o365:management:activity" 
UserId="marcus.webb@vantagedynamics.onmicrosoft.com"
Operation="MailItemsAccessed"
| where _time >= strptime("2026-08-27 12:28:31", "%Y-%m-%d %H:%M:%S")
| where _time <= strptime("2026-08-27 12:33:00", "%Y-%m-%d %H:%M:%S")
| spath input=_raw path=OperationCount output=OpCount
| table _time, OpCount, ClientIPAddress
| sort _time

### exploitation: Q3 — What subject line does the attacker's inbox rule match on?

Answer: invoice Less than two minutes after finishing the inbox sweep, the attacker created an inbox rule. That timing is deliberate: they read the emails, spotted a financial thread, and immediately set up a suppression mechanism before doing anything else. The rule is named "update" — innocuous enough to avoid attention — and its parameters tell the whole story: Any email with "invoice" in the subject gets silently deleted. StopProcessingRules: True means no other rule will run after it. The a

Documented artifact:
index=* sourcetype="o365:management:activity" 
UserId="marcus.webb@vantagedynamics.onmicrosoft.com"
Operation="New-InboxRule"
| table _time, _raw

**Expected:** {"Name": "SubjectContainsWords", "Value": "invoice"},
{"Name": "DeleteMessage",        "Value": "True"},
{"Name": "StopProcessingRules",  "Value": "True"}

### analysis: Q4 — How much time elapsed between the inbox rule being created and a matching reply arriving?

Answer: 10 minutes 59 seconds The rule was created at 12:30:10. Now we need to find whether an invoice-related email actually arrived in the window — and for that, we pivot to the message trace, because o365:management:activity logs mail access but not always delivery: At 12:41:09, an email with subject "RE: Meridian invoice batch - please confirm" arrived from finance-team@vantagedynamics.onmicrosoft.com — status: Delivered. Delivered to the server, that is. The inbox rule would have deleted it

Documented artifact:
index=* sourcetype="o365:reporting:messagetrace"
| where _time > strptime("2026-08-27 12:30:10", "%Y-%m-%d %H:%M:%S")
| search RecipientAddress="marcus.webb@vantagedynamics.onmicrosoft.com"
| table _time, Subject, SenderAddress, Status

### analysis: Q5 — What file did the Teams link reference?

Answer: Meridian_Invoice_Batch_Aug2026.pdf With the BEC play complete on Marcus Webb's account, the attacker pivoted. At 13:03:38 — about 22 minutes after the invoice reply was intercepted — they sent a Teams message to David Chen using Marcus Webb's account: The MessageFiles array in the raw event contained a SharePoint URL pointing to Meridian_Invoice_Batch_Aug2026.pdf. This was the lure — a file with a name that would read as completely normal to a finance or operations contact. "Marcus" was

Documented artifact:
index=* sourcetype="o365:management:activity" 
UserId="marcus.webb@vantagedynamics.onmicrosoft.com"
Operation="MessageCreatedHasLink"
| table _time, _raw

**Expected:** showed a suspicious login 23 minutes later.

### analysis: Q6 — What OS was used in the suspicious sign-in to David Chen's account?

Answer: Linux Same query structure as Q1, different user: David Chen's entire morning was MacOS from {target_ip} — the same IP as Marcus Webb's legitimate sessions, suggesting a corporate proxy or split-tunnel VPN. Then at 13:27, Linux appeared from a new IP. The attacker's tooling changed between the two accounts — Windows 10 browser for Webb, Linux for Chen. Possibly different operator infrastructure, possibly a second stage tool.

Documented artifact:
index=* sourcetype="o365:management:activity" Operation="UserLoggedIn"
UserId="david.chen@vantagedynamics.onmicrosoft.com"
| spath input=_raw path=DeviceProperties{} output=DeviceProperties
| mvexpand DeviceProperties
| spath input=DeviceProperties path=Name output=PropName
| spath input=DeviceProperties path=Value output=PropValue
| where PropName="OS"
| table _time, PropValue, ClientIP
| sort _time

### exploitation: Q9 — The file the attacker downloaded was legitimately modified earlier that day. At what time?

Answer: 2026-08-27 08:27:03 After logging in as David Chen, the attacker went straight to the Leadership SharePoint site — a privileged document library that a standard helpdesk user wouldn't have had access to. The navigation was deliberate: they browsed the folder listing, accessed Q4_Board_Financial_Summary.xlsx, and downloaded it at 13:28:31. To find the legitimate modification time: David Chen had modified that file at 08:27:03 — five hours before the attacker downloaded it. Legitimate busi

Documented artifact:
index=* sourcetype="o365:management:activity" 
Operation="FileModified"
SourceFileName="Q4_Board_Financial_Summary.xlsx"
| where _time < strptime("2026-08-27 13:27:04", "%Y-%m-%d %H:%M:%S")
| table _time, UserId, SourceFileName

### analysis: Q10 — What file stored on the Leadership site had a sensitivity label applied prior to the incident?

Answer: Q4_Board_Financial_Summary.xlsx At 08:27:41 — 38 seconds after modifying it — David Chen applied a sensitivity label to the same file. The organization's data governance had flagged this document as sensitive. The attacker downloaded it anyway, either because they already knew the label existed, or because they were sweeping everything in the Leadership library regardless. Either way, the sensitivity label did nothing to stop the exfiltration — it only helps us identify what was taken as

Documented artifact:
index=* sourcetype="o365:management:activity" 
Operation IN ("FileSensitivityLabelApplied", "SensitivityLabelApplied", "SensitivityLabelUpdated")
| table _time, UserId, SourceFileName, ObjectId

### exploitation: Q11 — What file did the attacker create an external sharing link for?

Answer: Vendor_Onboarding_Notes.docx The financial summary was the primary target, but the attacker didn't stop there. After downloading it, they created an external sharing link for a second document: At 14:52, Vendor_Onboarding_Notes.docx was shared to an external guest. The file appears in the logs with a double extension — Vendor_Onboarding_Notes.docx.docx — which is an artifact of how this particular SharePoint environment names things, not attacker manipulation.

Documented artifact:
index=* sourcetype="o365:management:activity"
Operation IN ("SharingInvitationCreated", "SharingSet", "AnonymousLinkUpdated", "SharingLinkUpdated")
| where _time > strptime("2026-08-27 12:28:31", "%Y-%m-%d %H:%M:%S")
| table _time, UserId, Operation, SourceFileName, TargetUserOrGroupName

### analysis: Q12 — What external email address was granted access?

Answer: d.reynolds88@protonmail.com From the same query. The TargetUserOrGroupName field shows the O365 external guest representation: That resolves to d.reynolds88@protonmail.com — ProtonMail, end-to-end encrypted, anonymous by default. This is the attacker's exfiltration address. SharePoint's sharing mechanism does the delivery work for them: instead of uploading the file somewhere, they just grant their own external address read access and let Microsoft's infrastructure handle the transfer.

**Expected:** d.reynolds88_protonmail.com#ext#@vantagedynamics.onmicrosoft.com

### analysis: Q13 — What is the subject line of the notification sent to the external address?

Answer: David Chen shared "Vendor_Onboarding_Notes.docx" with you At 14:52:44 — the exact second the sharing invitation was created — no-reply@sharepointonline.com sent the notification. Microsoft's own infrastructure delivered a ready-to-click access link to the attacker's inbox. From d.reynolds88@protonmail.com's perspective, they received a standard SharePoint share notification indistinguishable from a legitimate one.

Documented artifact:
index=* sourcetype="o365:reporting:messagetrace"
| search RecipientAddress="*reynolds*" OR RecipientAddress="*protonmail*"
| table _time, Subject, SenderAddress, RecipientAddress

## Source

- Repository: `Telieou-source/Try_Hack_Me_Writeups`
- Path: `Writeups/TryHackMe - The O365 Intrusion - Writeup.md`
- Commit: `9748e71cb35742cf066b7972af5ea47bd254e65f`
- URL: https://github.com/Telieou-source/Try_Hack_Me_Writeups/blob/9748e71cb35742cf066b7972af5ea47bd254e65f/Writeups/TryHackMe%20-%20The%20O365%20Intrusion%20-%20Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

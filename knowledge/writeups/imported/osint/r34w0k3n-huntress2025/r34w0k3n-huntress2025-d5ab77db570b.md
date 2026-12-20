# 01 Follow the Money

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4E62AC9221AB251`
> Repository: r34w0k3n/huntress2025
> Original path: Challenges/Day 21/01 - Follow the Money.md
> Source: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2021/01%20-%20Follow%20the%20Money.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** Huntress 2025
**Difficulty:** 

## Description

Category: OSINT Author: Brady The challenge ZIP contained a series of email files: email 1 - FTM.eml email 2 - FTM.eml email 3 - FTM.eml email 4 - FTM.eml email 5 - FTM.eml The first email contained a link to https://evergatetitle.netlify.app/ and read: The fifth email contained a link to https://evergatetltle.netlify.app/ and read: The lowercase i in the first link had been swapped for a lowercase l in the second. Unlike on the legitimate site, when you used the Transfer Closing Funds feature on the fake site, you would see the following popup: There wasn't much at all on https://n0trustx-blog.netlify.app/ besides a link to a GitHub which contained a repository named Spectre, which held the HTML page for something called the Spectre Exfil Tool. Contained within the HTML was this: Flag: <REDACTED_FLAG> Files: email 1 - FTM.eml email 2 - FTM.eml email 3 - FTM.eml em

## Concept

Category: OSINT Author: Brady The challenge ZIP contained a series of email files: email 1 - FTM.eml email 2 - FTM.eml email 3 - FTM.eml email 4 - FTM.eml email 5 - FTM.eml The first email contained a link to https://evergatetitle.netlify.app/ and read: The fifth email contained a link to https://evergatetltle.netlify.app/ and read: The lowercase i in the first link had been swapped for a lowercase l in the second. Unlike on the legitimate site, when you used the Transfer Closing Funds feature on the fake site, you would see the following popup: There wasn't much at all on https://n0trustx-blog.netlify.app/ besides a link to a GitHub which contained a repository named Spectre, which held the HTML page for something called the Spectre Exfil Tool. Contained within the HTML was this: Flag: <REDACTED_FLAG> Files: email 1 - FTM.eml email 2 - FTM.eml email 3 - FTM.eml em

## Objective

Reproduce the documented solution for 01 Follow the Money and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Hey Evelyn! 

We at Evergate Title are excited to kick off our new partnership with Harbor Line Bank. We look forward to facilitating seamless title and escrow services for your clients.

To make our collaboration as efficient as possible, please note that all funds transfers and disbursement requests related to our joint escrow transactions can be easily initiated directly through the [Evergate Title partner portal] on our website. This streamlined digital process ensures faster, more secure handling of closing funds.

In the meantime, please don't hesitate to reach out to us if you require immediate assistance, a guided walkthrough of the transfer process, or need to schedule a brief training session for your team.

We are committed to making this transition smooth and successful.

Best regards,
Justin Case

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Good Day Evelyn, 

I see you sent over the payment. Unfortunately it didnt go through. Kindly give it another try. Please continue to use the link in my signature.

Thank you very much,
Justin Case

[Evergate Title Transfer]

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
echo aHR0cHM6Ly9uMHRydXN0eC1ibG9nLm5ldGxpZnkuYXBwLw== | base64 -d
https://n0trustx-blog.netlify.app/
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
...

	

ZmxhZ3trbDF6a2xqaTJkeWNxZWRqNmVmNnltbHJzZjE4MGQwZn0=
Close
...

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
echo ZmxhZ3trbDF6a2xqaTJkeWNxZWRqNmVmNnltbHJzZjE4MGQwZn0= | base64 -d
<REDACTED_FLAG>
```

## Source

- Repository: `r34w0k3n/huntress2025`
- Path: `Challenges/Day 21/01 - Follow the Money.md`
- Commit: `e8395f3ac8eff608ab82671ec61d68ab1e0e9867`
- URL: https://github.com/r34w0k3n/huntress2025/blob/e8395f3ac8eff608ab82671ec61d68ab1e0e9867/Challenges/Day%2021/01%20-%20Follow%20the%20Money.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

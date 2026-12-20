# Objective 6 - Splunk

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2331512A17791961`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2019
> Original path: OBJECTIVE 06 - Splunk.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2019/blob/7188fcab17504fa1804109801817989afc90a542/OBJECTIVE%2006%20-%20Splunk.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** SANS Holiday Hack Challenge 2019
**Difficulty:** 

## Description

1. What is the short host name of Professor Banas’ computer? Just read through the chat with #ELFU SOC: ANS: sweetums

## Concept

1. What is the short host name of Professor Banas’ computer? Just read through the chat with #ELFU SOC: ANS: sweetums

## Objective

Reproduce the documented solution for Objective 6 - Splunk and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
index=main sourcetype=stoq | table _time results{}.workers.smtp.to results{}.workers.smtp.from  results{}.workers.smtp.subject results{}.workers.smtp.body | sort - _time "Holiday Cheer Assignment Submission"

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
index=main sourcetype=stoq | table _time results{}.workers.smtp.to results{}.workers.smtp.from  results{}.workers.smtp.subject results{}.workers.smtp.body | sort - _time "Holiday Cheer Assignment Submission" password

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
index=main sourcetype=stoq  "results{}.workers.smtp.from"="bradly buttercups " | eval results = spath(_raw, "results{}") | mvexpand results | eval path=spath(results, "archivers.filedir.path"), filename=spath(results, "payload_meta.extra_data.filename"), fullpath=path."/".filename
| search fullpath!="" | table filename,fullpath

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2019`
- Path: `OBJECTIVE 06 - Splunk.md`
- Commit: `7188fcab17504fa1804109801817989afc90a542`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2019/blob/7188fcab17504fa1804109801817989afc90a542/OBJECTIVE%2006%20-%20Splunk.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

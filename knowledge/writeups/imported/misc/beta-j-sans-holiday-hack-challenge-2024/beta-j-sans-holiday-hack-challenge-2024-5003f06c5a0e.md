# OBJECTIVE 14 - Elf Stack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4097A51FDF7AE0C`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2024
> Original path: OBJECTIVE 14 - Elf Stack.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2024/blob/f597f985f0012ae5d816272109df2042072a0b1c/OBJECTIVE%2014%20-%20Elf%20Stack.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2024
**Difficulty:** 

## Description

Difficulty: ❄️❄️❄️❄️❄️ Direct Link

## Concept

Difficulty: ❄️❄️❄️❄️❄️ Direct Link

## Objective

Difficulty: ❄️❄️❄️❄️❄️ Direct Link

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 🥇 GOLD MEDAL
- 🥇 GOLD MEDAL (command 2)
- 🥇 GOLD MEDAL (command 3)

## Tools

file

## Phases

### analysis: 🥇 GOLD MEDAL

Question 1: _What is the event.EventID number for Sysmon event logs relating to process creation?_ A quick Google Search tells us the answer is 1. Question 2: _How many unique values are there for the 'event_source' field in all of the logs?_ We already answered this in Q1 of Easy Mode, it’s 5. Question 3: _What is the event_source name that contains the email logs?_ We already answered this in Q6 of Easy Mode, it’s SnowGlowMailPxy. Question 4: _The North Pole network was compromised recently th

Documented artifact:
event_source : “SnowFlowMailPxy” and ((NOT event.ReceivedIP1 : 172.24.25.*) or (NOT event.ReceivedIP2 : 172.24.25.*))

### analysis: 🥇 GOLD MEDAL (command 2)

Question 1: _What is the event.EventID number for Sysmon event logs relating to process creation?_ A quick Google Search tells us the answer is 1. Question 2: _How many unique values are there for the 'event_source' field in all of the logs?_ We already answered this in Q1 of Easy Mode, it’s 5. Question 3: _What is the event_source name that contains the email logs?_ We already answered this in Q6 of Easy Mode, it’s SnowGlowMailPxy. Question 4: _The North Pole network was compromised recently th

Documented artifact:
event_source : “WindowsEvent” and event.ProcessName : *howtosavexmas* and event.ProcessID : (NOT 4)

### analysis: 🥇 GOLD MEDAL (command 3)

Question 1: _What is the event.EventID number for Sysmon event logs relating to process creation?_ A quick Google Search tells us the answer is 1. Question 2: _How many unique values are there for the 'event_source' field in all of the logs?_ We already answered this in Q1 of Easy Mode, it’s 5. Question 3: _What is the event_source name that contains the email logs?_ We already answered this in Q6 of Easy Mode, it’s SnowGlowMailPxy. Question 4: _The North Pole network was compromised recently th

Documented artifact:
event_source : “WindowsEvent” and event.ProcessID : 10014 and event.DestinationPort : * and event.DestinationIp : (NOT 172.24.25.*)

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2024`
- Path: `OBJECTIVE 14 - Elf Stack.md`
- Commit: `f597f985f0012ae5d816272109df2042072a0b1c`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2024/blob/f597f985f0012ae5d816272109df2042072a0b1c/OBJECTIVE%2014%20-%20Elf%20Stack.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

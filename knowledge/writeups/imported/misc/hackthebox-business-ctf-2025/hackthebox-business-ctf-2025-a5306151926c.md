# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-20AF87CA5BF43562`
> Repository: hackthebox/business-ctf-2025
> Original path: coding/TripleKnock/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/coding/TripleKnock/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Triple Knock ​ 30th April 2025 / Document No. DYY.102.XX ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Easy ​ Classification: Official

## Concept

Triple Knock ​ 30th April 2025 / Document No. DYY.102.XX ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Easy ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic coding skills

## Tools

python

## Phases

### analysis: Solving the challenge

First, we parse the S and N integers in the first line of our data. We will also initialize a dictionary user_times; the keys will be the user_id string, and the value will be a list containing integers representing the timestamps of the failed login attemps. This is the function total_minutes that is used above, calculating the total minutes passed from date 01/01 00:00. Now, everything is set up for us to use a sliding window approach on each user, and determine whether they have three failed

```python
S, N = map(int, input().split(' '))

from collections import defaultdict
user_times = defaultdict(list)
```

**Expected:** output.

### analysis: Solving the challenge (command 2)

First, we parse the S and N integers in the first line of our data. We will also initialize a dictionary user_times; the keys will be the user_id string, and the value will be a list containing integers representing the timestamps of the failed login attemps. This is the function total_minutes that is used above, calculating the total minutes passed from date 01/01 00:00. Now, everything is set up for us to use a sliding window approach on each user, and determine whether they have three failed

```python
for _ in range(S):
  entry = input()
  if "failure" not in entry: continue
  entry = entry.split("[")[0].strip()
  user = entry.split(" ")[0]
  timestamp = " ".join(entry.split(" ")[1:])
  user_times[user].append(total_minutes(timestamp))
```

**Expected:** output.

### analysis: Solving the challenge (command 3)

First, we parse the S and N integers in the first line of our data. We will also initialize a dictionary user_times; the keys will be the user_id string, and the value will be a list containing integers representing the timestamps of the failed login attemps. This is the function total_minutes that is used above, calculating the total minutes passed from date 01/01 00:00. Now, everything is set up for us to use a sliding window approach on each user, and determine whether they have three failed

```python
def total_minutes(ts):
	# Parse day/month and hour:minute
	day_month, time = ts.split()
	day, month = map(int, day_month.split("/"))
	hour, minute = map(int, time.split(":"))
	# Total days since 01/01
	days = ((month-1) * 30) + day - 1  # -1 because 1/1 is day 0
	return (days * 24 * 60) + (hour * 60) + minute
```

**Expected:** output.

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `coding/TripleKnock/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/coding/TripleKnock/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

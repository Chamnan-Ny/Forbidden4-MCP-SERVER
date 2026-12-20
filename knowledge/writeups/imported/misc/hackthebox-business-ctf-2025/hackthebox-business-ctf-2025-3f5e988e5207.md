# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-313085E08A5F150B`
> Repository: hackthebox/business-ctf-2025
> Original path: coding/ThreatIndex/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/coding/ThreatIndex/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Threat Index ​ 30th April 2025 / Document No. DYY.102.XX ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Very Easy ​ Classification: Official

## Concept

Threat Index ​ 30th April 2025 / Document No. DYY.102.XX ​ Prepared By: 131LL ​ Challenge Author(s): 131LL ​ Difficulty: Very Easy ​ Classification: Official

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

We'll use Python3 to implement the solution for this coding problem. First, let's copy over the given keywords and weights into a dictionary, so we can access them easily: Let's read the data stream and store it in a variable called data. We will also initialize a variable ans to 0, which will hold the final threat score. Next up, we will simply iterate over the keys and values of the dictionary, counting the number of times a keyword appears in the data stream, multiplying by the keyword's asso

```python
KEYWORD_WEIGHTS = {
  "scan": 1,
  "response": 2,
  "control": 3,
  "callback": 4,
  "implant": 5,
  "zombie": 6,
  "trigger": 7,
  "infected": 8,
  "compromise": 9,
  "inject": 10,
  "execute": 11,
  "deploy": 12,
  "malware": 13,
  "exploit": 14,
  "payload": 15,
  "backdoor": 16,
  "zeroday": 17,
  "botnet": 18,
}
```

### analysis: Solving the challenge (command 2)

We'll use Python3 to implement the solution for this coding problem. First, let's copy over the given keywords and weights into a dictionary, so we can access them easily: Let's read the data stream and store it in a variable called data. We will also initialize a variable ans to 0, which will hold the final threat score. Next up, we will simply iterate over the keys and values of the dictionary, counting the number of times a keyword appears in the data stream, multiplying by the keyword's asso

```python
data = input()
ans = 0
```

### analysis: Solving the challenge (command 3)

We'll use Python3 to implement the solution for this coding problem. First, let's copy over the given keywords and weights into a dictionary, so we can access them easily: Let's read the data stream and store it in a variable called data. We will also initialize a variable ans to 0, which will hold the final threat score. Next up, we will simply iterate over the keys and values of the dictionary, counting the number of times a keyword appears in the data stream, multiplying by the keyword's asso

```python
for keyword, weight in KEYWORD_WEIGHTS.items():
  keyword_count = data.count(keyword)
  ans += keyword_count * weight

print(ans)
```

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `coding/ThreatIndex/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/coding/ThreatIndex/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

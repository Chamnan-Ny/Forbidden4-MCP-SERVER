# OBJECTIVE 5 - Recover the Cloud Ring

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-956C92A1A634F4CC`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2022
> Original path: OBJECTIVE 5 - Recover the Cloud Ring/OBJECTIVE_5B-Trufflehog_Search.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2022/blob/1eb9a8a538585b40527f5a3646aab6b6a6a3e079/OBJECTIVE%205%20-%20Recover%20the%20Cloud%20Ring/OBJECTIVE_5B-Trufflehog_Search.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** SANS Holiday Hack Challenge 2022
**Difficulty:** 

## Description

Use Trufflehog to find secrets in a Git repo. Work with Jill Underpole in the Cloud Ring for hints. What’s the name of the file that has AWS credentials?

## Concept

Use Trufflehog to find secrets in a Git repo. Work with Jill Underpole in the Cloud Ring for hints. What’s the name of the file that has AWS credentials?

## Objective

Reproduce the documented solution for OBJECTIVE 5 - Recover the Cloud Ring and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :

## Tools

file, git

## Phases

### analysis: PROCEDURE :

First, we use Trufflehog to look through the git repository: The first result it gives us indicates that AWS credentials have been detected in a file called put_policy.py but it’s not in the latest commit. So we can clone the repository using git clone https://haugfactory.com/asnowball/aws_scripts.git and have a look at the contents of put_policy.py with the commit hash we got from Trufflehog by running git show 106d33e1ffd53eea753c1365eafc6588398279b5 inside the aws_scripts folder we just clone

```bash
Found unverified result 🐷🔑❓
Detector Type: AWS
Decoder Type: PLAIN
Raw result: <REDACTED_TOKEN>
Line: 6
Commit: 106d33e1ffd53eea753c1365eafc6588398279b5
File: put_policy.py
Email: asnowball 
Repository: https://haugfactory.com/asnowball/aws_scripts.git
Timestamp: 2022-09-07 07:53:12 -0700 -0700
```

**Expected:** ~$ trufflehog git https://haugfactory.com/asnowball/aws_scripts.git
...
All we need to do know is configure these credentials by running `aws configure` and running `aws sts get-caller-identity`.
 
From the output we can see that our username is `haug` and we can plug this in the next command to get the list of attached user policies:
...
We now know that our policy’s arn is `arn:aws:iam::602123424321:policy/TIER1_READONLY_POLICY`.

We can use this to get the policy assigned to our user by running:
...
Similarly to view the default version of this policy we can use:
...
Now to list inline user policies associated with the username `haug` we use:
...
With this we see that the policy Name is `S3Perms` and we can use this to retrieve haug’s user policy:
...
This discloses the name of a S3 bucket called `smogmachines3`.  We can use this to list objects in this bucket by using:
...
To list the lambda privileges that attached user policy is providing us with, we can use:
...
This shows us a function called `smogmachine_lambda`.  Let’s see whether this is directly accessible through a public URL:
...
And sure enough – the function is directly accessible from ``https://rxgnav37qmvqxtaksslw

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2022`
- Path: `OBJECTIVE 5 - Recover the Cloud Ring/OBJECTIVE_5B-Trufflehog_Search.md`
- Commit: `1eb9a8a538585b40527f5a3646aab6b6a6a3e079`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2022/blob/1eb9a8a538585b40527f5a3646aab6b6a6a3e079/OBJECTIVE%205%20-%20Recover%20the%20Cloud%20Ring/OBJECTIVE_5B-Trufflehog_Search.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

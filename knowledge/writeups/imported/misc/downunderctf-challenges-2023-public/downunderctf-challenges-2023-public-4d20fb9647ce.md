# needle in iam

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F17AEFCD7F405F19`
> Repository: downunderctf/Challenges_2023_Public
> Original path: beginner/needle-in-iam/solve/SOLVE.md
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/beginner/needle-in-iam/solve/SOLVE.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

The user is trying to access the descripition of a single role. Typically you would do this with a DESCRIBE API, and that's exactly what they have tried. Unfortunately, they lack permissions to do this and hence are unable to view the descripition. However, DESCRIBE isn't the only API which returns this information. There is the LIST API which will return details of a range of roles, including their descriptions in a list form. The difference here is that LIST returns less information about each role but shows more, whilst DESCRIBE is very detailed about one particular role. Since the description is in both, for our purposes they can be used interchangably. To speed things up, we can also include a filter for the description so we only get the one relevant result. This is not a security flaw with the cloud provider, but an intentional design choice developers on this platform must be awa

## Concept

The user is trying to access the descripition of a single role. Typically you would do this with a DESCRIBE API, and that's exactly what they have tried. Unfortunately, they lack permissions to do this and hence are unable to view the descripition. However, DESCRIBE isn't the only API which returns this information. There is the LIST API which will return details of a range of roles, including their descriptions in a list form. The difference here is that LIST returns less information about each role but shows more, whilst DESCRIBE is very detailed about one particular role. Since the description is in both, for our purposes they can be used interchangably. To speed things up, we can also include a filter for the description so we only get the one relevant result. This is not a security flaw with the cloud provider, but an intentional design choice developers on this platform must be awa

## Objective

Reproduce the documented solution for needle in iam and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
gcloud iam roles describe ComputeOperator --project=
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
gcloud iam roles list --project= --filter="description:DUCTF"
```

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `beginner/needle-in-iam/solve/SOLVE.md`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/beginner/needle-in-iam/solve/SOLVE.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

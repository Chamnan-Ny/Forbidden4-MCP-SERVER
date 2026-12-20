# kick the bucket

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10DD61F93A60D75F`
> Repository: WheeledCord/DownUnderCTF-2025-Writeup
> Original path: kick_the_bucket/WRITEUP.md
> Source: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/kick_the_bucket/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

kick the bucket =============== so this is a cloud challenge where some admins tried to lock down an s3 bucket but messed up the security logic you get two files: a presigned s3 url for flag.txt the bucket resource policy if you just try to curl the presigned url directly it fails with some permission error about the pipeline user not being authorized basically they're only allowing requests where the user-agent starts with "aws-sdk-go" because that's what terraform uses when it makes aws api calls. kinda makes sense since they want terraform to manage the bucket problem is user-agents are completely controlled by the client so you can just fake one and boom you get the flag. pretty basic mistake really - never trust anything the client sends for security decisions the whole point was that presigned urls inherit the permissions of whoever generated them (the pipeline user in this case),

## Concept

kick the bucket =============== so this is a cloud challenge where some admins tried to lock down an s3 bucket but messed up the security logic you get two files: a presigned s3 url for flag.txt the bucket resource policy if you just try to curl the presigned url directly it fails with some permission error about the pipeline user not being authorized basically they're only allowing requests where the user-agent starts with "aws-sdk-go" because that's what terraform uses when it makes aws api calls. kinda makes sense since they want terraform to manage the bucket problem is user-agents are completely controlled by the client so you can just fake one and boom you get the flag. pretty basic mistake really - never trust anything the client sends for security decisions the whole point was that presigned urls inherit the permissions of whoever generated them (the pipeline user in this case),

## Objective

Reproduce the documented solution for kick the bucket and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

curl

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
"Condition": {
  "StringLike": {
    "aws:UserAgent": "aws-sdk-go*"
  }
}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
curl "$(cat s3_presigned_url.txt)" --user-agent aws-sdk-go-whatever
```

## Source

- Repository: `WheeledCord/DownUnderCTF-2025-Writeup`
- Path: `kick_the_bucket/WRITEUP.md`
- Commit: `0b5d25fadda7a8e17ec3c153c3a66d22c721fab7`
- URL: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/kick_the_bucket/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

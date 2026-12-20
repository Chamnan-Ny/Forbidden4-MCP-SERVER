# TASK 18 - Gnome Tea

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D111EFCA7EFB962`
> Repository: beta-j/SANS-Holiday-Hack-Challenge-2025
> Original path: ACT 3/ACT3 - TASK18 - Gnome Tea.md
> Source: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%203/ACT3%20-%20TASK18%20-%20Gnome%20Tea.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** SANS Holiday Hack Challenge 2025
**Difficulty:** 

## Description

Enter the apartment building near 24-7 and help Thomas infiltrate the GnomeTea social network and discover the secret agent passphrase.

## Concept

Enter the apartment building near 24-7 and help Thomas infiltrate the GnomeTea social network and discover the secret agent passphrase.

## Objective

Enter the apartment building near 24-7 and help Thomas infiltrate the GnomeTea social network and discover the secret agent passphrase.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PROCEDURE :
- PROCEDURE : (command 2)

## Tools

curl, file, dig

## Phases

### analysis: PROCEDURE :

We are presented with a login screen and not much more information. After hours and hours of looking through the code, GToogling and chatting with ChatGPT, I was able to find the following: This part of the code tells us that the Firebase storage bucket used by the app is called holidayhack2025.firebasestorage.app and we can use this simple bit of information to check whether their database is exposed to the internet and dump its contents if it is. We do this by calling curl "https://firebasesto

Documented artifact:
const OP = {
    apiKey: <REDACTED_SECRET>",
    authDomain: "holidayhack2025.firebaseapp.com",
    projectId: "holidayhack2025",
    storageBucket: "holidayhack2025.firebasestorage.app",
    messagingSenderId: "341227752777",
    appId: "1:341227752777:web:7b9017d3d2d83ccf481e98"
}

**Expected:** "stringValue": "😂 I heard Barnaby Briefcase is SO forgetful, he wrote his password on a sticky note and left it at the garden club! It was \"MakeRColdOutside123!\" - like, seriously Barnaby? That's your password? 🤦\u200d♂️"

### analysis: PROCEDURE : (command 2)

We are presented with a login screen and not much more information. After hours and hours of looking through the code, GToogling and chatting with ChatGPT, I was able to find the following: This part of the code tells us that the Firebase storage bucket used by the app is called holidayhack2025.firebasestorage.app and we can use this simple bit of information to check whether their database is exposed to the internet and dump its contents if it is. We do this by calling curl "https://firebasesto

Documented artifact:
└─$ curl "https://firebasestorage.googleapis.com/v0/b/holidayhack2025.firebasestorage.app/o/"

{
  "prefixes": [],
  "items": [
    {
      "name": "gnome-avatars/6J2bowmKiNVbITWmR4XsxjH7i492_profile.png",
      "bucket": "holidayhack2025.firebasestorage.app"
    },
    {
      "name": "gnome-avatars/6nBUHcdxo2fLKSYqYyipr9iCOey2_profile.png",
      "bucket": "holidayhack2025.firebasestorage.app"
...
...
...

**Expected:** "stringValue": "😂 I heard Barnaby Briefcase is SO forgetful, he wrote his password on a sticky note and left it at the garden club! It was \"MakeRColdOutside123!\" - like, seriously Barnaby? That's your password? 🤦\u200d♂️"

## Source

- Repository: `beta-j/SANS-Holiday-Hack-Challenge-2025`
- Path: `ACT 3/ACT3 - TASK18 - Gnome Tea.md`
- Commit: `ae52c4eae2f1b890bdcd4006494744d391f3b5fe`
- URL: https://github.com/beta-j/SANS-Holiday-Hack-Challenge-2025/blob/ae52c4eae2f1b890bdcd4006494744d391f3b5fe/ACT%203/ACT3%20-%20TASK18%20-%20Gnome%20Tea.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# 9447 CTF 2014: bashful

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-34D2987A8A786BA3`
> Repository: ctfs/write-ups-2014
> Original path: 9447-ctf-2014/bashful/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/9447-ctf-2014/bashful/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 9447 CTF 2014
**Difficulty:** 

## Description

Note: This challenge is an easier version of the _tumorous_ challenge. The page at contains: 13/2/2004: I learned how to html, yay! 12/4/2004: I learned how to use git, yay! 13/4/2004: Hidden my 'repository' so people can't access it. I have a feeling I will need to protect something soon. 08/9/2004: Forged a token from the whispering iron. It is very dear to me, I should protect it. 10/9/2004: I put my token in a text file to protect it from alien mind readers from planet Zblaargh. 10/9/2004: I can't forget my token. What do I do? I should also pack so I'm ready to leave soon. 11/9/2004: I panicked and deleted the token. It is the work of evil doers. 12/9/2004: My token is lost. My life has

## Concept

Note: This challenge is an easier version of the _tumorous_ challenge. The page at contains: 13/2/2004: I learned how to html, yay! 12/4/2004: I learned how to use git, yay! 13/4/2004: Hidden my 'repository' so people can't access it. I have a feeling I will need to protect something soon. 08/9/2004: Forged a token from the whispering iron. It is very dear to me, I should protect it. 10/9/2004: I put my token in a text file to protect it from alien mind readers from planet Zblaargh. 10/9/2004: I can't forget my token. What do I do? I should also pack so I'm ready to leave soon. 11/9/2004: I panicked and deleted the token. It is the work of evil doers. 12/9/2004: My token is lost. My life has

## Objective

Reproduce the documented solution for 9447 CTF 2014: bashful and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Alternate solution

## Tools

wget, file, john, git

## Phases

### analysis: Write-up

Note: This challenge is an easier version of the _tumorous_ challenge. The page at contains: 13/2/2004: I learned how to html, yay! 12/4/2004: I learned how to use git, yay! 13/4/2004: Hidden my 'repository' so people can't access it. I have a feeling I will need to protect something soon. 08/9/2004: Forged a token from the whispering iron. It is very dear to me, I should protect it. 10/9/2004: I put my token in a text file to protect it from alien mind readers from planet Zblaargh. 10/9/2004: I

```bash
wget -r -nH -e html_extension=Off --reject '*.html*' 'http://bashful.9447.plumbing/.git/'
```

### analysis: Write-up (command 2)

Note: This challenge is an easier version of the _tumorous_ challenge. The page at contains: 13/2/2004: I learned how to html, yay! 12/4/2004: I learned how to use git, yay! 13/4/2004: Hidden my 'repository' so people can't access it. I have a feeling I will need to protect something soon. 08/9/2004: Forged a token from the whispering iron. It is very dear to me, I should protect it. 10/9/2004: I put my token in a text file to protect it from alien mind readers from planet Zblaargh. 10/9/2004: I

```bash
git checkout -f

ls
index.html token

cat token
<REDACTED_FLAG>
```

### exploitation: Alternate solution

.git/logs/HEAD contains: 0000000000000000000000000000000000000000 3c4992205aba2077cbf87fc7cde900fabecd1140 root 1412673432 +0000commit (initial): Hurr durr 3c4992205aba2077cbf87fc7cde900fabecd1140 ec972f9af79a09129021a30e7f08099aa2b8a81d John Doe 1412673456 +0000 commit (amend): Hurr durr ec972f9af79a09129021a30e7f08099aa2b8a81d 0b4d6fe0adf809c4e7b7a0d47132600b68f79fda root 1417230572 +0000commit: My precious flag now exists So, someone committed the flag, but they’ve probably deleted it in a la

**Expected:** I banish thee, evil mind readers from planet Zblaargh.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `9447-ctf-2014/bashful/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/9447-ctf-2014/bashful/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

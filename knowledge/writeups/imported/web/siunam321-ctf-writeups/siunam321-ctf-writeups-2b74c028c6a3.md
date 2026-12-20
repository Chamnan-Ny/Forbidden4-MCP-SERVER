# GET Me

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A03A2D5E610AD2D3`
> Repository: siunam321/CTF-Writeups
> Original path: KnightCTF-2023/Web-API/GET-Me/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/KnightCTF-2023/Web-API/GET-Me/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** KnightCTF 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆ Challenge static score: 25

## Concept

Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆ Challenge static score: 25

## Objective

Reproduce the documented solution for GET Me and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

curl

## Phases

### flag_recovery: Find the flag

In the challenge's description, we can interact with the API via http://{target_ip}:9009/: Hmm... You can't GET it. So, it's clear that it's referring to HTTP method GET. Maybe we can provide a GET parameter? Nope. How about a POST request? I guess it's not allow POST request? Or it needs a POST request with parameter url? It is! At the first glance, I though that URL is a rabbit hole. However, when I finished the registration process, I found the flag in /user/security: We found the flag! Flag:

**Expected:** ┌[root♥siunam]-(~/ctf/KnightCTF-2023/Web/GET-Me)-[2023.01.21|14:16:07(HKT)]
└> curl http://{target_ip}:9009/    
{"success":false,"message":"Sorry ! You can't GET it :P"}
...
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Web/GET-Me)-[2023.01.21|14:18:27(HKT)]
└> curl 'http://{target_ip}:9009/index.php?success=true'
{"success":false,"message":"Sorry ! You can't GET it :P"}
...
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Web/GET-Me)-[2023.01.21|14:23:08(HKT)]
└> curl 'http://{target_ip}:9009/index.php' -X POST -d "success=true" 
{"success":false,"message":"You should send me a url !"}
...
┌[root♥siunam]-(~/ctf/KnightCTF-2023/Web/GET-Me)-[2023.01.21|14:30:51(HKT)]
└> curl 'http://{target_ip}:9009/index.php' -X POST -d "url=test"    
{"success":false,"message":"Looking for flag ? Visit https:\/\/hackenproof.com\/user\/security"}

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `KnightCTF-2023/Web-API/GET-Me/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/KnightCTF-2023/Web-API/GET-Me/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

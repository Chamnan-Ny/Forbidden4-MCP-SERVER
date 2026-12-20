# textual

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BC313D889ACA2429`
> Repository: siunam321/CTF-Writeups
> Original path: BuckeyeCTF-2022/Web/textual/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Web/textual/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** BuckeyeCTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆ I made a LaTeX to HTML converter. Why? Because I believe in more than WYSIWYG. Don't worry though, it's totally safe! https://textual.chall.pwnoh.io Author: v0rtex Difficulty: Beginner

## Concept

Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆ I made a LaTeX to HTML converter. Why? Because I believe in more than WYSIWYG. Don't worry though, it's totally safe! https://textual.chall.pwnoh.io Author: v0rtex Difficulty: Beginner

## Objective

Reproduce the documented solution for textual and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

file, docker

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: flag.tex: Looks like we need to cat this file to get the flag. Home page: Hmm... LaTeX to HTML. Let's google about LaTeX exploit! This blog looks good for us: Now, since we know the flag file is flag.tex, we can use this payload to extract it! We got the flag!

Documented artifact:
┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Web/textual]
└─# file textual.zip 
textual.zip: Zip archive data, at least v1.0 to extract, compression method=store
                                                                                                           
┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Web/textual]
└─# unzip textual.zip          
Archive:  textual.zip
   creating: static/
   creating: static/stylesheets/
  inflating: static/stylesheets/main.css  
  inflating: static/index.html       
  inflating: Dockerfile              
  inflating: docker-compose.yml      
  inflating: index.js                
  inflating: jail.cfg                
  inflating: package-lock.json       
  inflating: package.json            
  inflating: run.sh                  
  inflating: flag.tex

### flag_recovery: Find the flag (command 2)

In this challenge, we can download a file: flag.tex: Looks like we need to cat this file to get the flag. Home page: Hmm... LaTeX to HTML. Let's google about LaTeX exploit! This blog looks good for us: Now, since we know the flag file is flag.tex, we can use this payload to extract it! We got the flag!

Documented artifact:
┌──(root🌸siunam)-[~/ctf/BuckeyeCTF-2022/Web/textual]
└─# cat flag.tex 
\<REDACTED_FLAG>

\<REDACTED_FLAG>
\<REDACTED_FLAG>
\date{November, 2022}

\<REDACTED_FLAG>

\maketitle

\<REDACTED_FLAG>
Nobody is ever going to be able to see this document, so it's a good thing I decided to hide the flag in here! $<REDACTED_FLAG>$
\<REDACTED_FLAG>

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `BuckeyeCTF-2022/Web/textual/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Web/textual/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# web180 gif converter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED1F4DAA65DB50DE`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/web180-gif-converter/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/web180-gif-converter/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

Kids these days like fancy web video instead of gifs, so I made a converter. Flag is /home/ctf/flag.txt Find it at http://superturboatomicgifconverter.9447.plumbing:9447

## Concept

Kids these days like fancy web video instead of gifs, so I made a converter. Flag is /home/ctf/flag.txt Find it at http://superturboatomicgifconverter.9447.plumbing:9447

## Objective

Reproduce the documented solution for web180 gif converter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Looking at the source for this challenge, we see that it invokes ffmpeg to convert the input file from GIF to WebM. However, the only validation it does on the file is to check that the extension is .gif, and the file that is actually passed to FFmpeg is a temporary file with no file extension. Consequently, FFmpeg has to guess the file format from the contents of the file, so we can upload things that are not GIFs. FFmpeg supports certain meta file formats which are capable of including files.

**Expected:** we see that it invokes ffmpeg to convert the input file from GIF to WebM.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/web180-gif-converter/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/web180-gif-converter/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

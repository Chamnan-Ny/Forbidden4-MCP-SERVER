# Nuit du Hack CTF Quals 2018

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-773A91C3A3A17797`
> Repository: balsn/ctf_writeup
> Original path: 20180330-nuitduhackctf/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20180330-nuitduhackctf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** 20180330 Nuitduhackctf
**Difficulty:** 

## Description

In this challenge, we can POST a list of RGBA pixels, with specific format JPG, PNG, BMP, GIF. After sending the request to the server, we can download the image we just uploaded. The filename will remain the same. My intuition is to upload a web shell. However, I've tried lot of filenames but they all failed. It seems the filename is properly parsed by php basename(). Next, I wonder what will happend if I'm trying to create a filename which is longer than 255 bytes, because the maximum filename length for ext4 is 255. To my surprise, a filename with only 55 bytes gets truncated! POST filename ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz.bmp The server saves the file as ABCDEFGHIJKLM

## Concept

In this challenge, we can POST a list of RGBA pixels, with specific format JPG, PNG, BMP, GIF. After sending the request to the server, we can download the image we just uploaded. The filename will remain the same. My intuition is to upload a web shell. However, I've tried lot of filenames but they all failed. It seems the filename is properly parsed by php basename(). Next, I wonder what will happend if I'm trying to create a filename which is longer than 255 bytes, because the maximum filename length for ext4 is 255. To my surprise, a filename with only 55 bytes gets truncated! POST filename ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz.bmp The server saves the file as ABCDEFGHIJKLM

## Objective

Reproduce the documented solution for Nuit du Hack CTF Quals 2018 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PixEditor (bookgin)

## Tools

curl, python, file, dig

## Phases

### analysis: PixEditor (bookgin)

In this challenge, we can POST a list of RGBA pixels, with specific format JPG, PNG, BMP, GIF. After sending the request to the server, we can download the image we just uploaded. The filename will remain the same. My intuition is to upload a web shell. However, I've tried lot of filenames but they all failed. It seems the filename is properly parsed by php basename(). Next, I wonder what will happend if I'm trying to create a filename which is longer than 255 bytes, because the maximum filename

Documented artifact:
data=[255,0,0...]
name=image.JPG
format=JPG

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20180330-nuitduhackctf/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20180330-nuitduhackctf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Mission Invisible

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A7289988AC3A539A`
> Repository: pwning/public-writeup
> Original path: rwctf2019/mission_invisible/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2019/mission_invisible/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Rwctf 2019
**Difficulty:** 

## Description

When loading the provided site, we're met with a pretty much blank (more on that later) page running the following script: The first part of the challenge is to obtain control of the attributes of the inserted element, made difficult because the script appears to be checking for an attrs cookie that we have no ability to set, since we only get to set the tag cookie. The setCookie function looks sane, and in fact the document.cookie API can only set one cookie at a time, so there is no way to set the attrs cookie in addition to the tag cookie here. The getCookie function, however, has a problem. In the case of the attrs cookie, it will search for the string attrs= in the cookie and return eve

## Concept

When loading the provided site, we're met with a pretty much blank (more on that later) page running the following script: The first part of the challenge is to obtain control of the attributes of the inserted element, made difficult because the script appears to be checking for an attrs cookie that we have no ability to set, since we only get to set the tag cookie. The setCookie function looks sane, and in fact the document.cookie API can only set one cookie at a time, so there is no way to set the attrs cookie in addition to the tag cookie here. The getCookie function, however, has a problem. In the case of the attrs cookie, it will search for the string attrs= in the cookie and return eve

## Objective

Reproduce the documented solution for Mission Invisible and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Category: Web
- Category: Web (command 2)
- Category: Web (command 3)

## Phases

### analysis: Category: Web

When loading the provided site, we're met with a pretty much blank (more on that later) page running the following script: The first part of the challenge is to obtain control of the attributes of the inserted element, made difficult because the script appears to be checking for an attrs cookie that we have no ability to set, since we only get to set the tag cookie. The setCookie function looks sane, and in fact the document.cookie API can only set one cookie at a time, so there is no way to set

Documented artifact:
var getUrlParam = function (name) {
	var reg = new RegExp("(^|&)" + name + "=([^&]*)(&|$)");
	var r = unescape(window.location.search.substr(1)).match(reg);
	if (r != null) return r[2];
	return null;
}

function setCookie(name, value) {
	var Days = 30;
	var exp = new Date();
	exp.setTime(exp.getTime() + Days * 24 * 60 * 60 * 30);
	document.cookie = name + "=" + value + ";expires=" + exp.toGMTString();
}

function getCookie(name) {
	var search = name + "="
	var offset = document.cookie.indexOf(search)
	if (offset != -1) {
		offset += search.length;
		var end = document.cookie.indexOf(";", offset);
		if (end == -1) {
			end = document.cookie.length;
		}
		return unescape(document.cookie.substring(offset, end));
	}
	else return "";
}

function setElement(tag) {
	tag = tag.substring(0, 1);
	var ele = document.createElement(tag)
	var attrs = getCookie("attrs").split("&");
	for (var i = 0; i < attrs.length; i++) {
		var key = attrs[i].split("=")[0];
		var value = attrs

**Expected:** return everything up to the next semicolon.

### analysis: Category: Web (command 2)

When loading the provided site, we're met with a pretty much blank (more on that later) page running the following script: The first part of the challenge is to obtain control of the attributes of the inserted element, made difficult because the script appears to be checking for an attrs cookie that we have no ability to set, since we only get to set the tag cookie. The setCookie function looks sane, and in fact the document.cookie API can only set one cookie at a time, so there is no way to set

Documented artifact:

**Expected:** return everything up to the next semicolon.

### analysis: Category: Web (command 3)

When loading the provided site, we're met with a pretty much blank (more on that later) page running the following script: The first part of the challenge is to obtain control of the attributes of the inserted element, made difficult because the script appears to be checking for an attrs cookie that we have no ability to set, since we only get to set the tag cookie. The setCookie function looks sane, and in fact the document.cookie API can only set one cookie at a time, so there is no way to set

Documented artifact:

**Expected:** return everything up to the next semicolon.

## Source

- Repository: `pwning/public-writeup`
- Path: `rwctf2019/mission_invisible/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2019/mission_invisible/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

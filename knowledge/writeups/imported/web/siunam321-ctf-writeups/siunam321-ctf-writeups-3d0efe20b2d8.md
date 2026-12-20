# Deprecated

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D813FB070987E4DB`
> Repository: siunam321/CTF-Writeups
> Original path: GuidePoint-Security-Oct27-2022/Web/Deprecated/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/GuidePoint-Security-Oct27-2022/Web/Deprecated/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** GuidePoint Security Oct 27 2022
**Difficulty:** 

## Description

Overall difficulty for me: Medium In this challenge, we can spawn a docker instance:

## Concept

Overall difficulty for me: Medium In this challenge, we can spawn a docker instance:

## Objective

Reproduce the documented solution for Deprecated and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)

## Tools

file, docker

## Phases

### flag_recovery: Find the flag

Home page: We can press Ctrl + U to view the source page: The app.js looks interesting: This JavaScript shows us how the parameters being parsed. It's sending a POST request to ajax.php, and 3 POST parameters: search, replace, content. Also, we can capture the POST request via developer tool: Hmm... X-Powered-By: PHP/5.5.9-1ubuntu4.29. I don't see any vulnerabilies in this PHP version. Anyways, when I try to test Local File Inclusion (LFI) vulnerability, something interesting: Blacklisted keywor

Documented artifact:

**Expected:** shows us how the parameters being parsed.

### flag_recovery: Find the flag (command 2)

Home page: We can press Ctrl + U to view the source page: The app.js looks interesting: This JavaScript shows us how the parameters being parsed. It's sending a POST request to ajax.php, and 3 POST parameters: search, replace, content. Also, we can capture the POST request via developer tool: Hmm... X-Powered-By: PHP/5.5.9-1ubuntu4.29. I don't see any vulnerabilies in this PHP version. Anyways, when I try to test Local File Inclusion (LFI) vulnerability, something interesting: Blacklisted keywor

```js
function senddata() {
	var search = $("#search").val();
	var replace = $("#replace").val();
	var content = $("#content").val();

	if(search == "" || replace == "" || content == "") {
		$("#output").text("No input given!");
	}
	$.ajax({
		url: "ajax.php",
		data: {
			'search':search,
			'replace':replace,
			'content':content
		},
		method: 'post'
	}).success(function(data) {
		$("#output").text(data)
	}).fail(function(data) {
		$("#output").text("Oops, something went wrong...\n"+data)
	})
	return false;
}
```

**Expected:** shows us how the parameters being parsed.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `GuidePoint-Security-Oct27-2022/Web/Deprecated/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/GuidePoint-Security-Oct27-2022/Web/Deprecated/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

---
id: challenge-deprecated-74c983
name: Deprecated
description: Overall difficulty for me: Medium In this challenge, we can spawn a docker instance:
category: web
triggers: [deprecated, lfi, guidepoint security oct 27 2022]
tools: [file, docker]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-3d0efe20b2d8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Deprecated

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-3d0efe20b2d8.json` (`TECH-D813FB070987E4DB`)
**Source validation:** `imported`

## When to use

- Deprecated
- lfi
- GuidePoint Security Oct 27 2022

## Steps

### 1. Find the flag

Home page: We can press Ctrl + U to view the source page: The app.js looks interesting: This JavaScript shows us how the parameters being parsed. It's sending a POST request to ajax.php, and 3 POST parameters: search, replace, content. Also, we can capture the POST request via developer tool: Hmm... X-Powered-By: PHP/5.5.9-1ubuntu4.29. I don't see any vulnerabilies in this PHP version. Anyways, when I try to test Local File Inclusion (LFI) vulnerability, something interesting: Blacklisted keywor Documented artifact:

**Expected:** shows us how the parameters being parsed.

### 2. Find the flag (command 2)

Home page: We can press Ctrl + U to view the source page: The app.js looks interesting: This JavaScript shows us how the parameters being parsed. It's sending a POST request to ajax.php, and 3 POST parameters: search, replace, content. Also, we can capture the POST request via developer tool: Hmm... X-Powered-By: PHP/5.5.9-1ubuntu4.29. I don't see any vulnerabilies in this PHP version. Anyways, when I try to test Local File Inclusion (LFI) vulnerability, something interesting: Blacklisted keywor

```bash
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

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

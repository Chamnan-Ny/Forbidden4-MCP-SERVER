# MatchTheRegex

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E1D7C3863458A4F`
> Repository: siunam321/CTF-Writeups
> Original path: picoCTF-2023/Web-Exploitation/MatchTheRegex/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Web-Exploitation/MatchTheRegex/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for MatchTheRegex and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration

## Phases

### enumeration: Enumeration

Home page: View source page: In here, we see there's a HTML form. It has 1 parameter: input. When we submit it, it'll run a JavaScript function send_request(). In the JavaScript code, we see it's using fetch() JavaScript API to send a GET request to /flag, with parameter input. Most importantly, it has a JavaScript comment:* Based on my experience, the ^ is regurlar expression (regex) start with character. The regex pattern starts with a p letter, and ends with a F letter. That being said, it ne

```js
// ^p.....F!?
```

**Expected:** [...]

			
			
			
			SUBMIT
		
	

	function send_request() {
		let val = document.getElementById("name").value;
		// ^p.....F!?
		fetch(`/flag?input=${val}`)
			.then(res => res.text())
			.then(res => {
				const res_json = JSON.parse(res);
				alert(res_json.flag)
				return false;
			})
		return false;
	}

[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoCTF-2023/Web-Exploitation/MatchTheRegex/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Web-Exploitation/MatchTheRegex/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

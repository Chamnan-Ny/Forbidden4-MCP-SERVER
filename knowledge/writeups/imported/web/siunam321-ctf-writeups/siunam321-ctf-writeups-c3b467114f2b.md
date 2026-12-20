# youdirect

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-499A058F0FB89006`
> Repository: siunam321/CTF-Writeups
> Original path: corCTF-2023/web/youdirect/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/corCTF-2023/web/youdirect/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** corCTF 2023
**Difficulty:** 

## Description

Contributor: @siunam, @flocto, @Elmou (abdelmoumen) 5 solves / 415 points Author: larry Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Concept

Contributor: @siunam, @flocto, @Elmou (abdelmoumen) 5 solves / 415 points Author: larry Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Objective

Reproduce the documented solution for youdirect and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)

## Tools

file

## Phases

### enumeration: Enumeration

In this challenge, we can download a file: adminbot.js: In here, the admin bot will check the URL is https://youtube.com/, then go to our provided URL, sleep for 2 seconds, create win attribute in window object, and sleep for 1 second. Hmm... Do we really need to find an undiscovered open redirect in https://youtube.com/?? Upon researching, we found this blog post: Half-open redirect vulnerability in Youtube. In that post, every YouTube video's link in the description, will have the following li

```bash
┌[siunam♥Mercury]-(~/ctf/corCTF-2023/web/youdirect)-[2023.07.31|17:13:10(HKT)]
└> file adminbot.js
adminbot.js: JavaScript source, ASCII text
```

### enumeration: Enumeration (command 2)

In this challenge, we can download a file: adminbot.js: In here, the admin bot will check the URL is https://youtube.com/, then go to our provided URL, sleep for 2 seconds, create win attribute in window object, and sleep for 1 second. Hmm... Do we really need to find an undiscovered open redirect in https://youtube.com/?? Upon researching, we found this blog post: Half-open redirect vulnerability in Youtube. In that post, every YouTube video's link in the description, will have the following li

```js
import flag from './flag.txt'

function sleep(time) {
  return new Promise(resolve => {
    setTimeout(resolve, time)
  })
}

export default {
  name: 'youdirect admin bot',
  urlRegex: /^https:\/\/youtube\.com\//,
  timeout: 10000,
  handler: async (url, ctx) => {
    const page = await ctx.newPage();
    await page.goto(url, { waitUntil: 'domcontentloaded' });
    await sleep(2000);
    await page.evaluate(flag => {
      window.win(flag);
    }, flag);
    await sleep(1000);
  }
}
```

### enumeration: Enumeration (command 3)

In this challenge, we can download a file: adminbot.js: In here, the admin bot will check the URL is https://youtube.com/, then go to our provided URL, sleep for 2 seconds, create win attribute in window object, and sleep for 1 second. Hmm... Do we really need to find an undiscovered open redirect in https://youtube.com/?? Upon researching, we found this blog post: Half-open redirect vulnerability in Youtube. In that post, every YouTube video's link in the description, will have the following li

Documented artifact:
https://www.youtube.com/redirect?q=[target_URL]&redir_token=[token]&event=video_description&v=[video_ID]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `corCTF-2023/web/youdirect/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/corCTF-2023/web/youdirect/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

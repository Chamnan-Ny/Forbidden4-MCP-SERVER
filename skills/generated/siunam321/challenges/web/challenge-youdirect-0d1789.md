---
id: challenge-youdirect-0d1789
name: youdirect
description: Contributor: @siunam, @flocto, @Elmou (abdelmoumen) 5 solves / 415 points Author: larry Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★
category: web
triggers: [youdirect, general, corctf 2023]
tools: [file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-c3b467114f2b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# youdirect

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-c3b467114f2b.json` (`TECH-499A058F0FB89006`)
**Source validation:** `imported`

## When to use

- youdirect
- general
- corCTF 2023

## Steps

### 1. Enumeration

In this challenge, we can download a file: adminbot.js: In here, the admin bot will check the URL is https://youtube.com/, then go to our provided URL, sleep for 2 seconds, create win attribute in window object, and sleep for 1 second. Hmm... Do we really need to find an undiscovered open redirect in https://youtube.com/?? Upon researching, we found this blog post: Half-open redirect vulnerability in Youtube. In that post, every YouTube video's link in the description, will have the following li

```bash
┌[siunam♥Mercury]-(~/ctf/corCTF-2023/web/youdirect)-[2023.07.31|17:13:10(HKT)]
└> file adminbot.js
adminbot.js: JavaScript source, ASCII text
```

### 2. Enumeration (command 2)

In this challenge, we can download a file: adminbot.js: In here, the admin bot will check the URL is https://youtube.com/, then go to our provided URL, sleep for 2 seconds, create win attribute in window object, and sleep for 1 second. Hmm... Do we really need to find an undiscovered open redirect in https://youtube.com/?? Upon researching, we found this blog post: Half-open redirect vulnerability in Youtube. In that post, every YouTube video's link in the description, will have the following li

```bash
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

### 3. Enumeration (command 3)

In this challenge, we can download a file: adminbot.js: In here, the admin bot will check the URL is https://youtube.com/, then go to our provided URL, sleep for 2 seconds, create win attribute in window object, and sleep for 1 second. Hmm... Do we really need to find an undiscovered open redirect in https://youtube.com/?? Upon researching, we found this blog post: Half-open redirect vulnerability in Youtube. In that post, every YouTube video's link in the description, will have the following li Documented artifact: https://www.youtube.com/redirect?q=[target_URL]&redir_token=[token]&event=video_description&v=[video_ID]

## Placeholders to review

`HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

---
id: challenge-imported-html-2094e9
name: Imported HTML (d0a937)
description: Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆ This bird never goes ANYWHERE without its flag, but is your site hootin' enough? owl#9960 Author: gsemaj Difficulty: Beginner
category: web
triggers: [imported html, general, buckeyectf 2022, imported, html]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-2be9de67259e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Imported HTML

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-2be9de67259e.json` (`TECH-EB50F68E11ECD0AE`)
**Source validation:** `imported`

## When to use

- Imported HTML
- general
- BuckeyeCTF 2022

## Steps

### 1. Find the flag

In this challenge, we can download a file: index.js: At the first glance, I saw require("discord.js");, which means we're dealing with a Discord bot! Also, at a high level overview, it'll reach to a website where we give to the bot. Webhook: Let's dive deeper to the JavaScript! Function scout(url, host): In this function: If the URL doesn't contain owl, returns hoot... hoot hoot? If the URL contains owl, then set the browser cookie to flag value The bot will try to find the next URL, and call fu

```bash
function scout(url, host) {
 return new Promise((resolve, reject) => {
 if(!url.includes("owl")) {
 resolve("hoot... hoot hoot?");
 return;
 }

 browser.setCookie({
 name: "flag",
 domain: host,
 value: process.env.FLAG
 });

 browser.fetch(url).then(r => {
 return r.text();
 }).then(t => {
 return fly(url, t);
 }).then(m => {
 resolve(m);
 });
 });
}
```

**Expected:** const discord = require("discord.js"); const Browser = require("zombie"); const client = new discord.Client(); client.login(process.env.DISCORD_TOKEN); const browser = new Browser(); function fly(url, content) { let bad = / [\s\S]*?/gi; return new Promise((resolve, reject) => { if(content.match(bad)) { resolve("hoot hoot!! >:V hoot hoot hoot hoot"); return; } if(content.includes("cookie")) { resolve("hoooot hoot hoot hoot hoot hoot"); return; } browser.visit(url, () => { let html = browser.html(

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

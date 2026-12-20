# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB50F68E11ECD0AE`
> Repository: siunam321/CTF-Writeups
> Original path: BuckeyeCTF-2022/Web/owl/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Web/owl/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** BuckeyeCTF 2022
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆ This bird never goes ANYWHERE without its flag, but is your site hootin' enough? owl#9960 Author: gsemaj Difficulty: Beginner

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆ This bird never goes ANYWHERE without its flag, but is your site hootin' enough? owl#9960 Author: gsemaj Difficulty: Beginner

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

file

## Phases

### flag_recovery: Find the flag

In this challenge, we can download a file: index.js: At the first glance, I saw require("discord.js");, which means we're dealing with a Discord bot! Also, at a high level overview, it'll reach to a website where we give to the bot. Webhook: Let's dive deeper to the JavaScript! Function scout(url, host): In this function: If the URL doesn't contain owl, returns hoot... hoot hoot? If the URL contains owl, then set the browser cookie to flag value The bot will try to find the next URL, and call fu

```js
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

**Expected:** const discord = require("discord.js");
const Browser = require("zombie");

const client = new discord.Client();
client.login(process.env.DISCORD_TOKEN);

const browser = new Browser();

function fly(url, content) {
 let bad = /

[\s\S]*?/gi;

 return new Promise((resolve, reject) => {
 if(content.match(bad)) {
 resolve("hoot hoot!! >:V hoot hoot hoot hoot");
 return;
 }
 
 if(content.includes("cookie")) {
 resolve("hoooot hoot hoot hoot hoot hoot");
 return;
 }
 
 browser.visit(url, () => {
 let html = browser.html();
 if(html.toLowerCase().includes("owl")) {
 resolve("✨🦉 hoot hoot 🦉✨");
 } else {
 resolve("");
 }
 });
 })
}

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

c
...
function fly(url, content) {
 let bad = /

[\s\S]*?/gi; return new Promise((resolve, reject) => { if(content.match(bad)) { resolve("hoot hoot!! >:V hoot hoot hoot hoot"); return; } if(c

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `BuckeyeCTF-2022/Web/owl/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/BuckeyeCTF-2022/Web/owl/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

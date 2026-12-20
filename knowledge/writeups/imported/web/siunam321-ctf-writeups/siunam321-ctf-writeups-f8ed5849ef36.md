# SpyBug

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-72B8A02832F3BAD2`
> Repository: siunam321/CTF-Writeups
> Original path: Cyber-Apocalypse-2023/Web/SpyBug/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Cyber-Apocalypse-2023/Web/SpyBug/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Cyber Apocalypse 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★☆

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★☆

## Objective

Reproduce the documented solution for SpyBug and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)

## Tools

curl, file, docker

## Phases

### enumeration: Enumeration

Home page: In here, we see there's a login page. In this challenge, we can download a file: In /views/*.pug, we see that this web application is using a JavaScript template engine called "Pug". In /views/panel.pug, the username variable is directly concatenated: Maybe it's vulnerable to *SSTI* (Server-Side Template Injection)? Let's move on. In /utils/adminbot.js, we can see that there's an admin bot running a Chromium browser via puppeteer. Config: This adminbot.js has an async function called

```bash
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Web/SpyBug)-[2023.03.19|22:25:44(HKT)]
└> file web_spybug.zip
web_spybug.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Web/SpyBug)-[2023.03.19|22:25:46(HKT)]
└> unzip web_spybug.zip
Archive:  web_spybug.zip
   creating: web_spybug/
  inflating: web_spybug/Dockerfile
  inflating: web_spybug/build-docker.sh
   creating: web_spybug/challenge/
   creating: web_spybug/challenge/control-panel/
  inflating: web_spybug/challenge/control-panel/example.env
   creating: web_spybug/challenge/control-panel/middleware/
  inflating: web_spybug/challenge/control-panel/middleware/authagent.js
  inflating: web_spybug/challenge/control-panel/middleware/authuser.js
  inflating: web_spybug/challenge/control-panel/index.js
   creating: web_spybug/challenge/control-panel/utils/
  inflating: web_spybug/challenge/control-panel/utils/database.js
  inflating: web_spybug/challenge/control-panel/utils/adminbot.js
   creating: web_spybug/challenge/control-panel/models/
  inflating: web_spybug/challenge/control-panel/models/user.js
  inflating: web_spybug/challenge/control-panel/models/recordings.js
  inflating: web_spybug/challenge/control-panel/models/index.js
  inflating: web_spybug/challenge/control-panel/models/agent.js
  inflating: web_spybug/challenge/control-panel/package-lock.json
  inflating: web_spybug/challenge/control-panel/package.json
   creating: web_spybug/challenge/control-panel/static/
   creating: web_spybug/challenge/control-panel/static/css/
  inflating: web_spybug/challenge/control-panel/static/css/bootstrap.min.css
  inflating: web_spybug/challenge/control-panel/static/css/custom.css
  inflating: web_spybug/challenge/control-panel/static/css/bootstrap.min.css.map
  inflating: web_spybug/challenge/control-panel/static/css/line-awesome.min.css
   creating: web_spybug/challenge/control-panel/static/js/
  inflating: web_spybug/challenge/control-panel/static/js/bootstrap.min.js
   creating: web_spybug/challenge/control-panel/static/img/
 extracting: web_spybug/challenge/control-panel/static/img/icon.png
   creating: web_spybug/challenge/control-panel/static/fonts/
  inflating: web_spybug/challenge/control-panel/static/fonts/la-regular-400.woff
  inflating: web_spybug/challenge/control-panel/static/fonts/la-brands-400.ttf
  inflating: web_spybug/challenge/control-panel/static/fonts/la-solid-900.eot
  inflating: web_spybug/challenge/control-panel/static/fonts/la-regular-400.svg
  inflating: web_spybug/challenge/control-panel/static/fonts/la-brands-400.woff2
  inflating: web_spybug/challenge/control-panel/static/fonts/la-solid-900.woff
  inflating: web_spybug/challenge/control-panel/static/fonts/Orbitron-Regular.ttf
  inflating: web_spybug/challenge/control-panel/static/fonts/la-brands-400.eot
  inflating: web_spybug/challenge/control-panel/static/fonts/la-solid-900.ttf
  inflating: web_spybug/challenge/control-panel/static/fonts/la-brands-400.w
```

**Expected:** body
	div.container.login.mt-5.mb-5
		div.row
			div.col-md-10
				h1
					i.las.la-satellite-dish
					| &nbsp;Spybug v1
			div.col-md-2.float-right
				a.btn.login-btn.mt-3(href="/panel/logout") Log-out
		hr 
		h2 #{"Welcome back " + username}
		[...]
...
exports.checkAgentLogin = async (agentId, agentToken) => {
  const results = await db.Agent.findOne({
    where: {
      [Op.and]: [{ identifier: agentId }, { token: <REDACTED_SECRET> }],
    },
  });

  if (!results) return false;

  return true;
};
...
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Web/SpyBug/web_spybug/challenge/control-panel)-[2023.03.22|14:19:29(HKT)]
└> curl http://localhost:1337/agents/register 
{"identifier":"7983500a-13af-4cab-a99c-7f93496fcf29","token":"23ccc082-9355-406c-a083-2746a9a583f9"}
...
[...]
DNUIK9jqISWeLSzh93IKaSFbishkYUYn
2023-03-22 06:43:27,763 INFO reaped unknown pid 964 (terminated by SIGKILL)
2023-03-22 06:43:27,763 INFO reaped unknown pid 947 (terminated by SIGKILL)
2023-03-22 06:43:27,763 INFO reaped unknown pid 948 (terminated by SIGKILL)
2023-03-22 06:43:27,763 INFO reaped unknown pid 926 (terminated by SIGKILL)
2023-03-22 06:43:27,764 INFO reaped unknown pid 927 (terminated by SIGKIL

### enumeration: Enumeration (command 2)

Home page: In here, we see there's a login page. In this challenge, we can download a file: In /views/*.pug, we see that this web application is using a JavaScript template engine called "Pug". In /views/panel.pug, the username variable is directly concatenated: Maybe it's vulnerable to *SSTI* (Server-Side Template Injection)? Let's move on. In /utils/adminbot.js, we can see that there's an admin bot running a Chromium browser via puppeteer. Config: This adminbot.js has an async function called

```js
require("dotenv").config();

const puppeteer = require("puppeteer");

const browserOptions = {
  headless: true,
  executablePath: "/usr/bin/chromium-browser",
  args: [
    "--no-sandbox",
    "--disable-background-networking",
    "--disable-default-apps",
    "--disable-extensions",
    "--disable-gpu",
    "--disable-sync",
    "--disable-translate",
    "--hide-scrollbars",
    "--metrics-recording-only",
    "--mute-audio",
    "--no-first-run",
    "--safebrowsing-disable-auto-update",
    "--js-flags=--noexpose_wasm,--jitless",
  ],
};
```

**Expected:** body
	div.container.login.mt-5.mb-5
		div.row
			div.col-md-10
				h1
					i.las.la-satellite-dish
					| &nbsp;Spybug v1
			div.col-md-2.float-right
				a.btn.login-btn.mt-3(href="/panel/logout") Log-out
		hr 
		h2 #{"Welcome back " + username}
		[...]
...
exports.checkAgentLogin = async (agentId, agentToken) => {
  const results = await db.Agent.findOne({
    where: {
      [Op.and]: [{ identifier: agentId }, { token: <REDACTED_SECRET> }],
    },
  });

  if (!results) return false;

  return true;
};
...
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Web/SpyBug/web_spybug/challenge/control-panel)-[2023.03.22|14:19:29(HKT)]
└> curl http://localhost:1337/agents/register 
{"identifier":"7983500a-13af-4cab-a99c-7f93496fcf29","token":"23ccc082-9355-406c-a083-2746a9a583f9"}
...
[...]
DNUIK9jqISWeLSzh93IKaSFbishkYUYn
2023-03-22 06:43:27,763 INFO reaped unknown pid 964 (terminated by SIGKILL)
2023-03-22 06:43:27,763 INFO reaped unknown pid 947 (terminated by SIGKILL)
2023-03-22 06:43:27,763 INFO reaped unknown pid 948 (terminated by SIGKILL)
2023-03-22 06:43:27,763 INFO reaped unknown pid 926 (terminated by SIGKILL)
2023-03-22 06:43:27,764 INFO reaped unknown pid 927 (terminated by SIGKIL

### enumeration: Enumeration (command 3)

Home page: In here, we see there's a login page. In this challenge, we can download a file: In /views/*.pug, we see that this web application is using a JavaScript template engine called "Pug". In /views/panel.pug, the username variable is directly concatenated: Maybe it's vulnerable to *SSTI* (Server-Side Template Injection)? Let's move on. In /utils/adminbot.js, we can see that there's an admin bot running a Chromium browser via puppeteer. Config: This adminbot.js has an async function called

```js
exports.visitPanel = async () => {
  try {
    const browser = await puppeteer.launch(browserOptions);
    let context = await browser.createIncognitoBrowserContext();
    let page = await context.newPage();

    await page.goto("http://0.0.0.0:" + process.env.API_PORT, {
      waitUntil: "networkidle2",
      timeout: 5000,
    });

    await page.type("#username", "admin");
    await page.type("#password", process.env.ADMIN_SECRET);
    await page.click("#loginButton");

    await page.waitForTimeout(5000);
    await browser.close();
  } catch (e) {
    console.log(e);
  }
};
```

**Expected:** body
	div.container.login.mt-5.mb-5
		div.row
			div.col-md-10
				h1
					i.las.la-satellite-dish
					| &nbsp;Spybug v1
			div.col-md-2.float-right
				a.btn.login-btn.mt-3(href="/panel/logout") Log-out
		hr 
		h2 #{"Welcome back " + username}
		[...]
...
exports.checkAgentLogin = async (agentId, agentToken) => {
  const results = await db.Agent.findOne({
    where: {
      [Op.and]: [{ identifier: agentId }, { token: <REDACTED_SECRET> }],
    },
  });

  if (!results) return false;

  return true;
};
...
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Web/SpyBug/web_spybug/challenge/control-panel)-[2023.03.22|14:19:29(HKT)]
└> curl http://localhost:1337/agents/register 
{"identifier":"7983500a-13af-4cab-a99c-7f93496fcf29","token":"23ccc082-9355-406c-a083-2746a9a583f9"}
...
[...]
DNUIK9jqISWeLSzh93IKaSFbishkYUYn
2023-03-22 06:43:27,763 INFO reaped unknown pid 964 (terminated by SIGKILL)
2023-03-22 06:43:27,763 INFO reaped unknown pid 947 (terminated by SIGKILL)
2023-03-22 06:43:27,763 INFO reaped unknown pid 948 (terminated by SIGKILL)
2023-03-22 06:43:27,763 INFO reaped unknown pid 926 (terminated by SIGKILL)
2023-03-22 06:43:27,764 INFO reaped unknown pid 927 (terminated by SIGKIL

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Cyber-Apocalypse-2023/Web/SpyBug/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Cyber-Apocalypse-2023/Web/SpyBug/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

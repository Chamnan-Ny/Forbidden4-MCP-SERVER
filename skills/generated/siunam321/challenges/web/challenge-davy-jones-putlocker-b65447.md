---
id: challenge-davy-jones-putlocker-b65447
name: Davy Jones' Putlocker
description: 350 Points / 67 Solves Overall difficulty for me (From 1-10 stars): ★★★★★★★★☆☆
category: web
triggers: [davy jones putlocker, xss, plaidctf 2023, davy, jones, putlocker]
tools: [file, docker]
artifacts: [.log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-70f35df01c20
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Davy Jones' Putlocker

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-70f35df01c20.json` (`TECH-575C0DCE1FE0CA33`)
**Source validation:** `imported`

## When to use

- Davy Jones' Putlocker
- xss
- PlaidCTF 2023

## Steps

### 1. Enumeration

In this challenge, we can download a file: We can run that web server locally via docker-compose: Note: To run it locally, you must modify PUBLIC_HOST and HOST environment variable to a publicly-accessible host, you can do that via Ngrok port forwarding: yml PUBLIC_HOST: ${HOST:-987a-{Redacted}.ngrok-free.app} [...] HOST=${HOST:-987a-{Redacted}.ngrok-free.app} Home page: In here, the web application is a media piracy website, which provides free comedy and fantasy series. Let's click on the "Ove Documented artifact: { "query": "mutation { flag }" }

**Expected:** ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/web/Davy-Jones'-Putlocker/Dubs)-[2023.04.15|13:59:35(HKT)] └> file new-putlocker-dubs.310fe268c77d9f240661fd2679ce2ed29c50bc39d4c9f69d1fd9e92f429d0502.tar.gz new-putlocker-dubs.310fe268c77d9f240661fd2679ce2ed29c50bc39d4c9f69d1fd9e92f429d0502.tar.gz: gzip compressed data, last modified: Sat Apr 15 00:33:17 2023, from Unix, original size modulo 2^32 6245376 ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/web/Davy-Jones'-Putlocker/Dubs)-[2023.04.15|13:59:37(HKT)] └> tar -x

### 2. Enumeration (command 2)

In this challenge, we can download a file: We can run that web server locally via docker-compose: Note: To run it locally, you must modify PUBLIC_HOST and HOST environment variable to a publicly-accessible host, you can do that via Ngrok port forwarding: yml PUBLIC_HOST: ${HOST:-987a-{Redacted}.ngrok-free.app} [...] HOST=${HOST:-987a-{Redacted}.ngrok-free.app} Home page: In here, the web application is a media piracy website, which provides free comedy and fantasy series. Let's click on the "Ove

```bash
import puppeteer from "puppeteer";

const ADMIN_PASSWORD = process.env.ADMIN_PASSWORD ?? "password";
const PUBLIC_HOST = process.env.PUBLIC_HOST ?? "client";
const PUBLIC_PORT = process.env.PUBLIC_PORT ?? "80";

export async function checkUrl(url: string) {
	if (!url.startsWith("http://") && !url.startsWith("https://")) {
		throw new Error("Invalid URL");
	}

	const browser = await puppeteer.launch({
		executablePath: "/usr/bin/chromium",
		headless: true,
		args: [
			"--no-sandbox",
			"--disable-setuid-sandbox",
			"--js-flags=--noexpose_wasm,--jitless",
		]
	});

	try {
		console.log("[checkUrl] Logging in...");
		const loginPage = await browser.newPage();
		await loginPage.goto(`http://${PUBLIC_HOST}:${PUBLIC_PORT}/login`);
		await loginPage.type("input[placeholder='Username']", "admin");
		await loginPage.type("input[placeholder='Password']", ADMIN_PASSWORD);
		await loginPage.click("input[type='submit']");
		await new Promise((resolve) => setTimeout(resolve, 2000));
		await loginPage.close();

		console.log("[checkUrl] Going to " + url + "...");
		const page = await browser.newPage();
		await page.goto(url);
		await new Promise((resolve) => setTimeout(resolve, 10000));
		await page.close();
	} catch (error) {
		console.error("[checkUrl] Error: ", error);
		throw new Error("Failed to check URL");
	} finally {
		console.log("[checkUrl] Tearing down...");
		await browser.close();
	}
}
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/web/Davy-Jones'-Putlocker/Dubs)-[2023.04.15|13:59:35(HKT)] └> file new-putlocker-dubs.310fe268c77d9f240661fd2679ce2ed29c50bc39d4c9f69d1fd9e92f429d0502.tar.gz new-putlocker-dubs.310fe268c77d9f240661fd2679ce2ed29c50bc39d4c9f69d1fd9e92f429d0502.tar.gz: gzip compressed data, last modified: Sat Apr 15 00:33:17 2023, from Unix, original size modulo 2^32 6245376 ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/web/Davy-Jones'-Putlocker/Dubs)-[2023.04.15|13:59:37(HKT)] └> tar -x

### 3. Enumeration (command 3)

In this challenge, we can download a file: We can run that web server locally via docker-compose: Note: To run it locally, you must modify PUBLIC_HOST and HOST environment variable to a publicly-accessible host, you can do that via Ngrok port forwarding: yml PUBLIC_HOST: ${HOST:-987a-{Redacted}.ngrok-free.app} [...] HOST=${HOST:-987a-{Redacted}.ngrok-free.app} Home page: In here, the web application is a media piracy website, which provides free comedy and fantasy series. Let's click on the "Ove

```bash
import { micromark } from "micromark";

export function renderHtml(content: string): string {
	return micromark(content);
}
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/web/Davy-Jones'-Putlocker/Dubs)-[2023.04.15|13:59:35(HKT)] └> file new-putlocker-dubs.310fe268c77d9f240661fd2679ce2ed29c50bc39d4c9f69d1fd9e92f429d0502.tar.gz new-putlocker-dubs.310fe268c77d9f240661fd2679ce2ed29c50bc39d4c9f69d1fd9e92f429d0502.tar.gz: gzip compressed data, last modified: Sat Apr 15 00:33:17 2023, from Unix, original size modulo 2^32 6245376 ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/web/Davy-Jones'-Putlocker/Dubs)-[2023.04.15|13:59:37(HKT)] └> tar -x

### 4. Exploitation

Now, we need to build a payload that fetches the flag, which is the GrahpQL endpoint's flag mutation query. XSS Payload: Note: I tried to use element, but it wouldn't work for me, weird. When someone visit our user profile, it'll send a request to GrahpQL endpoint, which should returns the flag if the user is admin. Finally, exfiltrate the flag to our controlled environment. Nice! Now, we need to send our user profile URL to the report GrahpQL endpoint! Note: Anyone can view users' profile. Grah Documented artifact:

**Expected:** { "query": "mutation { report(url: \"https://987a-{Redacted}.ngrok-free.app/user/bd349a2a-5040-433e-be47-d1b5a84edb2f\") }" } ... [...] const result = await login(); if (result.data?.login !== undefined) { localStorage.setItem("token", result.data.login); navigate("/"); await client.resetStore(); } [...]

### 5. Exploitation (command 2)

Now, we need to build a payload that fetches the flag, which is the GrahpQL endpoint's flag mutation query. XSS Payload: Note: I tried to use element, but it wouldn't work for me, weird. When someone visit our user profile, it'll send a request to GrahpQL endpoint, which should returns the flag if the user is admin. Finally, exfiltrate the flag to our controlled environment. Nice! Now, we need to send our user profile URL to the report GrahpQL endpoint! Note: Anyone can view users' profile. Grah Documented artifact: client_1 | {target_ip} - - [15/Apr/2023:14:39:23 +0000] "GET /?d={%22errors%22:[{%22message%22:%22Not%20logged%20in%22,%22locations%22:[{%22line%22:1,%22column%22:12}],%22path%22:[%22flag%22],%22extensions%22:{%22code%22:%22INTERNAL_SERVER_ERROR%22}}],%22data%22:{%22flag%22:null}} HTTP/1.1" 200 366 "https://987a-{Redacted}.ngrok-free.app/user/bd349a2a-5040-433e-be47-d1b5a84edb2f" "Mozilla/5.0 (X11; Linux x86_64; rv:102.0) Gecko/20100101 Firefox/102.0" "{Redacted}"

**Expected:** { "query": "mutation { report(url: \"https://987a-{Redacted}.ngrok-free.app/user/bd349a2a-5040-433e-be47-d1b5a84edb2f\") }" } ... [...] const result = await login(); if (result.data?.login !== undefined) { localStorage.setItem("token", result.data.login); navigate("/"); await client.resetStore(); } [...]

### 6. Exploitation (command 3)

Now, we need to build a payload that fetches the flag, which is the GrahpQL endpoint's flag mutation query. XSS Payload: Note: I tried to use element, but it wouldn't work for me, weird. When someone visit our user profile, it'll send a request to GrahpQL endpoint, which should returns the flag if the user is admin. Finally, exfiltrate the flag to our controlled environment. Nice! Now, we need to send our user profile URL to the report GrahpQL endpoint! Note: Anyone can view users' profile. Grah Documented artifact: client_1 | {target_ip} - - [15/Apr/2023:14:43:54 +0000] "GET /?d={%22errors%22:[{%22message%22:%22Not%20logged%20in%22,%22locations%22:[{%22line%22:1,%22column%22:12}],%22path%22:[%22flag%22],%22extensions%22:{%22code%22:%22INTERNAL_SERVER_ERROR%22}}],%22data%22:{%22flag%22:null}} HTTP/1.1" 200 366 "https://987a-{Redacted}.ngrok-free.app/user/bd349a2a-5040-433e-be47-d1b5a84edb2f" "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/112.0.56

**Expected:** { "query": "mutation { report(url: \"https://987a-{Redacted}.ngrok-free.app/user/bd349a2a-5040-433e-be47-d1b5a84edb2f\") }" } ... [...] const result = await login(); if (result.data?.login !== undefined) { localStorage.setItem("token", result.data.login); navigate("/"); await client.resetStore(); } [...]

## Placeholders to review

`ADMIN_PASSWORD`, `PUBLIC_HOST`, `PUBLIC_PORT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

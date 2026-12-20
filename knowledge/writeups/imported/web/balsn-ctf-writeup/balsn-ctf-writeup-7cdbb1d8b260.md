# Plaid CTF 2020

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6DA83B4612E69D7C`
> Repository: balsn/ctf_writeup
> Original path: 20200418-plaidctf2020/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20200418-plaidctf2020/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** 20200418 PlaidCTF 2020
**Difficulty:** 

## Description

bookgin Disclaimer: I didn't solve this challenge. I just want to put a few useful links here. Full Write-up in Chinese by @ZeddYu_Lu Full Write-up by the author @thebluepichu Problem Details: The challenge is about exploiting Chrome's Scroll To Text Fragment to leak data with lazy-loading images . The uBlock Origin is intended to be used to duplicate the user activation to trigger multiple text fragment leakage. See @lbherrera_'s partial solver for more details. The author @thebluepichu (I think so?) said in the IRC channel: Catalog has two injections: the image tag on the issue page and the username when you fail to login. Use the image tag one with a meta redirect to get offsite. Hint 1 +

## Concept

bookgin Disclaimer: I didn't solve this challenge. I just want to put a few useful links here. Full Write-up in Chinese by @ZeddYu_Lu Full Write-up by the author @thebluepichu Problem Details: The challenge is about exploiting Chrome's Scroll To Text Fragment to leak data with lazy-loading images . The uBlock Origin is intended to be used to duplicate the user activation to trigger multiple text fragment leakage. See @lbherrera_'s partial solver for more details. The author @thebluepichu (I think so?) said in the IRC channel: Catalog has two injections: the image tag on the issue page and the username when you fail to login. Use the image tag one with a meta redirect to get offsite. Hint 1 +

## Objective

Reproduce the documented solution for Plaid CTF 2020 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Catelog (not solved)
- The Weapon: SSRF
- The Weapon: SSRF (command 2)
- The Weapon: SSRF (command 3)

## Tools

netcat, python, file, wireshark

## Phases

### exploitation: Catelog (not solved)

bookgin Disclaimer: I didn't solve this challenge. I just want to put a few useful links here. Full Write-up in Chinese by @ZeddYu_Lu Full Write-up by the author @thebluepichu Problem Details: The challenge is about exploiting Chrome's Scroll To Text Fragment to leak data with lazy-loading images . The uBlock Origin is intended to be used to duplicate the user activation to trigger multiple text fragment leakage. See @lbherrera_'s partial solver for more details. The author @thebluepichu (I thin

**Expected:** [Here’s the site](http://catalog.pwni.ng/). The flag is on [this page](http://catalog.pwni.ng/issue.php?id=3).

Browser: Chromium with uBlock Origin 1.26.0 installed and in its default configuration

Flag format: /^PCTF\{[A-Z0-9_]+\}$/

Hints:
* To view your post, the admin will click on a link on the admin page.
* You might want to read up on User Activation.
* The intended solution does not require you to submit hundreds of captchas.

**Hint: Admin Bot Timeout**

The admin bot will always disconnect after about 30 seconds.

**Fallback:** when you fail to login.

### analysis: The Weapon: SSRF

Because backend api handles the logic, We start from this service first. A quick look on the source we quickly identify a SSRF vulnerability: The source code snippet: let parsed = new URL(url); let image: Buffer; if (parsed.protocol === "http:" || parsed.protocol === "https:") { const imageReq = await fetch(parsed.toString(), { method: "GET" }); image = await (imageReq as any).buffer(); } else if (parsed.protocol === "ftp:") { let username = decodeURIComponent(parsed.username); let password = de

```bash
/api/image?url=ftp://ftp:21/user/975b893d-7b0e-4091-8356-46b24fa43818/profile.png
```

**Expected:** When uploading file, the server will check whether the first a few bytes starts with PNG header. This can be easily bypassed via FTP active download. The following payload will track the server to download `255.255.255.255:1024` and save to `test.txt`. (It seems like some teams didn't bypass this but still managed to solve the challenge.)
...
So if we have string prefixed with `task`, the `$suffix` will become the word after it.

Example:
...
This is the most promising injection point, but even the [Indirect Variable References](https://www.tldp.org/LDP/abs/html/ivr.html#IVRREF) is not able to achieve command injection here. With this syntax we can retrieve environment variable at most.
...
The payload is simply using `[]` to perform injection. It seems like `[]` will get interpret again.
...
You can also use double reference to solve this. Refer to [mhackeroni team's write-up in CTFTime](https://ctftime.org/writeup/20099).

Heuristic-based fuzzing is pretty useful, isn'it :)?

### analysis: The Weapon: SSRF (command 2)

Because backend api handles the logic, We start from this service first. A quick look on the source we quickly identify a SSRF vulnerability: The source code snippet: let parsed = new URL(url); let image: Buffer; if (parsed.protocol === "http:" || parsed.protocol === "https:") { const imageReq = await fetch(parsed.toString(), { method: "GET" }); image = await (imageReq as any).buffer(); } else if (parsed.protocol === "ftp:") { let username = decodeURIComponent(parsed.username); let password = de

Documented artifact:
Since those services are in LAN, the SSRF vulnerability is very useful. WE can simply use SSRF to smuggle protocol to any of the service.

However, the SSRF here is not that powerful. Regarding HTTP-based SSRF, the library is use `isomorphic-fetch`, which depends on `node-fetch`. We can't do much by simply controlling URL here, and we didn't find any CRLF in the library either. What's worse the HTTP method is limited in GET. Smuggling the payload in POST body is not possible. For GET, non-printable characters will be percent-encoded.

For FTP-based SSRF, the problem is FTP is a stateful protocol. Unlike HTTP protocol, in FTP the server has to greet the client first `200 OK\r\n` and then the client will proceed to send the username information `USER anonymous\r\n`.

In other words, even though we can control the destination host, unless the victim server sends something first, the TCP connection will just idle there. Both server and client are awaiting each other.

**Expected:** When uploading file, the server will check whether the first a few bytes starts with PNG header. This can be easily bypassed via FTP active download. The following payload will track the server to download `255.255.255.255:1024` and save to `test.txt`. (It seems like some teams didn't bypass this but still managed to solve the challenge.)
...
So if we have string prefixed with `task`, the `$suffix` will become the word after it.

Example:
...
This is the most promising injection point, but even the [Indirect Variable References](https://www.tldp.org/LDP/abs/html/ivr.html#IVRREF) is not able to achieve command injection here. With this syntax we can retrieve environment variable at most.
...
The payload is simply using `[]` to perform injection. It seems like `[]` will get interpret again.
...
You can also use double reference to solve this. Refer to [mhackeroni team's write-up in CTFTime](https://ctftime.org/writeup/20099).

Heuristic-based fuzzing is pretty useful, isn'it :)?

### analysis: The Weapon: SSRF (command 3)

Because backend api handles the logic, We start from this service first. A quick look on the source we quickly identify a SSRF vulnerability: The source code snippet: let parsed = new URL(url); let image: Buffer; if (parsed.protocol === "http:" || parsed.protocol === "https:") { const imageReq = await fetch(parsed.toString(), { method: "GET" }); image = await (imageReq as any).buffer(); } else if (parsed.protocol === "ftp:") { let username = decodeURIComponent(parsed.username); let password = de

Documented artifact:
The triple dot is called [Spread syntax](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Spread_syntax). Basically if we can inject the data into rabbitmq, we can control the object. In the [`transport.sendMail` document](https://nodemailer.com/message/), we can insert `attachments` and `to` to exfiltrate any file to our mail account in the email server.

Does it ring a bell? The email server contains the flag!

#### Make SSRF Great Again with Active FTP

The idea is clear now: use SSRF to poison the data `{to: "email@example.com", attachments:[{path:"/flag.txt"}]}`into rabbitmq, and just check the flag in the email.

However, either rabbitmq AMQP protocol or rabbitmq HTTP API requires pretty complicated payload to exploit. This is definitely not doable via HTTP-based SSRF.

The only hope, FTP-based SSRF, requires the remote server to send something first. Both AMQP and HTTP API won't greet the client first.

Which protocol greet the c

**Expected:** When uploading file, the server will check whether the first a few bytes starts with PNG header. This can be easily bypassed via FTP active download. The following payload will track the server to download `255.255.255.255:1024` and save to `test.txt`. (It seems like some teams didn't bypass this but still managed to solve the challenge.)
...
So if we have string prefixed with `task`, the `$suffix` will become the word after it.

Example:
...
This is the most promising injection point, but even the [Indirect Variable References](https://www.tldp.org/LDP/abs/html/ivr.html#IVRREF) is not able to achieve command injection here. With this syntax we can retrieve environment variable at most.
...
The payload is simply using `[]` to perform injection. It seems like `[]` will get interpret again.
...
You can also use double reference to solve this. Refer to [mhackeroni team's write-up in CTFTime](https://ctftime.org/writeup/20099).

Heuristic-based fuzzing is pretty useful, isn'it :)?

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20200418-plaidctf2020/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20200418-plaidctf2020/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

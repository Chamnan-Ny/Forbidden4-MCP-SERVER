---
id: challenge-web-f8904d
name: web
description: Web Security Academy Pentesterlab OWASP-wstg Hacker101
category: web
triggers: [web, sql_injection, unknown]
tools: [burpsuite, sqlmap, strings, file, git, subfinder]
artifacts: [.jpg, .log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-obsidian-85e83cdfeff2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# web

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-85e83cdfeff2.json` (`TECH-A32E94394DBB228D`)
**Source validation:** `imported`

## When to use

- web
- sql_injection
- Unknown

## Steps

### 1. SQLi

Portswigger - SQL injection cheatsheet (doesn't include sqlite) Do a simple sanity check for ' or " in payload. Try bypassing client side restrictions for input in fields such as date. Oracle comments don't work with semicolon. OR 1=1-- might work when OR 1=1;-- doesn't. MySQL comments -- require a space after them to work -- . Remember to encode spaces to + and other url unsafe characters as well. When using UNION to extract table_name, make sure that it is positioned with a column that has the Documented artifact: /?q=1 /?q=1' /?q=1" /?q=[1] /?q[]=1 /?q=1` /?q=1\ /?q=1/*'*/ /?q=1/*!1111'*/ /?q=1'||'asd'||' /?q=1' or '1'='1 /?q=1 or 1=1 /?q='or''='

### 2. PHP

Sometimes <? does not work but <?php does. Type confusion: If an array is passed to strcmp(), it will give a warning but the compare result returns 0. Object injection: If unserialize() is being used, you might be able to craft an object and use trampoline functions. Type juggling: 0e123 evaluates to 0. For checking if any functions are blacklisted:

```bash
var_dump(ini_get('safe_mode'));
var_dump(explode(',',ini_get('disable_functions')));
var_dump(explode(',',ini_get('suhosin.executor.func.blacklist')));
```

**Expected:** returns 0.

### 3. SSRF

talk: https://www.youtube.com/watch?v=o-tL9ULF0KI slides: https://docs.google.com/presentation/d/1JdIjHHPsFSgLbaJcHmMkE904jmwPM4xdhEuwhy2ebvo/htmlpresent Basic Example: upload avatar via URL and triggers the following request Changing the URL parameter to something.internal.target.com may give us access to see internal assets Not limited to http, you can use other protocols file:///etc/passwd gopher:// ssh:// Hurdles: Problem: metadata or internal IPs are getting filtered Solution: Use a custom Documented artifact: GET /api/v1/fetch?url=https://site.com/myfunnycatmeme.jpeg Host: thesiteweareabouttpwn.com

### 4. Understanding postMessage

Install apache and put these files in /var/www/html then open http://localhost/send.html: send.html receive.html To do in using window.open instead of iframe: Sources: @vinodsparrow, @fransrosen, @detectify, @tomnomnom https://twitter.com/s0md3v/status/1256511604046340096 https://twitter.com/xdavidhu/status/1262317923311509505 https://labs.detectify.com/2016/12/08/the-pitfalls-of-postmessage/ https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage Documented artifact: function send_message() { document.getElementById("frame").contentWindow.postMessage("konnichiwa", "http://localhost/receive.html"); }

### 5. Understanding postMessage (command 2)

Install apache and put these files in /var/www/html then open http://localhost/send.html: send.html receive.html To do in using window.open instead of iframe: Sources: @vinodsparrow, @fransrosen, @detectify, @tomnomnom https://twitter.com/s0md3v/status/1256511604046340096 https://twitter.com/xdavidhu/status/1262317923311509505 https://labs.detectify.com/2016/12/08/the-pitfalls-of-postmessage/ https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage Documented artifact: window.addEventListener("message", function(message) { document.write("data: " + message.data + ""); document.write("origin: " + message.origin); });

### 6. Understanding postMessage (command 3)

Install apache and put these files in /var/www/html then open http://localhost/send.html: send.html receive.html To do in using window.open instead of iframe: Sources: @vinodsparrow, @fransrosen, @detectify, @tomnomnom https://twitter.com/s0md3v/status/1256511604046340096 https://twitter.com/xdavidhu/status/1262317923311509505 https://labs.detectify.com/2016/12/08/the-pitfalls-of-postmessage/ https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage

```bash
window.addEventListener("message", function(message) {
    console.log(message.data);
});

myWindow = window.open("https://google.com","","height=500,width=500");
myWindow.postMessage("test","");
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

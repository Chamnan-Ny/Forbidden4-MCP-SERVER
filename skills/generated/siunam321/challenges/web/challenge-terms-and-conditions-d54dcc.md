---
id: challenge-terms-and-conditions-d54dcc
name: terms-and-conditions
description: 771 solves / 106 points Author: aplet123 Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [terms-and-conditions, general, la ctf 2024]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-48d0f5e5bf75
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# terms-and-conditions

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-48d0f5e5bf75.json` (`TECH-18CED779F6C3019E`)
**Source validation:** `imported`

## When to use

- terms-and-conditions
- general
- LA CTF 2024

## Steps

### 1. Enumeration

Index page: In here, we can see that there's a button called "I Accept". However, when my cursor gets closer to the button, the button goes away from my cursor: Hmm... Why? Well, if you view the source by using key Ctrl + U, you can see some JavaScript code: More specifically, take a look at the following JavaScript code: First, get the element with id accept by using DOM (Document Object Model) method getElementById(). Then, the JavaScript adds an event called touchstart to that button. When th

```bash
const accept = document.getElementById("accept");
document.body.addEventListener("touchstart", (e) => {
    document.body.innerHTML = "NO TOUCHING ALLOWED";
});
```

**Expected:** [...] I Accept [...] [...] const accept = document.getElementById("accept"); document.body.addEventListener("touchstart", (e) => { document.body.innerHTML = "NO TOUCHING ALLOWED"; }); let tx = 0; let ty = 0; let mx = 0; let my = 0; window.addEventListener("mousemove", function (e) { mx = e.clientX; my = e.clientY; }); setInterval(function () { const rect = accept.getBoundingClientRect(); const cx = rect.x + rect.width / 2; const cy = rect.y + rect.height / 2; const dx = mx - cx; const dy = my - 

### 2. Enumeration (command 2)

Index page: In here, we can see that there's a button called "I Accept". However, when my cursor gets closer to the button, the button goes away from my cursor: Hmm... Why? Well, if you view the source by using key Ctrl + U, you can see some JavaScript code: More specifically, take a look at the following JavaScript code: First, get the element with id accept by using DOM (Document Object Model) method getElementById(). Then, the JavaScript adds an event called touchstart to that button. When th

```bash
let tx = 0;
let ty = 0;
let mx = 0;
let my = 0;
window.addEventListener("mousemove", function (e) {
    mx = e.clientX;
    my = e.clientY;
});
setInterval(function () {
    const rect = accept.getBoundingClientRect();
    const cx = rect.x + rect.width / 2;
    const cy = rect.y + rect.height / 2;
    const dx = mx - cx;
    const dy = my - cy;
    const d = Math.hypot(dx, dy);
    const mind = Math.max(rect.width, rect.height) + 10;
    const safe = Math.max(rect.width, rect.height) + 25;
    if (d  safe) {
        const v = 2;
        const offset = Math.hypot(tx, ty);
        const factor = Math.min(v / offset, 1);
        if (offset > 0) {
            tx -= tx * factor;
            ty -= ty * factor;
        }
    }
    accept.style.transform = `translate(${tx}px, ${ty}px)`;
}, 1);
```

**Expected:** [...] I Accept [...] [...] const accept = document.getElementById("accept"); document.body.addEventListener("touchstart", (e) => { document.body.innerHTML = "NO TOUCHING ALLOWED"; }); let tx = 0; let ty = 0; let mx = 0; let my = 0; window.addEventListener("mousemove", function (e) { mx = e.clientX; my = e.clientY; }); setInterval(function () { const rect = accept.getBoundingClientRect(); const cx = rect.x + rect.width / 2; const cy = rect.y + rect.height / 2; const dx = mx - cx; const dy = my - 

### 3. Enumeration (command 3)

Index page: In here, we can see that there's a button called "I Accept". However, when my cursor gets closer to the button, the button goes away from my cursor: Hmm... Why? Well, if you view the source by using key Ctrl + U, you can see some JavaScript code: More specifically, take a look at the following JavaScript code: First, get the element with id accept by using DOM (Document Object Model) method getElementById(). Then, the JavaScript adds an event called touchstart to that button. When th

```bash
let width = window.innerWidth;
let height = window.innerHeight;
setInterval(function() {
    if (window.innerHeight !== height || window.innerWidth !== width) {
        document.body.innerHTML = "NO CONSOLE ALLOWED";
        height = window.innerHeight;
        width = window.innerWidth;
    }
}, 10);
```

**Expected:** [...] I Accept [...] [...] const accept = document.getElementById("accept"); document.body.addEventListener("touchstart", (e) => { document.body.innerHTML = "NO TOUCHING ALLOWED"; }); let tx = 0; let ty = 0; let mx = 0; let my = 0; window.addEventListener("mousemove", function (e) { mx = e.clientX; my = e.clientY; }); setInterval(function () { const rect = accept.getBoundingClientRect(); const cx = rect.x + rect.width / 2; const cy = rect.y + rect.height / 2; const dx = mx - cx; const dy = my - 

### 4. Get the Flag

Now, in Firefox, you can open the browser console via hitting F12: As expected, our current window size has been changed when the browser console appeared. However, when we refresh the page, our body HTML won't change to NO CONSOLE ALLOWED: Now, we can click the accept button with JavaScript code! But before we do that, let's try to understand what will happen when we click that button. During view the index page's source page, there's another JavaScript file has been loaded: Oh boy... It's obfu Documented artifact:

### 5. Get the Flag (command 2)

Now, in Firefox, you can open the browser console via hitting F12: As expected, our current window size has been changed when the browser console appeared. However, when we refresh the page, our body HTML won't change to NO CONSOLE ALLOWED: Now, we can click the accept button with JavaScript code! But before we do that, let's try to understand what will happen when we click that button. During view the index page's source page, there's another JavaScript file has been loaded: Oh boy... It's obfu

```bash
accept.click()
```

## Placeholders to review

`TOUCHING`, `ALLOWED`, `CONSOLE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

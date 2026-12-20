# terms-and-conditions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-18CED779F6C3019E`
> Repository: siunam321/CTF-Writeups
> Original path: LA-CTF-2024/web/terms-and-conditions/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/LA-CTF-2024/web/terms-and-conditions/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** LA CTF 2024
**Difficulty:** 

## Description

771 solves / 106 points Author: aplet123 Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

771 solves / 106 points Author: aplet123 Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for terms-and-conditions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)
- Get the Flag

## Tools

file

## Phases

### enumeration: Enumeration

Index page: In here, we can see that there's a button called "I Accept". However, when my cursor gets closer to the button, the button goes away from my cursor: Hmm... Why? Well, if you view the source by using key Ctrl + U, you can see some JavaScript code: More specifically, take a look at the following JavaScript code: First, get the element with id accept by using DOM (Document Object Model) method getElementById(). Then, the JavaScript adds an event called touchstart to that button. When th

```javascript
const accept = document.getElementById("accept");
document.body.addEventListener("touchstart", (e) => {
    document.body.innerHTML = "NO TOUCHING ALLOWED";
});
```

**Expected:** [...]
            I Accept
        [...]
        
        [...]
        
            const accept = document.getElementById("accept");
            document.body.addEventListener("touchstart", (e) => {
                document.body.innerHTML = "NO TOUCHING ALLOWED";
            });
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
                const mind

### enumeration: Enumeration (command 2)

Index page: In here, we can see that there's a button called "I Accept". However, when my cursor gets closer to the button, the button goes away from my cursor: Hmm... Why? Well, if you view the source by using key Ctrl + U, you can see some JavaScript code: More specifically, take a look at the following JavaScript code: First, get the element with id accept by using DOM (Document Object Model) method getElementById(). Then, the JavaScript adds an event called touchstart to that button. When th

```javascript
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

**Expected:** [...]
            I Accept
        [...]
        
        [...]
        
            const accept = document.getElementById("accept");
            document.body.addEventListener("touchstart", (e) => {
                document.body.innerHTML = "NO TOUCHING ALLOWED";
            });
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
                const mind

### enumeration: Enumeration (command 3)

Index page: In here, we can see that there's a button called "I Accept". However, when my cursor gets closer to the button, the button goes away from my cursor: Hmm... Why? Well, if you view the source by using key Ctrl + U, you can see some JavaScript code: More specifically, take a look at the following JavaScript code: First, get the element with id accept by using DOM (Document Object Model) method getElementById(). Then, the JavaScript adds an event called touchstart to that button. When th

```javascript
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

**Expected:** [...]
            I Accept
        [...]
        
        [...]
        
            const accept = document.getElementById("accept");
            document.body.addEventListener("touchstart", (e) => {
                document.body.innerHTML = "NO TOUCHING ALLOWED";
            });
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
                const mind

### flag_recovery: Get the Flag

Now, in Firefox, you can open the browser console via hitting F12: As expected, our current window size has been changed when the browser console appeared. However, when we refresh the page, our body HTML won't change to NO CONSOLE ALLOWED: Now, we can click the accept button with JavaScript code! But before we do that, let's try to understand what will happen when we click that button. During view the index page's source page, there's another JavaScript file has been loaded: Oh boy... It's obfu

Documented artifact:

### flag_recovery: Get the Flag (command 2)

Now, in Firefox, you can open the browser console via hitting F12: As expected, our current window size has been changed when the browser console appeared. However, when we refresh the page, our body HTML won't change to NO CONSOLE ALLOWED: Now, we can click the accept button with JavaScript code! But before we do that, let's try to understand what will happen when we click that button. During view the index page's source page, there's another JavaScript file has been loaded: Oh boy... It's obfu

```javascript
accept.click()
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `LA-CTF-2024/web/terms-and-conditions/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/LA-CTF-2024/web/terms-and-conditions/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

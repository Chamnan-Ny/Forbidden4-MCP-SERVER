# dom xss jquery hashchange

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5A2E4A56901F6C5E`
> Repository: Crypto-Cat/CTF
> Original path: web/WebSecurityAcademy/xss/dom_xss_jquery_hashchange/writeup.md
> Source: https://github.com/Crypto-Cat/CTF/blob/5fcc2f5404842fee83b43fa2dae783722e75167f/web/WebSecurityAcademy/xss/dom_xss_jquery_hashchange/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** CTF
**Difficulty:** 

## Description

https://youtu.be/JgiX3kyK8ME "DOM XSS in jQuery Selector Sink using a Hashchange Event"

## Concept

https://youtu.be/JgiX3kyK8ME "DOM XSS in jQuery Selector Sink using a Hashchange Event"

## Objective

Reproduce the documented solution for dom xss jquery hashchange and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- DOM XSS in jQuery: hashchange event
- DOM XSS in jQuery: hashchange event (command 2)
- Solution
- Solution (command 2)

## Tools

file

## Phases

### analysis: DOM XSS in jQuery: hashchange event

A potential sink to look out for is jQuery's $() selector function, which can be used to inject malicious objects into the DOM. The selector is often used conjunction with the location.hash source for animations or auto-scrolling to a particular element on the page. This behavior was often implemented using a vulnerable hashchange event handler, e.g. Recent versions of jQuery have patched this specific vulnerability by preventing the injection of HTML into a selector when the input begins with a

```js
$(window).on('hashchange', function() {
	var element = $(location.hash);
	element[0].scrollIntoView();
});
```

### analysis: DOM XSS in jQuery: hashchange event (command 2)

A potential sink to look out for is jQuery's $() selector function, which can be used to inject malicious objects into the DOM. The selector is often used conjunction with the location.hash source for animations or auto-scrolling to a particular element on the page. This behavior was often implemented using a vulnerable hashchange event handler, e.g. Recent versions of jQuery have patched this specific vulnerability by preventing the injection of HTML into a selector when the input begins with a

```js
'">
```

### exploitation: Solution

Exploring the functionality of the website, we find we are able to view posts and leave comments (comment, name, email, website). Opening DevTools (F12) on the main page and searching for "hashchange" in the inspector identifies the following script. We can ask ChatGPT to explain the code snippet because.. why not 😁 This code attaches an event listener to the "hashchange" event on the "window" object, which is triggered when the URL's hash fragment (the part of the URL after the "#" symbol) chan

```js
$(window).on('hashchange', function(){
	var post = $('section.blog-list h2:contains(' + decodeURIComponent(window.location.hash.slice(1)) + ')');
	if (post) post.get(0).scrollIntoView();
});
```

**Expected:** return "test".

### exploitation: Solution (command 2)

Exploring the functionality of the website, we find we are able to view posts and leave comments (comment, name, email, website). Opening DevTools (F12) on the main page and searching for "hashchange" in the inspector identifies the following script. We can ask ChatGPT to explain the code snippet because.. why not 😁 This code attaches an event listener to the "hashchange" event on the "window" object, which is triggered when the URL's hash fragment (the part of the URL after the "#" symbol) chan

Documented artifact:
">

**Expected:** return "test".

### exploitation: Solution (command 3)

Exploring the functionality of the website, we find we are able to view posts and leave comments (comment, name, email, website). Opening DevTools (F12) on the main page and searching for "hashchange" in the inspector identifies the following script. We can ask ChatGPT to explain the code snippet because.. why not 😁 This code attaches an event listener to the "hashchange" event on the "window" object, which is triggered when the URL's hash fragment (the part of the URL after the "#" symbol) chan

Documented artifact:
'">

**Expected:** return "test".

## Source

- Repository: `Crypto-Cat/CTF`
- Path: `web/WebSecurityAcademy/xss/dom_xss_jquery_hashchange/writeup.md`
- Commit: `5fcc2f5404842fee83b43fa2dae783722e75167f`
- URL: https://github.com/Crypto-Cat/CTF/blob/5fcc2f5404842fee83b43fa2dae783722e75167f/web/WebSecurityAcademy/xss/dom_xss_jquery_hashchange/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

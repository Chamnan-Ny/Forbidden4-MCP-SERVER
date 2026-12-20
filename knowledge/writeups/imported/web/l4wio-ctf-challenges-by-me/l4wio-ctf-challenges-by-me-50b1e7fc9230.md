# h4x0rs.space

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F1908B2A9ACB58F6`
> Repository: l4wio/CTF-challenges-by-me
> Original path: 0ctf_quals-2018/h4x0rs.space/README.md
> Source: https://github.com/l4wio/CTF-challenges-by-me/blob/9513ec38a93b785b3ba765aff3d9b18023e83b1d/0ctf_quals-2018/h4x0rs.space/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** 0 CTF Quals 2018
**Difficulty:** 

## Description

Since the document.cookie of admin is just the half, at the end you have to figure out where is the secret blog id. Run solve.py and report the result id to the admin. Notice: Admin opens incognito window each time (appcache/sw/ will be clean) opening report blog ID, thus we have to setup delay iframe loading to buy time for appcache setup, and XSS him in one-shot.

## Concept

Chrome can treat .jpg as .appcache manifest (but with restricted scope). Luckily, embed.php is in the scope.

## Objective

Reproduce the documented solution for h4x0rs.space and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- https://h4x0rs.space/blog/
- XSSI at `pad.php?callback=....
- XSSI at `pad.php?callback=....` (command 2)

## Tools

file

## Phases

### analysis: https://h4x0rs.space/blog/

Since the document.cookie of admin is just the half, at the end you have to figure out where is the secret blog id. Run solve.py and report the result id to the admin. Notice: Admin opens incognito window each time (appcache/sw/ will be clean) opening report blog ID, thus we have to setup delay iframe loading to buy time for appcache setup, and XSS him in one-shot.

Documented artifact:
I've made a blog platform let you write your secret. 
Nobody can know it since I enabled all of modern web security mechanism, is it cool, huh?

Get document. cookie of the admin.

h4x0rs.space

Hint: Every bug you found has a reason, and you may want to check some uncommon HTML5 features Also notice that, the admin is using real browser, since I found out Headless is not much real-world. GL

Hint 2: W3C defines everything, but sometimes browser developers decided to implement in their way, get the same browser to admin and test everything on it.

Hint 3: Can you make "500 Internal Server Error" from a post /blog.php/{id} ? Make it fall, the good will come. And btw, you can solve without any automatic tool. Connect all the dots.

Last Hint: CACHE

### analysis: XSSI at `pad.php?callback=....`

We can easily find out there is XSSi at pad.php, but callback parameter is filterd and can not be longer than 8 characters. To bypass it, create a blog post with title like: In solve.py, I have been using as the following: To setup ServiceWorker later then get persistent XSS (Imagine that, from now on, victim always get into your evil page, then you can silently control the pages).

```javascript
`; ... javascript ... //
```

### analysis: XSSI at `pad.php?callback=....` (command 2)

We can easily find out there is XSSi at pad.php, but callback parameter is filterd and can not be longer than 8 characters. To bypass it, create a blog post with title like: In solve.py, I have been using as the following: To setup ServiceWorker later then get persistent XSS (Imagine that, from now on, victim always get into your evil page, then you can silently control the pages).

```javascript
`({"data":"QQ==","id":"[blog_post_id]","title":"`;onfetch=(e)=>{e.respondWith(new Response('',{headers:{'Content-Type':'text/html'}}))}//","time":"2018-04-03 12:32:00","image_type":""});
```

## Source

- Repository: `l4wio/CTF-challenges-by-me`
- Path: `0ctf_quals-2018/h4x0rs.space/README.md`
- Commit: `9513ec38a93b785b3ba765aff3d9b18023e83b1d`
- URL: https://github.com/l4wio/CTF-challenges-by-me/blob/9513ec38a93b785b3ba765aff3d9b18023e83b1d/0ctf_quals-2018/h4x0rs.space/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

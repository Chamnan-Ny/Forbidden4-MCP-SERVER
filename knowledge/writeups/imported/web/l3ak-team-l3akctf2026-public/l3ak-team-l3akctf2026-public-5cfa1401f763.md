# Get The Flag Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3EE23B9ED211B985`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: web/get-the-flag/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/web/get-the-flag/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `csrf`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

The flag is at /flag but it's only accessible to the admin user. We can't just visit it, the server checks our role from the database and returns "Access Denied" if we're not admin. The admin has a random 64-character password so brute force isn't an option. But there's a "Report URL" feature that makes the admin bot visit a page we control, and a /account/change-password endpoint that lets any logged-in user change their own password. If we can get the admin to hit that endpoint with a password we choose, we win. The app has CSRF protection in place. Looking at app.js, the middleware that handles this is: Every POST request needs a valid CSRF token, and without it we get a 403 back. So a pl

## Concept

The flag is at /flag but it's only accessible to the admin user. We can't just visit it, the server checks our role from the database and returns "Access Denied" if we're not admin. The admin has a random 64-character password so brute force isn't an option. But there's a "Report URL" feature that makes the admin bot visit a page we control, and a /account/change-password endpoint that lets any logged-in user change their own password. If we can get the admin to hit that endpoint with a password we choose, we win. The app has CSRF protection in place. Looking at app.js, the middleware that handles this is: Every POST request needs a valid CSRF token, and without it we get a 403 back. So a pl

## Objective

Reproduce the documented solution for Get The Flag Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Walkthrough
- Walkthrough (command 2)
- Walkthrough (command 3)

## Tools

python

## Phases

### exploitation: Walkthrough

The flag is at /flag but it's only accessible to the admin user. We can't just visit it, the server checks our role from the database and returns "Access Denied" if we're not admin. The admin has a random 64-character password so brute force isn't an option. But there's a "Report URL" feature that makes the admin bot visit a page we control, and a /account/change-password endpoint that lets any logged-in user change their own password. If we can get the admin to hit that endpoint with a password

```js
function csrfOnPostOnly(req, res, next) {
  if (req.method !== "POST") {
    return next();
  }

  if (!req.body.csrf || req.body.csrf !== req.session.csrf) {
    return res.status(403).send("Invalid CSRF token");
  }

  next();
}
```

**Expected:** returns "Access Denied" if we're not admin.

### exploitation: Walkthrough (command 2)

The flag is at /flag but it's only accessible to the admin user. We can't just visit it, the server checks our role from the database and returns "Access Denied" if we're not admin. The admin has a random 64-character password so brute force isn't an option. But there's a "Report URL" feature that makes the admin bot visit a page we control, and a /account/change-password endpoint that lets any logged-in user change their own password. If we can get the admin to hit that endpoint with a password

```js
app.use(
  methodOverride((req) => {
    if (typeof req.query._method === "string") {
      return req.query._method.toUpperCase();
    }
  })
);
```

**Expected:** returns "Access Denied" if we're not admin.

### exploitation: Walkthrough (command 3)

The flag is at /flag but it's only accessible to the admin user. We can't just visit it, the server checks our role from the database and returns "Access Denied" if we're not admin. The admin has a random 64-character password so brute force isn't an option. But there's a "Report URL" feature that makes the admin bot visit a page we control, and a /account/change-password endpoint that lets any logged-in user change their own password. If we can get the admin to hit that endpoint with a password

Documented artifact:

  
  

f.submit()

**Expected:** returns "Access Denied" if we're not admin.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `web/get-the-flag/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/web/get-the-flag/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Personal Blog — Write-up (274 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-101400B13B5550A6`
> Repository: quocbao210/UofTCTF-2026-WriteUp
> Original path: UofTCTF/Web/Personal Blog/WRITEUP.md
> Source: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Web/Personal%20Blog/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** UofTCTF
**Difficulty:** 

## Description

The app is a “private blog” where *only you* can see your posts. The real secret is an admin-only endpoint: GET /flag returns the flag only if you are logged in as admin. So the whole challenge is: become “admin” (or act as admin) long enough to read /flag.

## Concept

The app is a “private blog” where *only you* can see your posts. The real secret is an admin-only endpoint: GET /flag returns the flag only if you are logged in as admin. So the whole challenge is: become “admin” (or act as admin) long enough to read /flag.

## Objective

Reproduce the documented solution for Personal Blog — Write-up (274 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1) Admin-only flag
- 2) Sessions stored in a cookie (`sid`) that JavaScript can access
- 3) The “draft” autosave endpoint does NOT sanitize HTML
- 4) The editor renders `draftContent` with EJS *unescaped* (``)

## Tools

burpsuite, python

## Phases

### flag_recovery: 1) Admin-only flag

In web/server.js:

```js
app.get('/flag', requireLogin, (req, res) => {
  if (!req.user.isAdmin) return res.status(403).send('Admins only.');
  return res.send(FLAG);
});
```

### analysis: 2) Sessions stored in a cookie (`sid`) that JavaScript can access

Also in web/server.js: httpOnly: false means document.cookie can read and write the session cookie.

```js
function cookieOptions() {
  return { httpOnly: false, sameSite: 'Lax', path: '/' };
}
```

### analysis: 3) The “draft” autosave endpoint does NOT sanitize HTML

There are two save routes: /api/save sanitizes (safe-ish) /api/autosave does not sanitize

```js
app.post('/api/autosave', requireLogin, (req, res) => {
  // ...
  const rawContent = String(req.body.content || '');
  post.draftContent = rawContent;   // <- UNSANITIZED
  saveDb(db);
  return res.json({ ok: true });
});
```

### analysis: 4) The editor renders `draftContent` with EJS *unescaped* (``)

In web/views/editor.ejs: means “render raw HTML”. So if draftContent contains ..., the browser will run it. That gives us stored XSS (persistent JavaScript execution).

Documented artifact:

**Expected:** gives us stored XSS (persistent JavaScript execution).

### analysis: 5) Magic link bug: leaking the previous session id into `sid_prev`

In web/server.js, when you use a magic link: So if the admin is logged in (has a sid) and visits /magic/, the server will: copy the admin sid into sid_prev replace sid with a session for whoever owns the magic link Because cookies are readable, XSS can read sid_prev and steal the admin session id.

```js
const existingSid = req.cookies.sid;
if (existingSid) {
  res.cookie('sid_prev', existingSid, cookieOptions());
}
const sid = createSession(db, record.userId);
res.cookie('sid', sid, cookieOptions());
```

### analysis: Step 3 — Make the admin bot visit your magic link AND land on your editor page

Use the report feature to send the admin to: This matters because: 1. When admin hits /magic/ while logged in: sid_prev = admin_sid sid = your_user_sid 2. Then it redirects to /edit/ and your stored XSS executes.

```bash
/magic/?redirect=/edit/
```

### analysis: Step 5 — Submit the URL to the admin bot

Go to /report and submit: Wait ~5–15 seconds for the bot to run.

```bash
/magic/?redirect=/edit/
```

### flag_recovery: Step 6 — Read the flag from your post

Open: Your script saved the flag there using /api/save.

```bash
/post/
```

### analysis: 3) Store the XSS in the draft via `/api/autosave`

Open DevTools → Console while logged in, and run: If you refresh /edit/, you should see the alert (confirming stored XSS).

```js
fetch('/api/autosave', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ postId: YOUR_POST_ID, content: 'alert(1)' })
});
```

### analysis: 5) Submit the magic link to the admin bot

Submit this path to /report: Note: the HTML form uses an , so it may reject a plain path in the UI. If that happens, send the POST request manually (e.g., with Burp) or use the full URL.

```bash
/magic/?redirect=/edit/
```

### exploitation: 6) PoW bypass (fast way)

On the report page HTML you’ll see a hidden input: The server only checks the difficulty inside the challenge, not the random x. So you can forge your own with x = 0: difficulty 5000 in base64 is AAATiA== (because 5000 == 0x00001388) x = 0 bytes base64 is AA== for even difficulty, y = 0 also base64 AA== Send: pow_challenge = s.AAATiA==.AA== pow_solution = s.AA== Then submit the report.

Documented artifact:

### analysis: 7) Read your post

After the bot visits, open: and the flag should be saved there.

```bash
/post/
```

## Source

- Repository: `quocbao210/UofTCTF-2026-WriteUp`
- Path: `UofTCTF/Web/Personal Blog/WRITEUP.md`
- Commit: `2fa6a29f1e60a85bdb174d9b7f10e5648166675d`
- URL: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Web/Personal%20Blog/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

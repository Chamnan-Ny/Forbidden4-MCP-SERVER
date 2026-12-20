# Memo-ry

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-47689FD6D7573D77`
> Repository: siunam321/CTF-Writeups
> Original path: PUCTF-2025/web/Memo-ry/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/PUCTF-2025/web/Memo-ry/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** PUCTF 2025
**Difficulty:** 

## Description

Author: @siunam 1 solves / 500 points Intended difficulty: Hard

## Concept

Author: @siunam 1 solves / 500 points Intended difficulty: Hard

## Objective

Reproduce the documented solution for Memo-ry and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Source Code Review
- Flawed Authorization Check
- Flawed Authorization Check (command 2)
- Flawed Authorization Check (command 3)

## Tools

python, file, docker, dig

## Phases

### exploitation: Source Code Review

After having a high-level overview of this web application, we can now dig deeper into it by reading the application's source code. In this challenge, we can download a file: After reading the source code a little bit, we can know that this web application is written in JavaScript with framework Express.js. First off, where's the flag? What's our objective in this challenge? If we go to app/src/utils/database.js, we can see that the flag is inserted into table memos: As we can see, the flag is i

**Expected:** ┌[siunam♥Mercury]-(~/ctf/PUCTF-2025/Web-Exploitation/Memo-ry)-[2025.05.01|12:54:37(HKT)]
└> file Memo-ry.tar.gz                
Memo-ry.tar.gz: gzip compressed data, from Unix, original size modulo 2^32 645120
┌[siunam♥Mercury]-(~/ctf/PUCTF-2025/Web-Exploitation/Memo-ry)-[2025.05.01|12:54:38(HKT)]
└> tar -v --extract --file Memo-ry.tar.gz                
./
./docker-compose.yml
./app/
./app/src/
./app/src/public/
./app/src/public/js/
./app/src/public/js/jquery-3.7.1.min.js
./app/src/public/js/turnstile-api.js
[...]
./app/src/utils/
./app/src/utils/database.js
./app/src/utils/helper.js
./app/Dockerfile
...
const sqlite3 = require('sqlite3');
[...]
const FLAG = process.env.FLAG || '<REDACTED_FLAG>';
const ADMIN_USERNAME = 'administrator';
[...]
function initDatabase() {
    db = new sqlite3.Database(':memory:', (err) => {
        if (err) {
            console.error(`[-] Unable to connect to the SQLite database. Please contact admin if this happened during the CTF. Error message: ${err.message}`);
            throw err;
        }
        console.log('[+] Connected to the SQLite database.');
    });
    
    db.serialize(() => {
        [...]
        db.run('CREATE TA

### analysis: Flawed Authorization Check

Hmm... Maybe there's a flaw that allows us to read arbitrary memos? Unfortunately, nope. It seems like all related code that retrieve memos has implemented authorization check. For example, in app/src/api.js, GET route /api/memo/:id, we can see that it'll first check the user's session's role is string admin: Luckily, there's a flawed authorization check in PUT route /api/memo/:id, where author and above privilege user can edit a specific memo: As we can see, it only checks the user's session's

```javascript
function getMemoById(memoId) {
    return new Promise((resolve, reject) => {
        db.get('SELECT * FROM memos WHERE id = ?', [memoId], (err, row) => {
            if (err) {
                reject(err);
            }

            resolve(row);
        });
    });
}
```

**Expected:** const router = express.Router();
[...]
router.get('/api/memo/:id', authenticationMiddleware, (req, res) => {
    if (req.session.role !== 'admin') {
        return res.json({ status: 'failed', message: 'Unauthorized' });
    }
    [...]
});
...
router.put('/api/memo/:id', authenticationMiddleware, csrf.CSRFMiddleware, async (req, res) => {
    try {
        if (req.session.role === 'guest') {
            throw new Error('Unauthorized');
        }
        [...]
    } catch (err) {
        return res.json({ status: 'failed', message: err.message });
    }
});
...
router.put('/api/memo/:id', authenticationMiddleware, csrf.CSRFMiddleware, async (req, res) => {
    try {
        [...]
        const memo = await database.getMemoById(req.params.id).catch((err) => {
            throw new Error('Internal Server Error');
        });
        if (memo === undefined) {
            throw new Error('Memo not found');
        }
        [...]
    } catch (err) {
        [...]
    }
});
...
router.put('/api/memo/:id', authenticationMiddleware, csrf.CSRFMiddleware, async (req, res) => {
    try {
        [...]
        const title = req.body.memoTitle || memo.title;
        const content = req.body.me

### analysis: Flawed Authorization Check (command 2)

Hmm... Maybe there's a flaw that allows us to read arbitrary memos? Unfortunately, nope. It seems like all related code that retrieve memos has implemented authorization check. For example, in app/src/api.js, GET route /api/memo/:id, we can see that it'll first check the user's session's role is string admin: Luckily, there's a flawed authorization check in PUT route /api/memo/:id, where author and above privilege user can edit a specific memo: As we can see, it only checks the user's session's

```javascript
function validateMemo(title, content, visibility) {
    if (!title || !content || !visibility) {
        return false;
    }
    if (typeof title !== 'string' || typeof content !== 'string' || typeof visibility !== 'string') {
        return false;
    }
    if (title.length > 255 || content.length > 255) {
        return false;
    }
    return true;
}
```

**Expected:** const router = express.Router();
[...]
router.get('/api/memo/:id', authenticationMiddleware, (req, res) => {
    if (req.session.role !== 'admin') {
        return res.json({ status: 'failed', message: 'Unauthorized' });
    }
    [...]
});
...
router.put('/api/memo/:id', authenticationMiddleware, csrf.CSRFMiddleware, async (req, res) => {
    try {
        if (req.session.role === 'guest') {
            throw new Error('Unauthorized');
        }
        [...]
    } catch (err) {
        return res.json({ status: 'failed', message: err.message });
    }
});
...
router.put('/api/memo/:id', authenticationMiddleware, csrf.CSRFMiddleware, async (req, res) => {
    try {
        [...]
        const memo = await database.getMemoById(req.params.id).catch((err) => {
            throw new Error('Internal Server Error');
        });
        if (memo === undefined) {
            throw new Error('Memo not found');
        }
        [...]
    } catch (err) {
        [...]
    }
});
...
router.put('/api/memo/:id', authenticationMiddleware, csrf.CSRFMiddleware, async (req, res) => {
    try {
        [...]
        const title = req.body.memoTitle || memo.title;
        const content = req.body.me

### analysis: Flawed Authorization Check (command 3)

Hmm... Maybe there's a flaw that allows us to read arbitrary memos? Unfortunately, nope. It seems like all related code that retrieve memos has implemented authorization check. For example, in app/src/api.js, GET route /api/memo/:id, we can see that it'll first check the user's session's role is string admin: Luckily, there's a flawed authorization check in PUT route /api/memo/:id, where author and above privilege user can edit a specific memo: As we can see, it only checks the user's session's

```javascript
function updateMemo(memoId, title, content, visibility) {
    return new Promise((resolve, reject) => {
        db.run('UPDATE memos SET title = ?, body = ?, visibility = ? WHERE id = ?', [title, content, visibility, memoId], (err) => {
            if (err) {
                reject(err);
            }

            resolve();
        });
    });
}
```

**Expected:** const router = express.Router();
[...]
router.get('/api/memo/:id', authenticationMiddleware, (req, res) => {
    if (req.session.role !== 'admin') {
        return res.json({ status: 'failed', message: 'Unauthorized' });
    }
    [...]
});
...
router.put('/api/memo/:id', authenticationMiddleware, csrf.CSRFMiddleware, async (req, res) => {
    try {
        if (req.session.role === 'guest') {
            throw new Error('Unauthorized');
        }
        [...]
    } catch (err) {
        return res.json({ status: 'failed', message: err.message });
    }
});
...
router.put('/api/memo/:id', authenticationMiddleware, csrf.CSRFMiddleware, async (req, res) => {
    try {
        [...]
        const memo = await database.getMemoById(req.params.id).catch((err) => {
            throw new Error('Internal Server Error');
        });
        if (memo === undefined) {
            throw new Error('Memo not found');
        }
        [...]
    } catch (err) {
        [...]
    }
});
...
router.put('/api/memo/:id', authenticationMiddleware, csrf.CSRFMiddleware, async (req, res) => {
    try {
        [...]
        const title = req.body.memoTitle || memo.title;
        const content = req.body.me

### analysis: Flawed CSRF Token Check

But wait, this PUT route also uses a middleware called CSRFMiddleware from app/src/middleware/csrf.js: Hmm... I wonder how does the CSRF token is being generated. Because sometimes CSRF tokens can actually treat like an authentication check. For example, on WordPress, all CSRF tokens (It's called nonce in WordPress) are binded to an action. Let's say action edit_memo's nonce can only be retrieved in an admin only page, we can't perform that action unless we have a valid nonce. Hmm... Maybe we ca

```javascript
function generateCSRFToken(action) {
    const token = <REDACTED_SECRET>;
    
    // bind the CSRF token to a specific action
    csrfTokens.set(token, action);
    return token;
}
```

**Expected:** const csrf = require('./middleware/csrf');
[...]
router.put('/api/memo/:id', authenticationMiddleware, csrf.CSRFMiddleware, async (req, res) => {
    [...]
}
...
const CHALLENGE_ORIGINS = ['http://localhost:3000'];
const REMOTE_CHALLENGE_ORIGIN = process.env.REMOTE_CHALLENGE_ORIGIN || '';
if (REMOTE_CHALLENGE_ORIGIN !== '') {
    CHALLENGE_ORIGINS.push(REMOTE_CHALLENGE_ORIGIN);
}
[...]
const CSRFMiddleware = (req, res, next) => {
    const origin = req.headers['origin'];
    if (!origin || typeof origin !== 'string') {
        return res.status(403).send('Invalid Origin header');
    }

    const isSameOrigin = CHALLENGE_ORIGINS.includes(origin);
    if (!isSameOrigin) {
        return res.status(403).send('The request must be same origin');
    }
    [...]
};
...
const csrfTokens = new Map();
[...]
const CSRFMiddleware = (req, res, next) => {
    [...]
    const token = <REDACTED_SECRET>'x-csrf-token'];
    const action = req.headers['x-csrf-action'];

    (token || action) ? isTokenActionSet = true : isTokenActionSet = false;
    (csrfTokens.has(token) && csrfTokens.get(token) === action) ? isTokenValid = true : isTokenValid = false;
    if (!isTokenActionSet || !isTokenValid) {

### analysis: Flawed CSRF Token Check (command 2)

But wait, this PUT route also uses a middleware called CSRFMiddleware from app/src/middleware/csrf.js: Hmm... I wonder how does the CSRF token is being generated. Because sometimes CSRF tokens can actually treat like an authentication check. For example, on WordPress, all CSRF tokens (It's called nonce in WordPress) are binded to an action. Let's say action edit_memo's nonce can only be retrieved in an admin only page, we can't perform that action unless we have a valid nonce. Hmm... Maybe we ca

```javascript
const TEMP_MEMO_CSRF_ACTION = 'memo_all'; // TODO: generate different CSRF token based on the action
```

**Expected:** const csrf = require('./middleware/csrf');
[...]
router.put('/api/memo/:id', authenticationMiddleware, csrf.CSRFMiddleware, async (req, res) => {
    [...]
}
...
const CHALLENGE_ORIGINS = ['http://localhost:3000'];
const REMOTE_CHALLENGE_ORIGIN = process.env.REMOTE_CHALLENGE_ORIGIN || '';
if (REMOTE_CHALLENGE_ORIGIN !== '') {
    CHALLENGE_ORIGINS.push(REMOTE_CHALLENGE_ORIGIN);
}
[...]
const CSRFMiddleware = (req, res, next) => {
    const origin = req.headers['origin'];
    if (!origin || typeof origin !== 'string') {
        return res.status(403).send('Invalid Origin header');
    }

    const isSameOrigin = CHALLENGE_ORIGINS.includes(origin);
    if (!isSameOrigin) {
        return res.status(403).send('The request must be same origin');
    }
    [...]
};
...
const csrfTokens = new Map();
[...]
const CSRFMiddleware = (req, res, next) => {
    [...]
    const token = <REDACTED_SECRET>'x-csrf-token'];
    const action = req.headers['x-csrf-action'];

    (token || action) ? isTokenActionSet = true : isTokenActionSet = false;
    (csrfTokens.has(token) && csrfTokens.get(token) === action) ? isTokenValid = true : isTokenValid = false;
    if (!isTokenActionSet || !isTokenValid) {

### analysis: Flawed CSRF Token Check (command 3)

But wait, this PUT route also uses a middleware called CSRFMiddleware from app/src/middleware/csrf.js: Hmm... I wonder how does the CSRF token is being generated. Because sometimes CSRF tokens can actually treat like an authentication check. For example, on WordPress, all CSRF tokens (It's called nonce in WordPress) are binded to an action. Let's say action edit_memo's nonce can only be retrieved in an admin only page, we can't perform that action unless we have a valid nonce. Hmm... Maybe we ca

```javascript
router.get('/profile', authenticationMiddleware, (req, res) => {
    const csrfToken = csrf.generateCSRFToken(TEMP_MEMO_CSRF_ACTION);
    return res.render('profile', {
        nonce: res.locals.cspNonce,
        username: req.session.username,
        role: req.session.role,
        csrfToken,
        csrfAction: TEMP_MEMO_CSRF_ACTION
    });
});
```

**Expected:** const csrf = require('./middleware/csrf');
[...]
router.put('/api/memo/:id', authenticationMiddleware, csrf.CSRFMiddleware, async (req, res) => {
    [...]
}
...
const CHALLENGE_ORIGINS = ['http://localhost:3000'];
const REMOTE_CHALLENGE_ORIGIN = process.env.REMOTE_CHALLENGE_ORIGIN || '';
if (REMOTE_CHALLENGE_ORIGIN !== '') {
    CHALLENGE_ORIGINS.push(REMOTE_CHALLENGE_ORIGIN);
}
[...]
const CSRFMiddleware = (req, res, next) => {
    const origin = req.headers['origin'];
    if (!origin || typeof origin !== 'string') {
        return res.status(403).send('Invalid Origin header');
    }

    const isSameOrigin = CHALLENGE_ORIGINS.includes(origin);
    if (!isSameOrigin) {
        return res.status(403).send('The request must be same origin');
    }
    [...]
};
...
const csrfTokens = new Map();
[...]
const CSRFMiddleware = (req, res, next) => {
    [...]
    const token = <REDACTED_SECRET>'x-csrf-token'];
    const action = req.headers['x-csrf-action'];

    (token || action) ? isTokenActionSet = true : isTokenActionSet = false;
    (csrfTokens.has(token) && csrfTokens.get(token) === action) ? isTokenValid = true : isTokenValid = false;
    if (!isTokenActionSet || !isTokenValid) {

### analysis: "Self" Account Takeover via Bcrypt Truncation

Wait, does the author user even exists? If so, how can we gain access as the author user? If we go to app/src/utils/database.js, we can see that there's a table call users and an author user is inserted into that table: So, yes, the author user (siunam) does exist in the database. Also, what's that weird password? In here, the author user's correct password is environment variable AUTHOR_PASSWORD or a random string if it doesn't exist. It'll then hash the password with the input |. It seems like

```javascript
function validateLoginRegister(username, password) {
    if (!username || !password) {
        return false;
    }
    if (typeof username !== 'string' || typeof password !== 'string') {
        return false;
    }
    if (!validateUsername(username)) {
        return false;
    }
    // the pipe character (|) is used in hashing the password
    if (password.includes('|')) {
        return false;
    }
    return true;
}
```

**Expected:** const utils = require('./helper');
[...]
const AUTHOR_USERNAME = process.env.AUTHOR_USERNAME || 'siunam';
[...]
const realAuthorPassword = process.env.AUTHOR_PASSWORD || utils.generateSecureRandomString(24);
const authorPassword = AUTHOR_USERNAME + '|' + realAuthorPassword;
const authorPasswordHash = utils.hashPassword(authorPassword);
[...]
function initDatabase() {
    [...]
    db.serialize(() => {
        db.run('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, password TEXT, role TEXT CHECK(role IN ("admin", "author", "guest")))');
        [...]
        db.run(`INSERT OR REPLACE INTO users (id, username, password, role) VALUES (2, '${AUTHOR_USERNAME}', '${authorPasswordHash}', 'author')`);
        [...]
    });
    [...]
}
...
const AUTHOR_USERNAME = process.env.AUTHOR_USERNAME || 'siunam';
[...]
const realAuthorPassword = process.env.AUTHOR_PASSWORD || utils.generateSecureRandomString(24);
const authorPassword = AUTHOR_USERNAME + '|' + realAuthorPassword;
const authorPasswordHash = utils.hashPassword(authorPassword);
...
const bcrypt = require('bcrypt');
[...]
const SALT_ROUND = 10;
[...]
function hashPassword(password) {
    return bcryp

### analysis: "Self" Account Takeover via Bcrypt Truncation (command 2)

Wait, does the author user even exists? If so, how can we gain access as the author user? If we go to app/src/utils/database.js, we can see that there's a table call users and an author user is inserted into that table: So, yes, the author user (siunam) does exist in the database. Also, what's that weird password? In here, the author user's correct password is environment variable AUTHOR_PASSWORD or a random string if it doesn't exist. It'll then hash the password with the input |. It seems like

```javascript
function validateUsername(username) {
    if (!username) {
        return false;
    }
    if (typeof username !== 'string') {
        return false;
    }

    return /^[a-zA-Z0-9]{4,100}$/g.test(username);
}
```

**Expected:** const utils = require('./helper');
[...]
const AUTHOR_USERNAME = process.env.AUTHOR_USERNAME || 'siunam';
[...]
const realAuthorPassword = process.env.AUTHOR_PASSWORD || utils.generateSecureRandomString(24);
const authorPassword = AUTHOR_USERNAME + '|' + realAuthorPassword;
const authorPasswordHash = utils.hashPassword(authorPassword);
[...]
function initDatabase() {
    [...]
    db.serialize(() => {
        db.run('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT, password TEXT, role TEXT CHECK(role IN ("admin", "author", "guest")))');
        [...]
        db.run(`INSERT OR REPLACE INTO users (id, username, password, role) VALUES (2, '${AUTHOR_USERNAME}', '${authorPasswordHash}', 'author')`);
        [...]
    });
    [...]
}
...
const AUTHOR_USERNAME = process.env.AUTHOR_USERNAME || 'siunam';
[...]
const realAuthorPassword = process.env.AUTHOR_PASSWORD || utils.generateSecureRandomString(24);
const authorPassword = AUTHOR_USERNAME + '|' + realAuthorPassword;
const authorPasswordHash = utils.hashPassword(authorPassword);
...
const bcrypt = require('bcrypt');
[...]
const SALT_ROUND = 10;
[...]
function hashPassword(password) {
    return bcryp

### analysis: CSPT2CSRF

If we look at the /report page, we can send an approval URL to the bot: If we take a look at the POST route /api/report, it'll call function bot from app/src/bot.js. The argument is our url parameter's value: In that bot function, it'll first launch a headless Chromium browser using library Playwright: After that, it'll go to /login and login as the author user, where CONFIG.APPURL is http://localhost:3000: Finally, it'll go to our given URL and click the "Approve" button: Hmm... It'll click the

```javascript
const title = encodeURIComponent($('#approve-memo-form input[name="title"]').val());

$.ajax({
      url: `/api/memo/${id}/approve`,
      type: 'POST',
      data: title
    });
```

**Expected:** router.post('/api/report', limit, turnstileMiddleware, async (req, res) => {
    const { url } = req.body;
    [...]
    const isBotVisitedUrl = await bot.bot(url);
    if (!isBotVisitedUrl) {
        return res.status(500).send({ error: 'Author failed to visit the URL. Or, there\'s no memo to approve.' });
    }

    return res.send({ success: 'Author successfully visited the URL.' });
});
...
const browserArgs = {
    headless: true,
    args: [
        '--disable-dev-shm-usage',
        '--disable-gpu',
        '--no-gpu',
        '--disable-default-apps',
        '--disable-translate',
        '--disable-device-discovery-notifications',
        '--disable-software-rasterizer',
        '--disable-xss-auditor'
    ],
    ignoreHTTPSErrors: true
};
[...]
module.exports = {
    [...]
    bot: async (urlToVisit) => {
        const browser = await chromium.launch(browserArgs);
        const context = await browser.newContext();
        [...]
    }
};
...
module.exports = {
    [...]
    bot: async (urlToVisit) => {
        [...]
        try {
            const page = await context.newPage();
            await page.goto(`${CONFIG.APPURL}/login`, {
                waitUntil: 'load',

### analysis: CSPT2CSRF (command 2)

If we look at the /report page, we can send an approval URL to the bot: If we take a look at the POST route /api/report, it'll call function bot from app/src/bot.js. The argument is our url parameter's value: In that bot function, it'll first launch a headless Chromium browser using library Playwright: After that, it'll go to /login and login as the author user, where CONFIG.APPURL is http://localhost:3000: Finally, it'll go to our given URL and click the "Approve" button: Hmm... It'll click the

```javascript
const title = $('#approve-memo-form input[name="title"]').val();

$.ajax({
      url: `/api/memo/${id}/approve`,
      type: 'POST',
      data: { title: title }
    });
```

**Expected:** router.post('/api/report', limit, turnstileMiddleware, async (req, res) => {
    const { url } = req.body;
    [...]
    const isBotVisitedUrl = await bot.bot(url);
    if (!isBotVisitedUrl) {
        return res.status(500).send({ error: 'Author failed to visit the URL. Or, there\'s no memo to approve.' });
    }

    return res.send({ success: 'Author successfully visited the URL.' });
});
...
const browserArgs = {
    headless: true,
    args: [
        '--disable-dev-shm-usage',
        '--disable-gpu',
        '--no-gpu',
        '--disable-default-apps',
        '--disable-translate',
        '--disable-device-discovery-notifications',
        '--disable-software-rasterizer',
        '--disable-xss-auditor'
    ],
    ignoreHTTPSErrors: true
};
[...]
module.exports = {
    [...]
    bot: async (urlToVisit) => {
        const browser = await chromium.launch(browserArgs);
        const context = await browser.newContext();
        [...]
    }
};
...
module.exports = {
    [...]
    bot: async (urlToVisit) => {
        [...]
        try {
            const page = await context.newPage();
            await page.goto(`${CONFIG.APPURL}/login`, {
                waitUntil: 'load',

### analysis: CSPT2CSRF (command 3)

If we look at the /report page, we can send an approval URL to the bot: If we take a look at the POST route /api/report, it'll call function bot from app/src/bot.js. The argument is our url parameter's value: In that bot function, it'll first launch a headless Chromium browser using library Playwright: After that, it'll go to /login and login as the author user, where CONFIG.APPURL is http://localhost:3000: Finally, it'll go to our given URL and click the "Approve" button: Hmm... It'll click the

Documented artifact:
memo_title&injected=value

**Expected:** router.post('/api/report', limit, turnstileMiddleware, async (req, res) => {
    const { url } = req.body;
    [...]
    const isBotVisitedUrl = await bot.bot(url);
    if (!isBotVisitedUrl) {
        return res.status(500).send({ error: 'Author failed to visit the URL. Or, there\'s no memo to approve.' });
    }

    return res.send({ success: 'Author successfully visited the URL.' });
});
...
const browserArgs = {
    headless: true,
    args: [
        '--disable-dev-shm-usage',
        '--disable-gpu',
        '--no-gpu',
        '--disable-default-apps',
        '--disable-translate',
        '--disable-device-discovery-notifications',
        '--disable-software-rasterizer',
        '--disable-xss-auditor'
    ],
    ignoreHTTPSErrors: true
};
[...]
module.exports = {
    [...]
    bot: async (urlToVisit) => {
        const browser = await chromium.launch(browserArgs);
        const context = await browser.newContext();
        [...]
    }
};
...
module.exports = {
    [...]
    bot: async (urlToVisit) => {
        [...]
        try {
            const page = await context.newPage();
            await page.goto(`${CONFIG.APPURL}/login`, {
                waitUntil: 'load',

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `PUCTF-2025/web/Memo-ry/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/PUCTF-2025/web/Memo-ry/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

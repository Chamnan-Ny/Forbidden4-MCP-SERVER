# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2FF5F5B80A3F3FE8`
> Repository: hackthebox/university-ctf-2025
> Original path: web/peppermintroute/README.md
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/web/peppermintroute/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

PeppermintRoute 15th December 2025 Prepared By: lordrukie Challenge Author(s): lordrukie Difficulty: Medium

## Concept

Looking at routes/index.js, we can see that the application split routes for 3 different auth level as follows: There's public routes, pilot routes, and admin routes. As most of the endpoint can only be accessed by authenticated users, we need to somehow gain access to progress further.

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Prerequisites

- Let's analyze the Dockerfile first: Looking at the Dockerfile setup, we can see that application uses supervisord as service management. Also we can see that flag are located within /root/flag.txt, alongside readflag binary with SUID set to 0. This means that we should execute this binary to obtain flag, since our running user was ctf and not root. Based on this setup, we can clearly sure that we

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Source Code Analysis
- Typedata in Javascript
- Injection Attacks
- Linux Fundamentals
- Critical & Creative Thinking

## Tools

python, file, docker, dig

## Phases

### exploitation: Analyzing the source code

As this are whitebox challenge, we can start by examine the application structure:

Documented artifact:
.
├── Dockerfile
├── app
│   ├── controllers
│   │   ├── adminController.js
│   │   ├── apiController.js
│   │   ├── authController.js
│   │   ├── fileController.js
│   │   ├── publicController.js
│   │   └── userController.js
│   ├── data
│   │   └── packages
│   │       ├── clarion.json
│   │       ├── fawn.json
│   │       ├── iridessa.json
│   │       ├── nyx.json
│   │       ├── periwinkle.json
│   │       ├── rosetta.json
│   │       ├── silvermist.json
│   │       ├── tinkerbell.json
│   │       ├── vidia.json
│   │       └── zarina.json
│   ├── init-db.js
│   ├── models
│   │   ├── Package.js
│   │   ├── Recipient.js
│   │   ├── User.js
│   │   └── mysqldb.js
│   ├── package.json
│   ├── public
│   │   ├── css
│   │   │   ├── package-detail.css
│   │   │   └── style.css
│   │   ├── images
│   │   │   ├── command-center.png
│   │   │   ├── sleigh-hangar.png
│   │   │   ├── tinselwick-portal.png
│   │   │   └── tinselwick-village.png
│   │   └── js
│   │       ├── 404.js
│   │       ├── admin-dashboard.js
│   │       ├── admin-package-detail.js
│   │       ├── admin-package-map.js
│   │       ├── admin-pilot-detail.js
│   │       ├── admin-pilots.js
│   │       ├── admin-reci

### analysis: Application Setup

Let's analyze the Dockerfile first: Looking at the Dockerfile setup, we can see that application uses supervisord as service management. Also we can see that flag are located within /root/flag.txt, alongside readflag binary with SUID set to 0. This means that we should execute this binary to obtain flag, since our running user was ctf and not root. Based on this setup, we can clearly sure that we need to get OS Command Execution in any way to be able to read the flag. Looking at supervisord.conf

```dockerfile
FROM node:24-bullseye

RUN apt-get update && apt-get install -y \
    nginx \
    supervisor \
    default-mysql-server \
    gcc \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -s /bin/bash ctf

RUN mkdir -p /var/run/mysqld && \
    chown -R mysql:mysql /var/run/mysqld && \
    chown -R mysql:mysql /var/lib/mysql

RUN mkdir -p /app/data/routes /app/data/packages /app/logs
WORKDIR /app

COPY app/ /app/

RUN npm install

COPY readflag.c /tmp/readflag.c
RUN gcc /tmp/readflag.c -o /readflag && \
    chmod 4755 /readflag && \
    chown root:root /readflag && \
    chmod u+s /readflag && \
    rm /tmp/readflag.c

COPY flag.txt /root/flag.txt
RUN chmod 600 /root/flag.txt && \
    chown root:root /root/flag.txt

RUN chown -R ctf:ctf /app

COPY config/nginx.conf /etc/nginx/nginx.conf

COPY config/supervisord.conf /etc/supervisor/conf.d/supervisord.conf

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 80

CMD ["/entrypoint.sh"]
```

**Expected:** [supervisord]
nodaemon=true
user=root
logfile=/dev/stdout
logfile_maxbytes=0
loglevel=info
pidfile=/var/run/supervisord.pid

[program:mysql]
command=/usr/bin/mysqld_safe
autostart=true
autorestart=true
user=mysql
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0
redirect_stderr=true
priority=1

[program:nginx]
command=/usr/sbin/nginx -g "daemon off;"
autostart=true
autorestart=true
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0
redirect_stderr=true
priority=3

[program:db-init]
command=/usr/local/bin/node /app/init-db.js
directory=/app
autostart=true
autorestart=false
startsecs=0
user=ctf
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0
redirect_stderr=true
environment=NODE_ENV="production",DB_HOST="127.0.0.1",DB_USER="root",DB_PASSWORD="",DB_NAME="peppermintroute"
priority=2

[program:nodejs]
command=/usr/local/bin/
...
const adminUsername = `admin_${crypto.randomBytes(16).toString('hex')}`;
const adminPassword = crypto.randomBytes(16).toString('hex');

await query(
    'INSERT INTO users (username, password, ro

### analysis: Route Analysis

Looking at routes/index.js, we can see that the application split routes for 3 different auth level as follows: There's public routes, pilot routes, and admin routes. As most of the endpoint can only be accessed by authenticated users, we need to somehow gain access to progress further.

```js
// PUBLIC ROUTES
router.get('/', publicController.getIndex);
router.get('/login', authController.getLogin);
router.post('/login', authController.postLogin);
router.get('/logout', authController.logout);
router.get('/api/user', apiController.getCurrentUser);
router.get('/api/public-stats', apiController.getPublicStats);

// USER-LEVEL (Pilots)
router.get('/api/user/dashboard-data', authController.requireAuth, authController.requireUser, apiController.getUserDashboardData);
router.get('/api/user/packages-data', authController.requireAuth, authController.requireUser, apiController.getUserPackagesData);
router.get('/api/user/package/:recipient', authController.requireAuth, authController.requireUser, apiController.getPackageDetailData);
router.get('/user/dashboard', authController.requireAuth, authController.requireUser, userController.getDashboard);
router.get('/user/packages', authController.requireAuth, authController.requireUser, userController.getPackages);
router.post('/user/packages/pickup', authController.requireAuth, authController.requireUser, userController.pickupPackage);
router.get('/user/package/:recipient', authController.requireAuth, authController.requireUser, fileController.viewPackage);
router.get('/user/packages/:recipient/download', authController.requireAuth, authController.requireUser, fileController.downloadAttachment);

// ADMIN-LEVEL
router.get('/api/admin/dashboard-data', authController.requireAuth, authController.requireAdmin, apiController.getAdminDashboardData);
router.get('/api/admin/recipients-data', authController.requireAuth, authController.requireAdmin, apiController.getRecipientsData);
router.get('/api/admin/pilots-data', authController.requireAuth, authController.requireAdmin, apiController.getPilotsData);
router.get('/api/admin/pilot/:username', authController.requireAuth, authController.requireAdmin, apiController.getPilotDetailData);
router.get('/api/admin/package/:recipient', authController.requireAuth, authController.requireAdmin, apiController.getAdminPackageDetailData);
router.get('/admin/dashboard', authController.requireAuth, authController.requireAdmin, adminController.getDashboard);
router.get('/admin/recipient-management', authController.requireAuth, authController.requireAdmin, adminController.getRecipientManagement);
router.post('/admin/recipient-management/create', authController.requireAuth, authController.requireAdmin, adminController.createRecipient);
router.get('/admin/pilots', authController.requireAuth, authController.requireAdmin, adminController.getPilots);
router.get('/admin/pilots/:username', authController.requireAuth, authController.requireAdmin, adminController.getPilotDetail);
router.get('/admin/recipients/:recipient', authController.requireAuth, authController.requireAdmin, adminController.getPackageDetail);
router.post('/admin/recipients/:recipient/create-package', authController.requireAuth, authController.requireAdmin, adminController.createPackageFromForm);
router.post('/admin/recipients/:recipient/upload', authController.requireAuth, authController.requireAdmin, upload.array('files'), adminController.uploadFiles);
router.post('/admin/recipients/:recipient/assign', authController.requireAuth, authController.requireAdmin, adminController.assignPackage);
```

### analysis: Authentication Mechanism

Looking at controllers/authController.js, we can see how authentication works: As we already know from the database initialization analysis, all credentials are randomized, so we need to find a vulnerability to bypass this authentication.

**Expected:** exports.postLogin = async (req, res) => {
    const { username, password } = req.body;

    if (username && password) {
        try {
            const results = await query(
                'SELECT * FROM users WHERE username = ? AND password = ?',
                [username, password]
            );

            if (results.length > 0) {
                const user = results[0];

                req.session.userId = user.id;
                req.session.username = user.username;
                req.session.role = user.role;

                if (user.role === 'admin') {
                    return res.redirect('/admin/dashboard');
                } else {
                    return res.redirect('/user/dashboard');
                }
            } else {
                return res.status(401).json({
                    error: 'Incorrect Username and/or Password!'
                });
            }
        } catch (error) {
            console.error('Login error:', error);
            return

### exploitation: File Upload Functionality

The file upload handler in controllers/adminController.js is particularly interesting: Notice that it uses a custom ZipParser class located in utils/zipParser.js. This is interesting because it have a comment: Let's examine this custom ZIP parser more closely.

```javascript
/*
    Created my own zip parser because I'm afraid of those supply chain attacks.
*/
```

**Expected:** exports.uploadFiles = async (req, res) => {
    try {
        const { recipient } = req.params;

        if (!req.files || req.files.length === 0) {
            return res.status(400).send('No files uploaded');
        }

        const recipientExists = await Recipient.exists(recipient);
        if (!recipientExists) {
            return res.status(404).send('Recipient not found. Please create the recipient first.');
        }

        for (const file of req.files) {
            if (file.originalname.endsWith('.zip')) {
                try {
                    const zipPath = file.path;
                    const extractDir = path.dirname(zipPath);

                    const parser = new ZipParser(zipPath);
                    const extractedFiles = parser.extractAll(extractDir);

                    for (const filePath of extractedFiles) {
                        const fileName = path.basename(filePath);
                        const fileId = crypto.randomBytes(16).toString('hex');

### analysis: Custom ZIP Parser Analysis

The utils/zipParser.js file contains a custom ZIP extraction implementation: So basically we are not allowed to create nested directory more than 3. test/abc/def/ghi are work, but test/abc/def/ghi/jkl will result in error.

```javascript
extractAll(destDir) {
    const entries = this.findEntries();
    const extractedFiles = [];

    for (const entry of entries) {
        try {
            // Prevent deeply nested directory structures
            const parts = entry.fileName.split('/').filter(p => p);
            if (parts.length > 4) {
                console.error(`Path too deep: ${entry.fileName}`);
                continue;
            }

            const fullPath = path.join(destDir, entry.fileName);

            const dir = path.dirname(fullPath);
            if (!fs.existsSync(dir)) {
                fs.mkdirSync(dir, { recursive: true });
            }

            const fileData = this.buffer.slice(entry.dataOffset, entry.dataEnd);

            let content;
            if (entry.compression === 0) {
                content = fileData;
            } else if (entry.compression === 8) {
                try {
                    content = zlib.inflateRawSync(fileData);
                } catch (e) {
                    console.error(`Failed to decompress ${entry.fileName}: ${e.message}`);
                    continue;
                }
            } else {
                console.error(`Unsupported compression method ${entry.compression} for ${entry.fileName}`);
                continue;
            }

            extractedFiles.push(fullPath);
            fs.writeFileSync(fullPath, content);

        } catch (e) {
            console.error(`Error extracting ${entry.fileName}: ${e.message}`);
        }
    }

    return extractedFiles;
}
```

### analysis: File Download Functionality

The file download handler in controllers/fileController.js: A user can download attachment that have been uploaded by admin, however the download path are limited to /app/data/uploads, which means we can't read anything outside of that directory. Also worth noticing that server uses fs.createReadStream instead of fs.readFileSync.

**Expected:** exports.downloadAttachment = async (req, res) => {
    try {
        const { fileId } = req.query;

        if (!fileId) {
            return res.status(400).json({ error: 'fileId is required' });
        }

        const fileRecord = await Package.getFileById(fileId);

        if (!fileRecord) {
            return res.status(404).json({ error: 'File not found' });
        }

        const packageResults = await query(
            'SELECT assigned_to FROM packages WHERE recipient = ?',
            [fileRecord.recipient]
        );

        if (!packageResults || packageResults.length === 0) {
            return res.status(404).json({ error: 'Package not found' });
        }

        if (packageResults[0].assigned_to !== req.session.username) {
            return res.status(403).json({ error: 'Access denied: This file is not assigned to you' });
        }

        const filePath = fileRecord.filepath;
        const resolvedFilePath = path.resolve(filePath);
        const uploadsDir = pa

### exploitation: Vulnerability #1: SQL Injection

When we first looked at the login handler in controllers/authController.js, it seemed secure at first glance: Parameterized queries, right? Should be safe from SQL injection. But here's where things get interesting. It doesn't validate the *types* of the incoming data. This vulnerability is actually documented in security research by flatt security: Finding an Unseen SQL Injection by Bypassing Escape Functions in mysqljs/mysql. The research shows how Express.js's body-parser can create nested ob

Documented artifact:
username[username]=1&password[password]=1

**Expected:** const { username, password } = req.body;

if (username && password) {
    const results = await query(
        'SELECT * FROM users WHERE username = ? AND password = ?',
        [username, password]
    );

### exploitation: Vulnerability #1: SQL Injection (command 2)

When we first looked at the login handler in controllers/authController.js, it seemed secure at first glance: Parameterized queries, right? Should be safe from SQL injection. But here's where things get interesting. It doesn't validate the *types* of the incoming data. This vulnerability is actually documented in security research by flatt security: Finding an Unseen SQL Injection by Bypassing Escape Functions in mysqljs/mysql. The research shows how Express.js's body-parser can create nested ob

```javascript
req.body = {
    username: { username: '1' },
    password: { password: '1' }
}
```

**Expected:** const { username, password } = req.body;

if (username && password) {
    const results = await query(
        'SELECT * FROM users WHERE username = ? AND password = ?',
        [username, password]
    );

### exploitation: Vulnerability #1: SQL Injection (command 3)

When we first looked at the login handler in controllers/authController.js, it seemed secure at first glance: Parameterized queries, right? Should be safe from SQL injection. But here's where things get interesting. It doesn't validate the *types* of the incoming data. This vulnerability is actually documented in security research by flatt security: Finding an Unseen SQL Injection by Bypassing Escape Functions in mysqljs/mysql. The research shows how Express.js's body-parser can create nested ob

Documented artifact:
SELECT * FROM users WHERE username = ? AND password = ?

**Expected:** const { username, password } = req.body;

if (username && password) {
    const results = await query(
        'SELECT * FROM users WHERE username = ? AND password = ?',
        [username, password]
    );

### analysis: Vulnerability #2: ZIP-Slip

The ZIP parser manually reads the ZIP file structure, finds file entries, and extracts them. It also have security check to prevent deeply nested directories: Looks secure, right? They're checking the path depth! But there's a fatal flaw... The parser only checks on *how many* path segments there are, but not with *what* those segments contain. So we can crate zip with entries of traversals filename such as ../../../beluga.js. As we can only traverse 3 directory back due to the security restrict

```javascript
extractAll(destDir) {
    const entries = this.findEntries();
    const extractedFiles = [];

    for (const entry of entries) {
        try {
            // Prevent deeply nested directory structures
            const parts = entry.fileName.split('/').filter(p => p);
            if (parts.length > 4) {
                console.error(`Path too deep: ${entry.fileName}`);
                continue;
            }

            const fullPath = path.join(destDir, entry.fileName);
            const dir = path.dirname(fullPath);
            if (!fs.existsSync(dir)) {
                fs.mkdirSync(dir, { recursive: true });
            }

            // ... decompress and write file ...
            extractedFiles.push(fullPath);
            fs.writeFileSync(fullPath, content);
        } catch (e) {
            console.error(`Error extracting ${entry.fileName}: ${e.message}`);
        }
    }

    return extractedFiles;
}
```

### analysis: Vulnerability #2: ZIP-Slip (command 2)

The ZIP parser manually reads the ZIP file structure, finds file entries, and extracts them. It also have security check to prevent deeply nested directories: Looks secure, right? They're checking the path depth! But there's a fatal flaw... The parser only checks on *how many* path segments there are, but not with *what* those segments contain. So we can crate zip with entries of traversals filename such as ../../../beluga.js. As we can only traverse 3 directory back due to the security restrict

```javascript
const fullPath = path.join('/app/data/uploads/abc123', '../../../beluga.js');
// Result: /app/beluga.js
```

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `web/peppermintroute/README.md`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/web/peppermintroute/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

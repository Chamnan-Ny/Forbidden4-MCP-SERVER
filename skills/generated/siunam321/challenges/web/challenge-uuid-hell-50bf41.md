---
id: challenge-uuid-hell-50bf41
name: uuid hell
description: Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆ 165 solves / 391 points
category: web
triggers: [uuid hell, general, la ctf 2023, uuid, hell]
tools: [curl, python, file]
artifacts: [.zip, .json]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-aa469023719b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# uuid hell

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-aa469023719b.json` (`TECH-CD8CD6A93B34577A`)
**Source validation:** `imported`

## When to use

- uuid hell
- general
- LA CTF 2023

## Steps

### 1. Enumeration

In this challenge, we can download a file: But before we look into those files, let's have a look in the home page: As you can see, we have bunch of UUIDs for admin users and regular users. Now, we can look into the downloaded files. Dockerfile: In here, we see that the web application is using Express NodeJS framework, and the flag is inside the environment variable. Let's break the server.js JavaScript source code down! In the source code, we see this: In the / route (path), if our cookie id i

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Web/uuid-hell)-[2023.02.11|16:55:39(HKT)]
└> file uuid-hell.zip
uuid-hell.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Web/uuid-hell)-[2023.02.11|16:55:40(HKT)]
└> unzip uuid-hell.zip
Archive:  uuid-hell.zip
  inflating: Dockerfile
  inflating: package-lock.json
  inflating: package.json
  inflating: server.js
```

**Expected:** function randomUUID() { return uuid.v1({'node': [0x67, 0x69, 0x6E, 0x6B, 0x6F, 0x69], 'clockseq': 0b10101001100100}); } let adminuuids = [] let useruuids = [] function isAdmin(uuid) { return adminuuids.includes(uuid); } function isUuid(uuid) { if (uuid.length != 36) { return false; } for (const c of uuid) { if (!/[-a-f0-9]/.test(c)) { return false; } } return true; } function getUsers() { let output = "Admin users:\n"; adminuuids.forEach((adminuuid) => { const hash = crypto.createHash('md5').upd

### 2. Enumeration (command 2)

In this challenge, we can download a file: But before we look into those files, let's have a look in the home page: As you can see, we have bunch of UUIDs for admin users and regular users. Now, we can look into the downloaded files. Dockerfile: In here, we see that the web application is using Express NodeJS framework, and the flag is inside the environment variable. Let's break the server.js JavaScript source code down! In the source code, we see this: In the / route (path), if our cookie id i

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Web/uuid-hell)-[2023.02.11|16:56:06(HKT)]
└> cat Dockerfile
FROM node:19-bullseye-slim
ENV NODE_ENV=production
ENV PORT=3500
ENV FLAG=<REDACTED_FLAG>

WORKDIR /app

COPY ["package.json", "package-lock.json", "./"]

RUN npm install --production

COPY server.js /app

EXPOSE 3500

CMD [ "node", "server.js"]
```

**Expected:** function randomUUID() { return uuid.v1({'node': [0x67, 0x69, 0x6E, 0x6B, 0x6F, 0x69], 'clockseq': 0b10101001100100}); } let adminuuids = [] let useruuids = [] function isAdmin(uuid) { return adminuuids.includes(uuid); } function isUuid(uuid) { if (uuid.length != 36) { return false; } for (const c of uuid) { if (!/[-a-f0-9]/.test(c)) { return false; } } return true; } function getUsers() { let output = "Admin users:\n"; adminuuids.forEach((adminuuid) => { const hash = crypto.createHash('md5').upd

### 3. Enumeration (command 3)

In this challenge, we can download a file: But before we look into those files, let's have a look in the home page: As you can see, we have bunch of UUIDs for admin users and regular users. Now, we can look into the downloaded files. Dockerfile: In here, we see that the web application is using Express NodeJS framework, and the flag is inside the environment variable. Let's break the server.js JavaScript source code down! In the source code, we see this: In the / route (path), if our cookie id i

```bash
app.post('/createadmin', (req, res) => {
    const adminid = randomUUID();
    adminuuids.push(adminid);
    res.send("Admin account created.")
});
```

**Expected:** function randomUUID() { return uuid.v1({'node': [0x67, 0x69, 0x6E, 0x6B, 0x6F, 0x69], 'clockseq': 0b10101001100100}); } let adminuuids = [] let useruuids = [] function isAdmin(uuid) { return adminuuids.includes(uuid); } function isUuid(uuid) { if (uuid.length != 36) { return false; } for (const c of uuid) { if (!/[-a-f0-9]/.test(c)) { return false; } } return true; } function getUsers() { let output = "Admin users:\n"; adminuuids.forEach((adminuuid) => { const hash = crypto.createHash('md5').upd

## Placeholders to review

`HKT`, `FROM`, `ENV`, `NODE_ENV`, `PORT`, `REDACTED_FLAG`, `WORKDIR`, `COPY`, `RUN`, `EXPOSE`, `CMD`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

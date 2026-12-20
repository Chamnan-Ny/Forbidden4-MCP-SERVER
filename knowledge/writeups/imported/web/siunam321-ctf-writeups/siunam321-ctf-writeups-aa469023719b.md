# uuid hell

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD8CD6A93B34577A`
> Repository: siunam321/CTF-Writeups
> Original path: LA-CTF-2023/Web/uuid-hell/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/LA-CTF-2023/Web/uuid-hell/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** LA CTF 2023
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆ 165 solves / 391 points

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆ 165 solves / 391 points

## Objective

Reproduce the documented solution for uuid hell and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)

## Tools

curl, python, file

## Phases

### enumeration: Enumeration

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

**Expected:** function randomUUID() {
    return uuid.v1({'node': [0x67, 0x69, 0x6E, 0x6B, 0x6F, 0x69], 'clockseq': 0b10101001100100});
}
let adminuuids = []
let useruuids = []
function isAdmin(uuid) {
    return adminuuids.includes(uuid);
}
function isUuid(uuid) {
    if (uuid.length != 36) {
        return false;
    }
    for (const c of uuid) {
        if (!/[-a-f0-9]/.test(c)) {
            return false;
        }
    }
    return true;
}

function getUsers() {
    let output = "Admin users:\n";
    adminuuids.forEach((adminuuid) => {
        const hash = crypto.createHash('md5').update("admin" + adminuuid).digest("hex");
        output += `${hash}\n`;
    });
    output += "Regular users:\n";
    useruuids.forEach((useruuid) => {
        const hash = crypto.createHash('md5').update(useruuid).digest("hex");
        output += `${hash}\n`;
    });
    return output;

}
[...]
app.get('/', (req, res) => {
    let id = req
...
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Web/uuid-hell)-[2023.02.12|14:20:52(HKT)]
└> python3 brute_force_md5_uuidv1.py
[*] Trying target: 8c78cae0-aa9c-11ed-aa64-67696e6b6f69, hashed: 9d91ed0ca14c3863

### enumeration: Enumeration (command 2)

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

**Expected:** function randomUUID() {
    return uuid.v1({'node': [0x67, 0x69, 0x6E, 0x6B, 0x6F, 0x69], 'clockseq': 0b10101001100100});
}
let adminuuids = []
let useruuids = []
function isAdmin(uuid) {
    return adminuuids.includes(uuid);
}
function isUuid(uuid) {
    if (uuid.length != 36) {
        return false;
    }
    for (const c of uuid) {
        if (!/[-a-f0-9]/.test(c)) {
            return false;
        }
    }
    return true;
}

function getUsers() {
    let output = "Admin users:\n";
    adminuuids.forEach((adminuuid) => {
        const hash = crypto.createHash('md5').update("admin" + adminuuid).digest("hex");
        output += `${hash}\n`;
    });
    output += "Regular users:\n";
    useruuids.forEach((useruuid) => {
        const hash = crypto.createHash('md5').update(useruuid).digest("hex");
        output += `${hash}\n`;
    });
    return output;

}
[...]
app.get('/', (req, res) => {
    let id = req
...
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Web/uuid-hell)-[2023.02.12|14:20:52(HKT)]
└> python3 brute_force_md5_uuidv1.py
[*] Trying target: 8c78cae0-aa9c-11ed-aa64-67696e6b6f69, hashed: 9d91ed0ca14c3863

### enumeration: Enumeration (command 3)

In this challenge, we can download a file: But before we look into those files, let's have a look in the home page: As you can see, we have bunch of UUIDs for admin users and regular users. Now, we can look into the downloaded files. Dockerfile: In here, we see that the web application is using Express NodeJS framework, and the flag is inside the environment variable. Let's break the server.js JavaScript source code down! In the source code, we see this: In the / route (path), if our cookie id i

```js
app.post('/createadmin', (req, res) => {
    const adminid = randomUUID();
    adminuuids.push(adminid);
    res.send("Admin account created.")
});
```

**Expected:** function randomUUID() {
    return uuid.v1({'node': [0x67, 0x69, 0x6E, 0x6B, 0x6F, 0x69], 'clockseq': 0b10101001100100});
}
let adminuuids = []
let useruuids = []
function isAdmin(uuid) {
    return adminuuids.includes(uuid);
}
function isUuid(uuid) {
    if (uuid.length != 36) {
        return false;
    }
    for (const c of uuid) {
        if (!/[-a-f0-9]/.test(c)) {
            return false;
        }
    }
    return true;
}

function getUsers() {
    let output = "Admin users:\n";
    adminuuids.forEach((adminuuid) => {
        const hash = crypto.createHash('md5').update("admin" + adminuuid).digest("hex");
        output += `${hash}\n`;
    });
    output += "Regular users:\n";
    useruuids.forEach((useruuid) => {
        const hash = crypto.createHash('md5').update(useruuid).digest("hex");
        output += `${hash}\n`;
    });
    return output;

}
[...]
app.get('/', (req, res) => {
    let id = req
...
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Web/uuid-hell)-[2023.02.12|14:20:52(HKT)]
└> python3 brute_force_md5_uuidv1.py
[*] Trying target: 8c78cae0-aa9c-11ed-aa64-67696e6b6f69, hashed: 9d91ed0ca14c3863

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `LA-CTF-2023/Web/uuid-hell/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/LA-CTF-2023/Web/uuid-hell/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

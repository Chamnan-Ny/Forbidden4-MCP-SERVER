---
id: challenge-nestapp-3a6c95
name: Nestapp
description: 31 solves / 328 points Difficulty: Hardcore Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★
category: web
triggers: [nestapp, jwt, pwnme 2023 8 bits]
tools: [burpsuite, python, file, docker]
artifacts: [.zip, .json, .yml]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-6dbe10f1aeaa
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Nestapp

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-6dbe10f1aeaa.json` (`TECH-F76BE9ED97307624`)
**Source validation:** `imported`

## When to use

- Nestapp
- jwt
- PwnMe 2023 8 Bits

## Steps

### 1. Enumeration

Home page: In here, we can login and create an account. Let's create an account! After logged in, it renders: "As a regular user, you can't do anything for now" Hmm... Looks like we need to escalate our privilege to admin? Burp Suite HTTP history: When we're registered or logged in, it'll responses us a JWT (JSON Web Token) as the session cookie. In the header, the JWT uses HS256 (HMAC + SHA256) algorithm. In the payload, we can see that there's a pseudo, sub claim, it's value is our username an

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Web/Nestapp)-[2023.05.07|16:51:00(HKT)]
└> file Nestapp.zip
Nestapp.zip: Zip archive data, at least v2.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Web/Nestapp)-[2023.05.07|16:51:01(HKT)]
└> unzip Nestapp.zip
Archive:  Nestapp.zip
 extracting: chall/.dockerignore
  inflating: chall/.eslintrc.js
  inflating: chall/.gitignore
  inflating: chall/.prettierrc
  inflating: chall/Dockerfile
   creating: chall/front/
  inflating: chall/front/index.html
  inflating: chall/nest-cli.json
  inflating: chall/package.json
  inflating: chall/package-lock.json
  inflating: chall/README.md
   creating: chall/src/
  inflating: chall/src/app.controller.ts
  inflating: chall/src/app.module.ts
  inflating: chall/src/app.service.ts
   creating: chall/src/auth/
  inflating: chall/src/auth/auth.module.ts
  inflating: chall/src/auth/auth.service.ts
  inflating: chall/src/auth/jwt.strategy.ts
  inflating: chall/src/auth/jwt-auth.guard.ts
  inflating: chall/src/main.ts
   creating: chall/src/users/
   creating: chall/src/users/dto/
  inflating: chall/src/users/dto/create-user.dto.ts
  inflating: chall/src/users/user.entity.ts
  inflating: chall/src/users/users.module.ts
  inflating: chall/src/users/users.service.ts
  inflating: chall/tsconfig.build.json
  inflating: chall/tsconfig.json
  inflating: docker-compose.yml
```

**Expected:** [...] import * as safeEval from 'safe-eval'; [...] @UseGuards(JwtAuthGuard) @Post('exec') executeCodeSafely(@Request() req, @Body('code') code: string) { if (req.user.pseudo === 'admin') try { const result = safeEval(code); if (!result) throw new CustomError('safeEval Failed'); return { result }; } catch (error) { return { from: error.from ? error.from(AppController) : 'Unknown error source', msg: error.message, }; } return { result: "You're not admin !", }; } [...] ... [...] @Post('auth/login')

### 2. Enumeration (command 2)

Home page: In here, we can login and create an account. Let's create an account! After logged in, it renders: "As a regular user, you can't do anything for now" Hmm... Looks like we need to escalate our privilege to admin? Burp Suite HTTP history: When we're registered or logged in, it'll responses us a JWT (JSON Web Token) as the session cookie. In the header, the JWT uses HS256 (HMAC + SHA256) algorithm. In the payload, we can see that there's a pseudo, sub claim, it's value is our username an

```python
#!/usr/bin/env python3
from hashlib import md5

if __name__ == '__main__':
    # MD5 is 128 bits long
    for i in range(0xffffffff + 1):
        plainText = str(i).encode('utf-8')
        afterHashed = md5(plainText).hexdigest()[:6]

        print(f'[*] Trying plaintext: {plainText.decode()}, after hashed: {afterHashed}', end='\r')
        if afterHashed == '6991d0':
            print('[+] MD5 hash collided!\n')
            print('[+] Target hash: 6991d0')
            print(f'[+] Before hashed: {plainText.decode()}')
            print(f'[+] After hashed: {afterHashed}')
            break
```

**Expected:** [...] import * as safeEval from 'safe-eval'; [...] @UseGuards(JwtAuthGuard) @Post('exec') executeCodeSafely(@Request() req, @Body('code') code: string) { if (req.user.pseudo === 'admin') try { const result = safeEval(code); if (!result) throw new CustomError('safeEval Failed'); return { result }; } catch (error) { return { from: error.from ? error.from(AppController) : 'Unknown error source', msg: error.message, }; } return { result: "You're not admin !", }; } [...] ... [...] @Post('auth/login')

## Placeholders to review

`HKT`, `README`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

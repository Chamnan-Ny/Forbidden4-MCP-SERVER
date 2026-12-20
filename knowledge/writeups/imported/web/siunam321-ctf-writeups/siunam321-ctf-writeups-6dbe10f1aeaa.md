# Nestapp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F76BE9ED97307624`
> Repository: siunam321/CTF-Writeups
> Original path: PwnMe-2023-8-bits/Web/Nestapp/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/PwnMe-2023-8-bits/Web/Nestapp/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** PwnMe 2023 8 Bits
**Difficulty:** 

## Description

31 solves / 328 points Difficulty: Hardcore Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Concept

31 solves / 328 points Difficulty: Hardcore Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Objective

Reproduce the documented solution for Nestapp and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)

## Tools

burpsuite, python, file, docker

## Phases

### enumeration: Enumeration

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

**Expected:** [...]
import * as safeEval from 'safe-eval';
[...]
  @UseGuards(JwtAuthGuard)
  @Post('exec')
  executeCodeSafely(@Request() req, @Body('code') code: string) {
    if (req.user.pseudo === 'admin')
      try {
        const result = safeEval(code);
        if (!result) throw new CustomError('safeEval Failed');
        return { result };
      } catch (error) {
        return {
          from: error.from ? error.from(AppController) : 'Unknown error source',
          msg: error.message,
        };
      }
    return {
      result: "You're not admin !",
    };
  }
[...]
...
[...]
  @Post('auth/login')
  async login(@Body() payload) {
    const user = await this.authService.validate(payload);
    return this.authService.getToken(user);
  }
[...]
...
@Injectable()
export class AuthService {
[...]
  async validate(payload) {
    const user = await this.usersService.findOne(payload.pseudo);
    if (user && user.password === getReduceMd5(payload.password)) {
      return user;
    }
    throw new ForbiddenException('Invalid Informations');
  }

  getToken(payload) {
    return {
      access_token: this.jwtService.sign({
        pseudo: payload.pseudo,
        sub: payload.id,
      }),

### enumeration: Enumeration (command 2)

Home page: In here, we can login and create an account. Let's create an account! After logged in, it renders: "As a regular user, you can't do anything for now" Hmm... Looks like we need to escalate our privilege to admin? Burp Suite HTTP history: When we're registered or logged in, it'll responses us a JWT (JSON Web Token) as the session cookie. In the header, the JWT uses HS256 (HMAC + SHA256) algorithm. In the payload, we can see that there's a pseudo, sub claim, it's value is our username an

```py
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

**Expected:** [...]
import * as safeEval from 'safe-eval';
[...]
  @UseGuards(JwtAuthGuard)
  @Post('exec')
  executeCodeSafely(@Request() req, @Body('code') code: string) {
    if (req.user.pseudo === 'admin')
      try {
        const result = safeEval(code);
        if (!result) throw new CustomError('safeEval Failed');
        return { result };
      } catch (error) {
        return {
          from: error.from ? error.from(AppController) : 'Unknown error source',
          msg: error.message,
        };
      }
    return {
      result: "You're not admin !",
    };
  }
[...]
...
[...]
  @Post('auth/login')
  async login(@Body() payload) {
    const user = await this.authService.validate(payload);
    return this.authService.getToken(user);
  }
[...]
...
@Injectable()
export class AuthService {
[...]
  async validate(payload) {
    const user = await this.usersService.findOne(payload.pseudo);
    if (user && user.password === getReduceMd5(payload.password)) {
      return user;
    }
    throw new ForbiddenException('Invalid Informations');
  }

  getToken(payload) {
    return {
      access_token: this.jwtService.sign({
        pseudo: payload.pseudo,
        sub: payload.id,
      }),

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `PwnMe-2023-8-bits/Web/Nestapp/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/PwnMe-2023-8-bits/Web/Nestapp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Cookie Clicker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-61DC6363CFC10905`
> Repository: Dvd848/CTFs
> Original path: 2019_KipodAfterFree/Cookie_Clicker.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_KipodAfterFree/Cookie_Clicker.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** 2019 KipodAfterFree
**Difficulty:** 

## Description

Cookies are yummy, Can you help me rock this cookie ?

## Concept

Cookies are yummy, Can you help me rock this cookie ?

## Objective

Reproduce the documented solution for Cookie Clicker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python, john

## Phases

### exploitation: Solution

We enter the attached website and are presented with a login page containing just a username field. Proceeding as admin, we are presented with the following page: If we click the button, we arrive to a page requiring 999,999 clicks and so on. After a while, our session times out and we need to start from 1,000,000 again. Clearly, this is not the way to go. Notice that the website is powered by JWT. Let's inspect the cookie set by the server: Using this website, we can view the token's contents:

Documented artifact:

    
    
        
        
            1000000 Clicks left to retrieve the flag
        
        
    
    

    
    Powered byJWT
    
    
    Sign Outadmin

### exploitation: Solution (command 2)

We enter the attached website and are presented with a login page containing just a username field. Proceeding as admin, we are presented with the following page: If we click the button, we arrive to a page requiring 999,999 clicks and so on. After a while, our session times out and we need to start from 1,000,000 again. Clearly, this is not the way to go. Notice that the website is powered by JWT. Let's inspect the cookie set by the server: Using this website, we can view the token's contents:

```bash
root@kali:/media/sf_CTFs/kaf/Cookie_Clicker# curl -s http://ctf.kaf.sh:3020/signin -X POST -d "username=admin" -v
*   Trying {target_ip}...
* TCP_NODELAY set
* Expire in 200 ms for 4 (transfer 0x55c9fa3e9d10)
* Connected to ctf.kaf.sh ({target_ip}) port 3020 (#0)
POST /signin HTTP/1.1
Host: ctf.kaf.sh:3020
User-Agent: curl/7.64.0
Accept: */*
Content-Length: 14
Content-Type: application/x-www-form-urlencoded
>
* upload completely sent off: 14 out of 14 bytes
< HTTP/1.1 302 Found
< X-Powered-By: Express
< Set-Cookie: jwtToken=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VybmFtZSI6ImFkbWluIiwiY2xpY2tDb3VudGVyIjowLCJpYXQiOjE1NzY4NzE1NTIsImV4cCI6MTU3Njg3MTU4Mn0.vfxGfTOQfgtGr_nf5SHTnY0gT9khrtnVAvxHzb1F_tA; Path=/
< Location: /
< Vary: Accept
< Content-Type: text/plain; charset=utf-8
< Content-Length: 23
< Date: Fri, 20 Dec 2019 19:52:32 GMT
< Connection: keep-alive
<
* Connection #0 to host ctf.kaf.sh left intact
```

### exploitation: Solution (command 3)

We enter the attached website and are presented with a login page containing just a username field. Proceeding as admin, we are presented with the following page: If we click the button, we arrive to a page requiring 999,999 clicks and so on. After a while, our session times out and we need to start from 1,000,000 again. Clearly, this is not the way to go. Notice that the website is powered by JWT. Let's inspect the cookie set by the server: Using this website, we can view the token's contents:

```javascript
{
  "username": "admin",
  "clickCounter": 0,
  "iat": 1576871552,
  "exp": 1576871582
}
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_KipodAfterFree/Cookie_Clicker.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_KipodAfterFree/Cookie_Clicker.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

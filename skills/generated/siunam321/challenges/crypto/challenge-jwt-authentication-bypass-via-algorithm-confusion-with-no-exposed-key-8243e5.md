---
id: challenge-jwt-authentication-bypass-via-algorithm-confusion-with-no-exposed-key-8243e5
name: JWT authentication bypass via algorithm confusion with no exposed key
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: JWT authentication bypass via algorithm confusion with no exposed key! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆
category: crypto
triggers: [jwt authentication bypass via algorithm confusion with no ex, rsa, unknown, jwt, authentication, bypass, algorithm, confusion, exposed, key]
tools: [burpsuite, curl, python, docker, dig]
artifacts: [.json]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-28d47ae4a78a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# JWT authentication bypass via algorithm confusion with no exposed key

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-28d47ae4a78a.json` (`TECH-108AB9E91B8CB69A`)
**Source validation:** `imported`

## When to use

- JWT authentication bypass via algorithm confusion with no exposed key
- rsa
- Unknown

## Steps

### 1. Exploitation

Login as user wiener: Session cookie: Let's copy and paste that JWT string to token.dev, which an online tool that encode or decode JWT: As you can see, in the header's alg parameter, it's using an algorithm called RS256(RSA + SHA-256), which is an asymmetric algorithm. In the previous labs, we found that the session cookie is using JWT(JSON Web Token) to handle sessions. Also, in the lab's background, it said: It uses a robust RSA key pair to sign and verify tokens. However, due to implementati Documented artifact: ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/JWT] └─# curl -s https://0ab400a203a09c0fc1010de300010050.web-security-academy.net/jwks.json "Not Found" ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/JWT] └─# curl -s https://0ab400a203a09c0fc1010de300010050.web-security-academy.net/.well-known/jwks.json "Not Found"

**Expected:** eyJraWQiOiI2NDVkODViYi1kNzA2LTRkYzgtYWViZC01MGJmZTlkODcxYzciLCJhbGciOiJSUzI1NiJ9.eyJpc3MiOiJwb3J0c3dpZ2dlciIsInN1YiI6IndpZW5lciIsImV4cCI6MTY3MjA2MDQwN30.pICjo_yeJ9TARiNDvvfSC6Pq3F6X_wx6WGawtEV4hiEP2mlfVl_SnSFaGpOkEoLjZdSH8yXjD_95DKXuQxxeFMHCp5ADP6NFIWWPX1Gl0BZR5Juyyb8s0cUP4HLng9KwemY0Hm2lE7KLvZR7J0LpOgP6OH5mTSm6RQ_vLpXHiDC135EC2WEzj_qmNnu7zWqzlLodTtWJR8YO56mvnB8rUlrV2xgnOUsdEuLZhQv-v5B6WyZaKnVtFkSieea6JsaQYABNu81mJrTIqjoUcXjMEsL5959AtCBaO2G0WcfZp7STNqFvqtf73tu7cQwbaeZfmXMHoCw2dq-PNL-BRi07Lg ... 

### 2. Exploitation (command 2)

Login as user wiener: Session cookie: Let's copy and paste that JWT string to token.dev, which an online tool that encode or decode JWT: As you can see, in the header's alg parameter, it's using an algorithm called RS256(RSA + SHA-256), which is an asymmetric algorithm. In the previous labs, we found that the session cookie is using JWT(JSON Web Token) to handle sessions. Also, in the lab's background, it said: It uses a robust RSA key pair to sign and verify tokens. However, due to implementati

```bash
docker run --rm -it portswigger/sig2n
```

**Expected:** eyJraWQiOiI2NDVkODViYi1kNzA2LTRkYzgtYWViZC01MGJmZTlkODcxYzciLCJhbGciOiJSUzI1NiJ9.eyJpc3MiOiJwb3J0c3dpZ2dlciIsInN1YiI6IndpZW5lciIsImV4cCI6MTY3MjA2MDQwN30.pICjo_yeJ9TARiNDvvfSC6Pq3F6X_wx6WGawtEV4hiEP2mlfVl_SnSFaGpOkEoLjZdSH8yXjD_95DKXuQxxeFMHCp5ADP6NFIWWPX1Gl0BZR5Juyyb8s0cUP4HLng9KwemY0Hm2lE7KLvZR7J0LpOgP6OH5mTSm6RQ_vLpXHiDC135EC2WEzj_qmNnu7zWqzlLodTtWJR8YO56mvnB8rUlrV2xgnOUsdEuLZhQv-v5B6WyZaKnVtFkSieea6JsaQYABNu81mJrTIqjoUcXjMEsL5959AtCBaO2G0WcfZp7STNqFvqtf73tu7cQwbaeZfmXMHoCw2dq-PNL-BRi07Lg ... 

### 3. Exploitation (command 3)

Login as user wiener: Session cookie: Let's copy and paste that JWT string to token.dev, which an online tool that encode or decode JWT: As you can see, in the header's alg parameter, it's using an algorithm called RS256(RSA + SHA-256), which is an asymmetric algorithm. In the previous labs, we found that the session cookie is using JWT(JSON Web Token) to handle sessions. Also, in the lab's background, it said: It uses a robust RSA key pair to sign and verify tokens. However, due to implementati Documented artifact: LS0tLS1CRUdJTiBQVUJMSUMgS0VZLS0tLS0KTUlJQklqQU5CZ2txaGtpRzl3MEJBUUVGQUFPQ0FROEFNSUlCQ2dLQ0FRRUEzR2VhbHlSQVJXcjN6NXp1Y3hBMgpoeHRqeE56ck11WTU4YUJZTmR2b0RpN1pGMmIwSjF5UmxIeTZ5WjJoTGRleHNBeXlnKzVVS1FxUU8xeFgrU2JVClpNc1JDMkt0VzQ4R2ZTZVdsZTc2WWo0T3RDbkVqM24ydXNwUXVTSjlxV283RmEraiszQysyRVlwRk9NMGhTRGsKNnNOajU4bDY1U1B6NXZ1NTJ6YkFBbC9NazZ3TGIreG9BYXhkbEdBTVo0QmhoRCsxdmJVTkljSm1sYXBSUktPMApjRkw5QmxkeHdrK0o5ZmJWRTg0T0Z1R0RwbzJRTkhSRjhmZXFjTVJOUXBFV1VwbTZTTENTMjFIRjlBV0JTN0c4Cm1ORUNMR1

**Expected:** eyJraWQiOiI2NDVkODViYi1kNzA2LTRkYzgtYWViZC01MGJmZTlkODcxYzciLCJhbGciOiJSUzI1NiJ9.eyJpc3MiOiJwb3J0c3dpZ2dlciIsInN1YiI6IndpZW5lciIsImV4cCI6MTY3MjA2MDQwN30.pICjo_yeJ9TARiNDvvfSC6Pq3F6X_wx6WGawtEV4hiEP2mlfVl_SnSFaGpOkEoLjZdSH8yXjD_95DKXuQxxeFMHCp5ADP6NFIWWPX1Gl0BZR5Juyyb8s0cUP4HLng9KwemY0Hm2lE7KLvZR7J0LpOgP6OH5mTSm6RQ_vLpXHiDC135EC2WEzj_qmNnu7zWqzlLodTtWJR8YO56mvnB8rUlrV2xgnOUsdEuLZhQv-v5B6WyZaKnVtFkSieea6JsaQYABNu81mJrTIqjoUcXjMEsL5959AtCBaO2G0WcfZp7STNqFvqtf73tu7cQwbaeZfmXMHoCw2dq-PNL-BRi07Lg ... 

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

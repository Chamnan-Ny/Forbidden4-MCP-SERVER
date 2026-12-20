---
id: challenge-ssrf-via-openid-dynamic-client-registration-5b18a9
name: SSRF via OpenID dynamic client registration
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SSRF via OpenID dynamic client registration! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [ssrf via openid dynamic client registration, ssrf, unknown, openid, dynamic, client, registration]
tools: [burpsuite, file]
artifacts: [.png]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-269fd05fd096
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SSRF via OpenID dynamic client registration

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-269fd05fd096.json` (`TECH-085EECB8F801451B`)
**Source validation:** `imported`

## When to use

- SSRF via OpenID dynamic client registration
- ssrf
- Unknown

## Steps

### 1. ID token

The other main addition provided by OpenID Connect is the id_token response type. This returns a JSON web token (JWT) signed with a JSON web signature (JWS). The JWT payload contains a list of claims based on the scope that was initially requested. It also contains information about how and when the user was last authenticated by the OAuth service. The client application can use this to decide whether or not the user has been sufficiently authenticated. The main benefit of using id_token is the Documented artifact: response_type=id_token token response_type=id_token code

**Expected:** returns a JSON web token (JWT) signed with a JSON web signature (JWS).

### 2. Unprotected dynamic client registration

The OpenID specification outlines a standardized way of allowing client applications to register with the OpenID provider. If dynamic client registration is supported, the client application can register itself by sending a POST request to a dedicated /registration endpoint. The name of this endpoint is usually provided in the configuration file and documentation. In the request body, the client application submits key information about itself in JSON format. For example, it will often be requir Documented artifact: POST /openid/register HTTP/1.1 Content-Type: application/json Accept: application/json Host: oauth-authorization-server.com Authorization=<REDACTED_SECRET> <REDACTED_TOKEN> { "application_type": "web", "redirect_uris": [ "https://client-app.com/callback", "https://client-app.com/callback2" ], "client_name": "My Application", "logo_uri": "https://client-app.com/logo.png", "token_endpoint_auth_method": "client_secret_basic", "jwks_uri": "https://client-app.com/my_public_keys.

**Expected:** { [...] "jwks_uri": "https://oauth-0a2400cc04337b2fc038f7ce02e90099.oauth-server.net/jwks", "registration_endpoint": "https://oauth-0a2400cc04337b2fc038f7ce02e90099.oauth-server.net/reg", [...] }

### 3. Unprotected dynamic client registration (command 2)

The OpenID specification outlines a standardized way of allowing client applications to register with the OpenID provider. If dynamic client registration is supported, the client application can register itself by sending a POST request to a dedicated /registration endpoint. The name of this endpoint is usually provided in the configuration file and documentation. In the request body, the client application submits key information about itself in JSON format. For example, it will often be requir Documented artifact: POST /reg HTTP/1.1 Host: oauth-0a2400cc04337b2fc038f7ce02e90099.oauth-server.net Content-Type: application/json Content-Length: 63 { "redirect_uris": [ "https://test.com" ] }

**Expected:** { [...] "jwks_uri": "https://oauth-0a2400cc04337b2fc038f7ce02e90099.oauth-server.net/jwks", "registration_endpoint": "https://oauth-0a2400cc04337b2fc038f7ce02e90099.oauth-server.net/reg", [...] }

### 4. Unprotected dynamic client registration (command 3)

The OpenID specification outlines a standardized way of allowing client applications to register with the OpenID provider. If dynamic client registration is supported, the client application can register itself by sending a POST request to a dedicated /registration endpoint. The name of this endpoint is usually provided in the configuration file and documentation. In the request body, the client application submits key information about itself in JSON format. For example, it will often be requir Documented artifact: POST /reg HTTP/1.1 Host: oauth-0a2400cc04337b2fc038f7ce02e90099.oauth-server.net Content-Type: application/json Content-Length: 137 { "redirect_uris": [ "https://test.com" ], "logo_uri": "https://lti04hljv02z1dqgkryt8r22htnkbbz0.oastify.com" }

**Expected:** { [...] "jwks_uri": "https://oauth-0a2400cc04337b2fc038f7ce02e90099.oauth-server.net/jwks", "registration_endpoint": "https://oauth-0a2400cc04337b2fc038f7ce02e90099.oauth-server.net/reg", [...] }

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

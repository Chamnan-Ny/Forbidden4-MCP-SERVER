---
id: challenge-oauth-to-account-takeover-b15bcd
name: OAuth to Account takeover
description: OAuth offers various versions, with foundational insights accessible at OAuth 2.0 documentation. This discussion primarily centers on the widely used OAuth 2.0 authorization code grant type, providing an authorization framework that enables an application to access or perform actions on a user's account in another application (the authorization server). Consider a hypothetical website _https://example.com_, designed to showcase all your social media posts, including private ones. To achieve this, OAuth 2.0 is employed. _https://example.com_ will request your permission to access your social me
category: web
triggers: [oauth to account takeover, xss, unknown, oauth, account, takeover]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-e4b47482cd8c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OAuth to Account takeover

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-e4b47482cd8c.json` (`TECH-FADDBFE1221E2D79`)
**Source validation:** `imported`

## When to use

- OAuth to Account takeover
- xss
- Unknown

## Steps

### 1. Flow

The actual OAuth flow proceeds as follows: 1. You navigate to https://example.com and select the “Integrate with Social Media” button. 2. The site then sends a request to https://socialmedia.com asking for your authorization to let https://example.com’s application access your posts. The request is structured as: 3. You are then presented with a consent page. 4. Following your approval, Social Media sends a response to the redirect_uri with the code and state parameters: 5. https://example.com u Documented artifact: https://socialmedia.com/auth ?response_type=code &client_id=example_clientId &redirect_uri=https%3A%2F%2Fexample.com%2Fcallback &scope=readPosts &state=randomString123

### 2. Flow (command 2)

The actual OAuth flow proceeds as follows: 1. You navigate to https://example.com and select the “Integrate with Social Media” button. 2. The site then sends a request to https://socialmedia.com asking for your authorization to let https://example.com’s application access your posts. The request is structured as: 3. You are then presented with a consent page. 4. Following your approval, Social Media sends a response to the redirect_uri with the code and state parameters: 5. https://example.com u Documented artifact: https://example.com?code=uniqueCode123&state=randomString123

### 3. Flow (command 3)

The actual OAuth flow proceeds as follows: 1. You navigate to https://example.com and select the “Integrate with Social Media” button. 2. The site then sends a request to https://socialmedia.com asking for your authorization to let https://example.com’s application access your posts. The request is structured as: 3. You are then presented with a consent page. 4. Following your approval, Social Media sends a response to the redirect_uri with the code and state parameters: 5. https://example.com u Documented artifact: POST /oauth/access_token Host: socialmedia.com ...{"client_id": "example_clientId", "client_secret": "example_clientSecret", "code": "uniqueCode123", "grant_type": "authorization_code"}

### 4. XSS in redirect implementation

As mentioned in this bug bounty report https://blog.dixitaditya.com/2021/11/19/account-takeover-chain.html it might be possible that the redirect URL is being reflected in the response of the server after the user authenticates, being vulnerable to XSS. Possible payload to test: Documented artifact: https://app.victim.com/login?redirectUrl=https://app.victim.com/dashboardtest

### 5. Client Secret Bruteforce

You can try to bruteforce the client\_secret of a service provider with the identity provider in order to be try to steal accounts.\ The request to BF may look similar to: Documented artifact: POST /token HTTP/1.1 content-type: application/x-www-form-urlencoded host: {target_ip}:3000 content-length: 135 Connection: close code=77515&redirect_uri=http%3A%2F%2F10.10.10.10%3A3000%2Fcallback&grant_type=authorization_code&client_id=public_client_id&client_secret=[bruteforce]

### 6. AWS Cognito

In this bug bounty report: https://security.lauritz-holtmann.de/advisories/flickr-account-takeover/ you can see that the token that AWS Cognito gives back to the user might have enough permissions to overwrite the user data. Therefore, if you can change the user email for a different user email, you might be able to take over others accounts. For more detailed info about how to abuse AWS cognito check: {% embed url="https://cloud.hacktricks.xyz/pentesting-cloud/aws-pentesting/aws-unauthenticated

```bash
# Read info of the user
aws cognito-idp get-user --region us-east-1 --access-token eyJraWQiOiJPVj[...]

# Change email address
aws cognito-idp update-user-attributes --region us-east-1 --access-token eyJraWQ[...] --user-attributes Name=email,Value=imaginary@flickr.com
{
    "CodeDeliveryDetailsList": [
        {
            "Destination": "i***@f***.com",
            "DeliveryMedium": "EMAIL",
            "AttributeName": "email"
        }
    ]
}
```

## Placeholders to review

`EMAIL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

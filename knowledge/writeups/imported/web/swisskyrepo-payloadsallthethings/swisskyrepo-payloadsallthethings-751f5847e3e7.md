# Open URL Redirect

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-096D3F92C5379485`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: Open Redirect/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Open%20Redirect/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Methodology HTTP Redirection Status Code Redirect Methods Path-based Redirects JavaScript-based Redirects Common Query Parameters Filter Bypass Labs References

## Concept

Methodology HTTP Redirection Status Code Redirect Methods Path-based Redirects JavaScript-based Redirects Common Query Parameters Filter Bypass Labs References

## Objective

Reproduce the documented solution for Open URL Redirect and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Methodology
- JavaScript-based Redirects
- Common Query Parameters

## Phases

### analysis: Methodology

An open redirect vulnerability occurs when a web application or server uses unvalidated, user-supplied input to redirect users to other sites. This can allow an attacker to craft a link to the vulnerable site which redirects to a malicious site of their choosing. Attackers can leverage this vulnerability in phishing campaigns, session theft, or forcing a user to perform an action without their consent. Example: A web application has a feature that allows users to click on a link and be automatic

```bash
https://example.com/redirect?url=https://userpreferredsite.com
```

### analysis: JavaScript-based Redirects

If the application uses JavaScript for redirects, attackers may manipulate script variables: Example: Payload: ?redirectTo=http://malicious.com

```js
var redirectTo = "http://trusted.com";
window.location = redirectTo;
```

### analysis: Common Query Parameters

Perform the documented Common Query Parameters step.

```bash
?checkout_url={payload}
?continue={payload}
?dest={payload}
?destination={payload}
?go={payload}
?image_url={payload}
?next={payload}
?redir={payload}
?redirect_uri={payload}
?redirect_url={payload}
?redirect={payload}
?return_path={payload}
?return_to={payload}
?return={payload}
?returnTo={payload}
?rurl={payload}
?target={payload}
?url={payload}
?view={payload}
/{payload}
/redirect/{payload}
```

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `Open Redirect/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Open%20Redirect/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

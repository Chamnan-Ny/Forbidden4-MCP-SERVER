# Exploiting server-side parameter pollution in a REST URL

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F53C07A9B517109`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/API-Testing/API-5/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/API-Testing/API-5/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting server-side parameter pollution in a REST URL! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting server-side parameter pollution in a REST URL! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting server-side parameter pollution in a REST URL and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)
- Exploitation

## Tools

burpsuite, strings, file

## Phases

### enumeration: Enumeration

Login page: In here, we can reset an account's password via the "Forgot password?" link. We can try to submit a random username: Burp Suite HTTP history: When we clicked the "Submit" button, it'll send a POST request to /forgot-password with parameter csrf and username. After that, if the username is invalid, it'll respond "The provided username \"foobar\" does not exist". In this endpoint, we can test for server-side parameter pollution on the username parameter. After some trials and errors, I

Documented artifact:
POST /forgot-password HTTP/2

csrf=jzd7KrpvqB9nYMaDfeD9faWWUgNf8jBh&username=foobar%23

### enumeration: Enumeration (command 2)

Login page: In here, we can reset an account's password via the "Forgot password?" link. We can try to submit a random username: Burp Suite HTTP history: When we clicked the "Submit" button, it'll send a POST request to /forgot-password with parameter csrf and username. After that, if the username is invalid, it'll respond "The provided username \"foobar\" does not exist". In this endpoint, we can test for server-side parameter pollution on the username parameter. After some trials and errors, I

```bash
/api/users/123
```

### enumeration: Enumeration (command 3)

Login page: In here, we can reset an account's password via the "Forgot password?" link. We can try to submit a random username: Burp Suite HTTP history: When we clicked the "Submit" button, it'll send a POST request to /forgot-password with parameter csrf and username. After that, if the username is invalid, it'll respond "The provided username \"foobar\" does not exist". In this endpoint, we can test for server-side parameter pollution on the username parameter. After some trials and errors, I

Documented artifact:
GET /edit_profile.php?name=peter

### exploitation: Exploitation

Armed with above information, we can try to perform path traversal to reset password on account administrator: Which the server-side request may resulted in: And after path normalization, it should be resolved to this: Let's try that! Nice! We can trigger a reset password on account administrator via path traversal! Now, what if I traverse back to the root of the path (/)? Hmm... Looks like it returned HTTP status 404 Not Found. Also, when the internal API accessed an invalid endpoint, it also s

Documented artifact:
csrf=jzd7KrpvqB9nYMaDfeD9faWWUgNf8jBh&username=foobar%2f..%2fadministrator

**Expected:** let forgotPwdReady = (callback) => {
    if (document.readyState !== "loading") callback();
    else document.addEventListener("DOMContentLoaded", callback);
}
[...]
forgotPwdReady(() => {
    const queryString = window.location.search;
    const urlParams = new URLSearchParams(queryString);
    const resetToken = urlParams.get('reset-token');
    if (resetToken)
    {
        window.location.href = `/forgot-password?passwordResetToken=${resetToken}`;
    }
    else
    {
        const forgotPasswordBtn = document.getElementById("forgot-password-btn");
        forgotPasswordBtn.addEventListener("click", displayMsg);
    }
});

### exploitation: Exploitation (command 2)

Armed with above information, we can try to perform path traversal to reset password on account administrator: Which the server-side request may resulted in: And after path normalization, it should be resolved to this: Let's try that! Nice! We can trigger a reset password on account administrator via path traversal! Now, what if I traverse back to the root of the path (/)? Hmm... Looks like it returned HTTP status 404 Not Found. Also, when the internal API accessed an invalid endpoint, it also s

Documented artifact:
GET /api/users/foobar/../administrator/email

**Expected:** let forgotPwdReady = (callback) => {
    if (document.readyState !== "loading") callback();
    else document.addEventListener("DOMContentLoaded", callback);
}
[...]
forgotPwdReady(() => {
    const queryString = window.location.search;
    const urlParams = new URLSearchParams(queryString);
    const resetToken = urlParams.get('reset-token');
    if (resetToken)
    {
        window.location.href = `/forgot-password?passwordResetToken=${resetToken}`;
    }
    else
    {
        const forgotPasswordBtn = document.getElementById("forgot-password-btn");
        forgotPasswordBtn.addEventListener("click", displayMsg);
    }
});

### exploitation: Exploitation (command 3)

Armed with above information, we can try to perform path traversal to reset password on account administrator: Which the server-side request may resulted in: And after path normalization, it should be resolved to this: Let's try that! Nice! We can trigger a reset password on account administrator via path traversal! Now, what if I traverse back to the root of the path (/)? Hmm... Looks like it returned HTTP status 404 Not Found. Also, when the internal API accessed an invalid endpoint, it also s

Documented artifact:
GET /api/users/administrator/email

**Expected:** let forgotPwdReady = (callback) => {
    if (document.readyState !== "loading") callback();
    else document.addEventListener("DOMContentLoaded", callback);
}
[...]
forgotPwdReady(() => {
    const queryString = window.location.search;
    const urlParams = new URLSearchParams(queryString);
    const resetToken = urlParams.get('reset-token');
    if (resetToken)
    {
        window.location.href = `/forgot-password?passwordResetToken=${resetToken}`;
    }
    else
    {
        const forgotPasswordBtn = document.getElementById("forgot-password-btn");
        forgotPasswordBtn.addEventListener("click", displayMsg);
    }
});

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/API-Testing/API-5/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/API-Testing/API-5/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Exploiting server-side parameter pollution in a query string

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-019126E07C2EABF5`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/API-Testing/API-4/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/API-Testing/API-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `csrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting server-side parameter pollution in a query string! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting server-side parameter pollution in a query string! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting server-side parameter pollution in a query string and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

burpsuite, strings, file

## Phases

### enumeration: Enumeration

Login page: In here, we can login as an user by entering the username and password field and click the "Log in" button. We can also go to the "Forgot password?" link to reset an account's password: We can try to enter a random username and click the "Submit" button: Burp Suite HTTP history: When we clicked the "Submit" button, it'll send a POST request to /forgot-password with parameter csrf and username. Now, what if we enter a valid username, like administrator? Hmm... Looks like it'll send an

Documented artifact:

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
        window.location.href = `/forgot-password?reset_token=${resetToken}`;
    }
    else
    {
        const forgotPasswordBtn = document.getElementById("forgot-password-btn");
        forgotPasswordBtn.addEventListener("click", displayMsg);
    }
});

### exploitation: Exploitation

Some systems contain internal APIs that aren't directly accessible from the internet. Server-side parameter pollution occurs when a website embeds user input in a server-side request to an internal API without adequate encoding. This means that an attacker may be able to manipulate or inject parameters, which may enable them to, for example: Override existing parameters. Modify the application behavior. Access unauthorized data. We can test any user input for any kind of parameter pollution. For

Documented artifact:
GET /forgot-password?reset_token=0123456789abcdef

### exploitation: Exploitation (command 2)

Some systems contain internal APIs that aren't directly accessible from the internet. Server-side parameter pollution occurs when a website embeds user input in a server-side request to an internal API without adequate encoding. This means that an attacker may be able to manipulate or inject parameters, which may enable them to, for example: Override existing parameters. Modify the application behavior. Access unauthorized data. We can test any user input for any kind of parameter pollution. For

Documented artifact:
GET /api/resetPassword?reset_token=0123456789abcdef&username=wiener

### exploitation: Exploitation (command 3)

Some systems contain internal APIs that aren't directly accessible from the internet. Server-side parameter pollution occurs when a website embeds user input in a server-side request to an internal API without adequate encoding. This means that an attacker may be able to manipulate or inject parameters, which may enable them to, for example: Override existing parameters. Modify the application behavior. Access unauthorized data. We can test any user input for any kind of parameter pollution. For

Documented artifact:
GET /forgot-password?reset_token=0123456789abcdef%23foo

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/API-Testing/API-4/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/API-Testing/API-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

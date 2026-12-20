# Exploiting clickjacking vulnerability to trigger DOM-based XSS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96F8A0545D3B0916`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Clickjacking/Clickjacking-4/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Clickjacking/Clickjacking-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting clickjacking vulnerability to trigger DOM-based XSS! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting clickjacking vulnerability to trigger DOM-based XSS! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting clickjacking vulnerability to trigger DOM-based XSS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Feedback page: In here, we can submit a feedback to the back-end. Let's try to submit a test feedback: When we clicked the "Submit feedback" button, it'll display our name. View source page: /resources/js/submitFeedback.js: In here, function displayFeedbackMessage(name) looks interesting: It's using innerHTML sink (Dangerous function), and our source (user input) is directly parsed to that sink without HTML encoded, escaped, sanitized. That being said, if the back-end didn't do any in

Documented artifact:

    
    Name:
    
    Email:
    
    Subject:
    
    Message:
    
    
        Submit feedback

### exploitation: Exploitation (command 2)

Home page: Feedback page: In here, we can submit a feedback to the back-end. Let's try to submit a test feedback: When we clicked the "Submit feedback" button, it'll display our name. View source page: /resources/js/submitFeedback.js: In here, function displayFeedbackMessage(name) looks interesting: It's using innerHTML sink (Dangerous function), and our source (user input) is directly parsed to that sink without HTML encoded, escaped, sanitized. That being said, if the back-end didn't do any in

```js
document.getElementById("feedbackForm").addEventListener("submit", function(e) {
    submitFeedback(this.getAttribute("method"), this.getAttribute("action"), this.getAttribute("enctype"), this.getAttribute("personal"), new FormData(this));
    e.preventDefault();
});

function submitFeedback(method, path, encoding, personal, data) {
    var XHR = new XMLHttpRequest();
    XHR.open(method, path);
    if (personal) {
        XHR.addEventListener("load", displayFeedbackMessage(data.get('name')));
    } else {
        XHR.addEventListener("load", displayFeedbackMessage());
    }
    if (encoding === "multipart/form-data") {
        XHR.send(data)
    } else {
        var params = new URLSearchParams(data);
        XHR.setRequestHeader('Content-Type', 'application/x-www-form-urlencoded');
        XHR.send(params.toString())
    }
}

function displayFeedbackMessage(name) {
    return function() {
        var feedbackResult = document.getElementById("feedbackResult");
        if (this.status === 200) {
            feedbackResult.innerHTML = "Thank you for submitting feedback" + (name ? ", " + name : "") + "!";
            feedbackForm.reset();
        } else {
            feedbackResult.innerHTML =  "Failed to submit feedback: " + this.responseText
        }
    }
}
```

### exploitation: Exploitation (command 3)

Home page: Feedback page: In here, we can submit a feedback to the back-end. Let's try to submit a test feedback: When we clicked the "Submit feedback" button, it'll display our name. View source page: /resources/js/submitFeedback.js: In here, function displayFeedbackMessage(name) looks interesting: It's using innerHTML sink (Dangerous function), and our source (user input) is directly parsed to that sink without HTML encoded, escaped, sanitized. That being said, if the back-end didn't do any in

```js
feedbackResult.innerHTML = "Thank you for submitting feedback" + (name ? ", " + name : "") + "!";
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Clickjacking/Clickjacking-4/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Clickjacking/Clickjacking-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

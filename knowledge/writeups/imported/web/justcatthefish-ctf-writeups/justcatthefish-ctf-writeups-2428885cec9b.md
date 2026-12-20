# Watchers (2 solves) &mdash; writeup by justCatTheFish

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B2C6D378DCF1277B`
> Repository: justcatthefish/ctf-writeups
> Original path: 2020-05-31-Pwn2win/web-watcher/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2020-05-31-Pwn2win/web-watcher/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** 2020 05 31 Pwn 2 Win
**Difficulty:** 

## Description

Welcome to Static Web Host! During all these years of static website development, Rebellious Fingers found out that the biggest hole in our security is the use of insecure third-party applications. To help our members mitigate this problem, and not be compromised by our enemies, we decided to implement a third-party app to help them identify which technologies their pages are running so they can check whether there is anything vulnerable before deployment. Our service is still in beta, so please report any problems you find so our developers can analyze them.

## Concept

Welcome to Static Web Host! During all these years of static website development, Rebellious Fingers found out that the biggest hole in our security is the use of insecure third-party applications. To help our members mitigate this problem, and not be compromised by our enemies, we decided to implement a third-party app to help them identify which technologies their pages are running so they can check whether there is anything vulnerable before deployment. Our service is still in beta, so please report any problems you find so our developers can analyze them.

## Objective

Reproduce the documented solution for Watchers (2 solves) &mdash; writeup by justCatTheFish and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Backend
- Backend (command 2)
- Front end
- Front end (command 2)

## Tools

file

## Phases

### analysis: Backend

Although in the challenge we weren't provided with a complete source code of the backend server, there was a link to the source of weaponlyzer function ./weaponlyzer.php. In that code, we could see that the engine responsible for fetching metadata about the pages was a tool called wappalyzer that was run with the code below, where $targets[$i] was the URL to one of the generated page: home, about or contact. The most and only interesting part of the code is: If calling shell_exec returns an empt

```php
shell_exec('timeout -k 3s 20s wappalyzer -w 8 ' . escapeshellarg(escapeshellcmd($targets[$i])));
```

**Expected:** returns an empty string, we will see the URL of the page that triggered the error.

### analysis: Backend (command 2)

Although in the challenge we weren't provided with a complete source code of the backend server, there was a link to the source of weaponlyzer function ./weaponlyzer.php. In that code, we could see that the engine responsible for fetching metadata about the pages was a tool called wappalyzer that was run with the code below, where $targets[$i] was the URL to one of the generated page: home, about or contact. The most and only interesting part of the code is: If calling shell_exec returns an empt

```php
} elseif ($output == '') {
    return 'Couldn\'t analyze your file, please ask the admin to try weaponlyze in your page - URL: ' . substr(parse_url($targets[$i])["path"], 1);
} else {
```

**Expected:** returns an empty string, we will see the URL of the page that triggered the error.

### analysis: Front end

The front-end was Vue.js application that mostly relies on the client-side code. Although there was nothing specific in the source code it guided us to which direction we should take. For instance, the snippet below hinted us that upon sending a link to the admin, it runs checks on it before displaying the page. That is because of two different types of a token in the parameters, probably for bypassing the reCAPTCHA verification. Thanks to that, if we managed to trigger an XSS on the generated p

```js
// we assume it was for admin
    request.post('/check.php', {
        url: this.$route.query.url,
        token: <REDACTED_SECRET>
    })
    
    //and this was for us
    request.post('/check.php', {
        url: this.initial,
        'g-recaptcha-response': this.token
    })
```

### analysis: Front end (command 2)

The front-end was Vue.js application that mostly relies on the client-side code. Although there was nothing specific in the source code it guided us to which direction we should take. For instance, the snippet below hinted us that upon sending a link to the admin, it runs checks on it before displaying the page. That is because of two different types of a token in the parameters, probably for bypassing the reCAPTCHA verification. Thanks to that, if we managed to trigger an XSS on the generated p

Documented artifact:

### analysis: ReDoS

Finding a regular expression that would leverage the ReDoS was the most challenging part. With some hard work and a little bit of luck, we found an interesting regular expression that could potentially lead to denial of the service. It was in the VideoJS component. More specifically Please note that the \;version:\1 part is only appended to retrieve version from the regular expression when parsing the code and therefore is not part of the executed expression.* The regular expression can be visua

Documented artifact:
"VideoJS": {
    "cats": [
      14
    ],
    "html": "]+class=\"video-js+\">",
    "icon": "VideoJS.svg",
    "js": {
      "videojs.VERSION": "^(.+)$\\;version:\\1",
      "videojs": "",
      "VideoJS": ""
    },
    "script": [
      "zencdn\\.net/c/video\\.js",
      "^(?:https?:)?\\/\\/(?:[^\\/]+\\.)*cdnjs\\.cloudflare\\.com\\/ajax\\/libs\\/video\\.js\\/([\\d\\.]+)\\/\\;version:\\1"
    ],
    "website": "http://videojs.com"
  }

**Expected:** shown below.

### analysis: ReDoS (command 2)

Finding a regular expression that would leverage the ReDoS was the most challenging part. With some hard work and a little bit of luck, we found an interesting regular expression that could potentially lead to denial of the service. It was in the VideoJS component. More specifically Please note that the \;version:\1 part is only appended to retrieve version from the regular expression when parsing the code and therefore is not part of the executed expression.* The regular expression can be visua

Documented artifact:
/^(?:https?:)?\/\/(?:[^\/]+\.)*cdnjs\.cloudflare\.com\/ajax\/libs\/video\.js\/([\d\.]+)\/\;version:\1/

**Expected:** shown below.

### analysis: ReDoS (command 3)

Finding a regular expression that would leverage the ReDoS was the most challenging part. With some hard work and a little bit of luck, we found an interesting regular expression that could potentially lead to denial of the service. It was in the VideoJS component. More specifically Please note that the \;version:\1 part is only appended to retrieve version from the regular expression when parsing the code and therefore is not part of the executed expression.* The regular expression can be visua

Documented artifact:

**Expected:** shown below.

### analysis: Getting the XSS

We've got all we needed but where was the XSS? We've analyzed a lot of expressions in the search for something that would allow us to inject <> characters. There are dozens of rules in form of (.+), for example the two below. Looks like simple injection right? We first tried with the code below but had no luck. Although it worked locally, we quickly discovered that because of the CSP, the code will not be evaluated on the challenge. This is because the driver evaluates scripts from the page and

Documented artifact:
{
  "js": {
    "AFRAME.version": "^(.+)$\\;version:\\1"
  }
}

**Expected:** shown below but it returns a urlencoded string, unfortunately.

### analysis: Getting the XSS (command 2)

We've got all we needed but where was the XSS? We've analyzed a lot of expressions in the search for something that would allow us to inject <> characters. There are dozens of rules in form of (.+), for example the two below. Looks like simple injection right? We first tried with the code below but had no luck. Although it worked locally, we quickly discovered that because of the CSP, the code will not be evaluated on the challenge. This is because the driver evaluates scripts from the page and

Documented artifact:
{
  "meta": {
    "ajs-version-number": "^(.+)$\\;version:\\1",
  }
}

**Expected:** shown below but it returns a urlencoded string, unfortunately.

### analysis: Getting the XSS (command 3)

We've got all we needed but where was the XSS? We've analyzed a lot of expressions in the search for something that would allow us to inject <> characters. There are dozens of rules in form of (.+), for example the two below. Looks like simple injection right? We first tried with the code below but had no luck. Although it worked locally, we quickly discovered that because of the CSP, the code will not be evaluated on the challenge. This is because the driver evaluates scripts from the page and

Documented artifact:

  var AFRAME = {version: "123"}

**Expected:** shown below but it returns a urlencoded string, unfortunately.

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2020-05-31-Pwn2win/web-watcher/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2020-05-31-Pwn2win/web-watcher/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

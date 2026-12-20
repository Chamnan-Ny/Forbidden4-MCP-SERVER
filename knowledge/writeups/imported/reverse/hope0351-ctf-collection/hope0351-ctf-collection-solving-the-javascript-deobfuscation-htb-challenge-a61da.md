# Solving the JavaScript Deobfuscation HTB Challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6A8F62DD31790474`
> Repository: Hope0351/CTF-collection
> Original path: 04-reverse-engineering/writeups/medium/solving-the-javascript-deobfuscation-htb-ctf-challenge-b7054e9d6ce9.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/04-reverse-engineering/writeups/medium/solving-the-javascript-deobfuscation-htb-ctf-challenge-b7054e9d6ce9.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Unknown
**Difficulty:** 

## Description

First, we visit the provided URL (http://{target_ip}:48876/) and inspect the page source. We find an HTML file with embedded JavaScript code. Our goal is to deobfuscate the ‘secret.js’ file to obtain the flag.

## Concept

Reproduce the documented solution for Solving the JavaScript Deobfuscation HTB Challenge and recover the flag.

## Objective

Reproduce the documented solution for Solving the JavaScript Deobfuscation HTB Challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- The article also includes a skills assessment section, where we encounter a similar challenge. We analyze the HTML code of a different webpage, identify the JavaScript code being u

## Tools

curl, file

## Phases

### analysis: Step 1: Initial Analysis

First, we visit the provided URL (http://{target_ip}:48876/) and inspect the page source. We find an HTML file with embedded JavaScript code. Our goal is to deobfuscate the ‘secret.js’ file to obtain the flag.

Documented artifact:

Secret Serial Generator

*,
html {
margin: 0;
padding: 0;
border: 0;
}

html {
width: 100%;
height: 100%;
}

body {
width: 100%;
height: 100%;
position: relative;
background-color: #6fb3eb;
}

.center {
width: 100%;
height: 50%;
margin: 0;
position: absolute;
top: 50%;
left: 50%;
transform: translate(-50%, -50%);
color: white;
font-family: "Helvetica", Helvetica, sans-serif;
text-align: center;
}

h1 {
font-size: 144px;
}

p {
font-size: 64px;
}

Secret Serial Generator
This page generates secret serials!

### analysis: Step 2: Deobfuscating ‘secret.js’

We encounter an obfuscated JavaScript code block within the HTML file. The deobfuscated code reveals a function named generateSerial(), which generates a secret serial and makes a POST request to ‘/serial.php’.

Documented artifact:
eval(function (p, a, c, k, e, d) { e = function (c) { return c.toString(36) }; if (!''.replace(/^/, String)) { while (c--) { d[c.toString(a)] = k[c] || c.toString(a) } k = [function (e) { return d[e] }]; e = function () { return '\\w+' }; c = 1 }; while (c--) { if (k[c]) { p = p.replace(new RegExp('\\b' + e(c) + '\\b', 'g'), k[c]) } } return p }('g 4(){0 5="6{7!}";0 1=8 a();0 2="/9.c";1.d("e",2,f);1.b(3)}', 17, 17, 'var|xhr|url|null|generateSerial|flag|HTB|1_4m_7h3_53r14l_g3n3r470r|new|serial|XMLHttpRequest|send|php|open|POST|true|function'.split('|'), 0, {}))

**Expected:** reveals a function named generateSerial(), which generates a secret serial and makes a POST request to ‘/serial.

### analysis: Step 3: Making a POST Request

We follow the instructions and send a ‘POST’ request to ‘http://{target_ip}:48876/serial.php'. The response we receive contains an encoded string.

Documented artifact:
'use strict';
function generateSerial() {
var flag = "";
var xhr = new XMLHttpRequest;
var url = "/serial.php";
xhr.open("POST", url, true);
xhr.send(null);
}
;

### exploitation: Step 4: Decoding the Response

We need to determine the encoding used in the string received from the previous step. By analyzing the format of the encoded string, we identify it as Base64 encoding. We decode the string to obtain the flag.

**Expected:** HTTP/1.1 200 OK
Date: Wed, 12 Jul 2023 16:21:42 GMT
Server: Apache/2.4.41 (Ubuntu)
Content-Length: 32
Connection: close
Content-Type: text/html; charset=UTF-8

N2gxNV8xNV9hX3MzY3IzN19tMzU1NGcz

### flag_recovery: Step 5: Obtaining the Flag

Using the decoded output from the previous step, we send another ‘POST’ request to ‘http://{target_ip}:48876/serial.php'. We set the data parameter as “serial=YOUR_DECODED_OUTPUT”. The response we receive contains the flag.

```bash
curl http://{target_ip}:48876/serial.php -X POST -d "serial=7h15_15_a_s3cr37_m3554g3"
```

**Expected:** output from the previous step, we send another ‘POST’ request to ‘http://94.

### analysis: Step 6: Analyzing and Deobfuscating JavaScript Code

We find the JavaScript code in the HTML source and notice that it is obfuscated. Using the techniques we learned, we deobfuscate the code to retrieve the flag variable. Open src="api.min.js" and get this: Go http://www.jsnice.org/ and past it and get this: 

Documented artifact:

Secret Serial Generator

*,
html {
margin: 0;
padding: 0;
border: 0;
}

html {
width: 100%;
height: 100%;
}

body {
width: 100%;
height: 100%;
position: relative;
background-color: #6fb3eb;
}

.center {
width: 100%;
height: 50%;
margin: 0;
position: absolute;
top: 50%;
left: 50%;
transform: translate(-50%, -50%);
color: white;
font-family: "Helvetica", Helvetica, sans-serif;
text-align: center;
}

h1 {
font-size: 144px;
}

p {
font-size: 64px;
}

API Keys
API Keys control panel

### analysis: Step 6: Analyzing and Deobfuscating JavaScript Code (command 2)

We find the JavaScript code in the HTML source and notice that it is obfuscated. Using the techniques we learned, we deobfuscate the code to retrieve the flag variable. Open src="api.min.js" and get this: Go http://www.jsnice.org/ and past it and get this: 

Documented artifact:
eval(function (p, a, c, k, e, d) { e = function (c) { return c.toString(36) }; if (!''.replace(/^/, String)) { while (c--) { d[c.toString(a)] = k[c] || c.toString(a) } k = [function (e) { return d[e] }]; e = function () { return '\\\\w+' }; c = 1 }; while (c--) { if (k[c]) { p = p.replace(new RegExp('\\\\b' + e(c) + '\\\\b', 'g'), k[c]) } } return p }('t 5(){6 7=\\'1{n\\'+\\'8\\'+\\'9\\'+\\'a\\'+\\'b\\'+\\'c!\\'+\\'}\\',0=d e(),2=\\'/4\\'+\\'.g\\';0[\\'f\\'](\\'i\\',2,!![]),0[\\'k\\'](l)}m[\\'o\\'](\\'1{j\\'+\\'p\\'+\\'q\\'+\\'r\\'+\\'s\\'+\\'h\\'+\\'3}\\');', 30, 30, 'xhr|HTB|_0x437f8b|k3y|keys|apiKeys|var|flag|3v3r_|run_0|bfu5c|473d_|c0d3|new|XMLHttpRequest|open|php|n_15_|POST||send|null|console||log|4v45c|r1p7_|3num3|r4710|function'.split('|'), 0, {}))

### analysis: Step 6: Analyzing and Deobfuscating JavaScript Code (command 3)

We find the JavaScript code in the HTML source and notice that it is obfuscated. Using the techniques we learned, we deobfuscate the code to retrieve the flag variable. Open src="api.min.js" and get this: Go http://www.jsnice.org/ and past it and get this: 

Documented artifact:
'use strict';
function apiKeys() {
var flag = "<REDACTED_FLAG>";
var xhr = new XMLHttpRequest;
var url = "/keys" + ".php";
xhr["open"]("POST", url, !![]);
xhr["send"](null);
}
console["log"]("<REDACTED_FLAG>");

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `04-reverse-engineering/writeups/medium/solving-the-javascript-deobfuscation-htb-ctf-challenge-b7054e9d6ce9.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/04-reverse-engineering/writeups/medium/solving-the-javascript-deobfuscation-htb-ctf-challenge-b7054e9d6ce9.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

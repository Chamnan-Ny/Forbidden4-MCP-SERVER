---
id: challenge-cross-site-scripting-1-ea9e1c
name: Cross site Scripting 1
description: Cross-site scripting (XSS) is a security vulnerability typically found in web applications. Its a type of injection which can allow an attacker to execute malicious scripts and have it execute on a victims machine. A web application is vulnerable to XSS if it uses unsanitized user input. XSS is possible in Javascript, VBScript, Flash and CSS. The extent to the severity of this vulnerability depends on the type of XSS, which is normally split into two categories: persistent/stored and reflected. Depending on which, the following attacks are possible: Cookie Stealing - Stealing your cookie from 
category: web
triggers: [cross site scripting 1, xss, unknown, cross, site, scripting]
tools: [burpsuite, file]
artifacts: [.key, .log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-be2e04e848a4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Cross site Scripting 1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-be2e04e848a4.json` (`TECH-5469BA001E033804`)
**Source validation:** `imported`

## When to use

- Cross site Scripting 1
- xss
- Unknown

## Steps

### 1. Stored XSS

Stored cross-site scripting is the most dangerous type of XSS. This is where a malicious string originates from the websites database. This often happens when a website allows user input that is not sanitised (remove the "bad parts" of a users input) when inserted into the database. An attacker creates a payload in a field when signing up to a website that is stored in the websites database. If the website doesn't properly sanitise that field, when the site displays that field on the page, it wi Documented artifact: first register then login, go to stored xss adding a comment hi or Successfully added a HTML comment! Answer for Q1: HTML_T4gs You can get the pages documents using document.cookies in Javascript. If you right click on this page, and select "Inspect Element", it will open your browsers Development Tools. You can execute Javascript in the console tab. go to inspect then console document.cookie "connect.sid=s%3AdvBAMnOCE5GT9IzwI8jRpa4CBJiQuQPf.wtZL%2Br52BgM91skBnxshq9y8WrFfhz

**Expected:** reveal the answer to this question.

### 2. Reflected XSS

In a reflected cross-site scripting attack, the malicious payload is part of the victims request to the website. The website includes this payload in response back to the user. To summarise, an attacker needs to trick a victim into clicking a URL to execute their malicious payload. This might seem harmless as it requires the victim to send a request containing an attackers payload, and a user wouldn't attack themselves. However, attackers could trick the user into clicking their crafted link tha Documented artifact: Why does this work? When you submit anything in the search input, it will appear in the keyword query in your URL. Remember, the main difference between reflected and dom based xss, is that with reflected xss your payload (string in this case) gets inputted directly into the page. No Javascript is loaded before hand, neither is anything processed in the DOM before hand. Look at the source code, you will notice your payload is executed directly on the webpage. You searched f

### 3. DOM-Based XSS

What is the DOM DOM stands for Document Object Model and is a programming interface for HTML and XML documents. It represents the page so that programs can change the document structure, style and content. A web page is a document and this document can be either displayed in the browser window or as the HTML source. A diagram of the HTML DOM is displayed below: With the object mode, Javascript gets all the power it needs to create dynamic HTML. More information can be found on w3schools website. Documented artifact: // LOOK HERE! document.querySelector('#update').addEventListener("click", function() { let imgURL = document.querySelector('#img-url').value // input URL const imgEl = document.querySelector('#img') // Image div element imgEl.innerHTML = '' // Creating image element }); test" onmouseover="alert('Hover over the image and inspect the image element')" so test" onmouseover="alert(document.cookie)" Answer: BreakingAnElementsTag or "onmouseover="alert(document.cookie)" nothing ha

### 4. Using XSS for IP and Port Scanning

Cross-site scripting can be used for all sorts of mischief, one being the ability to scan a victims internal network and look for open ports. If an attacker is interested in what other devices are connected on the network, they can use Javascript to make requests to a range of IP addresses and determine which one responds. On the XSS Playground, go to the IP/Port scanning tab and review a script to scan the internal network. Understand the basic proof of concept script. Then create a file on you Documented artifact: IP and Port Scanning with XSS On the application layer your browser has no notion of internal and external IP addresses. So any website is able to tell your browser to request a resource from your internal network. For example, a website could try to find if your router has a web interface at {target_ip} by: Please keep in mind this is a proof of concept and there are many factors that will effect results such as response times, firewall rules, cross origin policies and mor

### 5. XSS Keylogger

Javascript can be used for many things, including creating an event to listen for key-presses. Navigate to the "Key Logger" part of the XSS playground and complete the challenge. Create your own version of an XSS keylogger and see it appear in the logs part of the site. Documented artifact: Key-Logger with XSS Javascript can be used for many things, including creating an event to listen for keypresses. let l = ""; // Variable to store key-strokes in document.onkeypress = function (e) { // Event to listen for key presses l += e.key; // If user types, log it to the l variable console.log(l); // update this line to post to your own server } Now you have this script, can you adapt it and post it into the stored xss page. Then start typing on that page and see it appear on the logs page. Logs Start typing something on the page. It will log here.

### 6. Filter Evasion

There are many techniques used to filter malicious payloads that are used with cross-site scripting. It will be your job to bypass 4 commonly used filters. Navigate to "Filter Evasion" in the XSS Playground to get started. Cross-site scripting are extremely common. Below are a few reports of XSS found in massive applications; you can get paid very well for finding and reporting these vulnerabilities. XSS found in Shopify https://hackerone.com/reports/415484 $7,500 for XSS found in Steam chat htt Documented artifact: let inputted = '' let question = 0 document.querySelector('#submit-1').addEventListener("click", function() { let chal1El = document.querySelector('#challenge-1') inputted = chal1El.value question = 1 document.querySelector('#challenge-1-input').innerHTML = inputted.replace("script", "") }); document.querySelector('#submit-2').addEventListener("click", async function() { let chal2El = document.querySelector('#challenge-2') inputted = chal2El.value question = 2 document.quer

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

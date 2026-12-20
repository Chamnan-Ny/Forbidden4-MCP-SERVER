# TryHackMe | TryHack3M: Subscribe | Write-Up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D1E144767A7C36C`
> Repository: url/blog-michweb-de-0a5852243c
> Original path: https://blog.michweb.de/2024/06/16/tryhackme-tryhack3m-subscribe-write-up/
> Source: https://blog.michweb.de/2024/06/16/tryhackme-tryhack3m-subscribe-write-up/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Incident Storyline We have good news and bad news! The good news is that we are about to hit 3 million users on our platform, and the bad news is;Well, last night, the UnderGround (UG) Hackers attacked our website, hackme.thm, and took complete control. They were able to turn off the signup page, so there won’t be any new registrations. Given this, our user count is stuck at 2.99 Million. Can you help us restore the registration panel on our site to reach our 3 million user milestone? Room Objectives To assist the HackM3.thm company in fixing the application, you need to: Explore the web server and find the attack vectors leveraged by the attacker. Regain access and restore the signup functi

## Concept

Quite a few events. Since I got into the website using sqlmap, I already assumed the attacked did the same. But looking at the different User Agents that made the requests confirmed that: Listing all different User Agents that made requests.* Answer: sqlmap

## Objective

Reproduce the documented solution for TryHackMe | TryHack3M: Subscribe | Write-Up and recover the flag.

## Prerequisites

- Quite a few events. Since I got into the website using sqlmap, I already assumed the attacked did the same. But looking at the different User Agents that made the requests confirmed that: Listing all different User Agents that made requests.* Answer: sqlmap

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- I have successfully started the machine.
- What is the invite code for the hackme.thm website?
- What is the secure token for accessing the admin panel?
- What is the secure token for accessing the admin panel? (command 2)

## Tools

nmap, gobuster, sqlmap, file

## Phases

### analysis: I have successfully started the machine.

After having started the machine, I just added hackme.thm to my hosts file to make the following hacking a bit more comfortable. Adding hackme.thm to the hosts file.* Answer: *none*

```bash
cat /etc/hosts
echo "{target_ip} hackme.thm" >> /etc/hosts
cat /etc/hosts
```

### analysis: What is the invite code for the hackme.thm website?

I started by visiting the webservice on port 80. First impression of the website.* Clicking “Join NOW”, I was prompted to enter an Invite Code. Seeing the Sign up page.* Trying random codes didn’t work. Before trying an SQL injection, I checked for some client-side hints and found an interesting file. As can be seen on line 14 at the bottom, if the domain of the request is “hackme.thm”, nothing is done, but on line 3 it says something should be done if the domain is capture3millionsubscribers.th

```javascript
function e() {
    var e = window.location.hostname;
    if (e === "capture3millionsubscribers.thm") {
        var o = new XMLHttpRequest;
        o.open("POST", "inviteCode1337HM.php", true);
        o.onload = function() {
            if (this.status == 200) {
                console.log("Invite Code:", this.responseText)
            } else {
                console.error("Error fetching invite code.")
            }
        };
        o.send()
    } else if (e === "hackme.thm") {
        console.log("This function does not operate on hackme.thm")
    } else {
        console.log("Lol!! Are you smart enought to get the invite code?")
    }
}
```

**Expected:** revealed the Invite Code.

### analysis: What is the secure token for accessing the admin panel?

Entering the guest credentials, this was the first impression: First impression after entering the guest credentials.* The FREE tier room looked like a typical TryHackMe room. Viewing the FREE tier room.* Clicking on “Complete” did not mark the task as complete, though, so the site was not functional. To enter the VIP training room, I would need a subscription, which is precisely what is impossible as per the overall task description. Trying to enter the VIP room.* Doing some investigation, I re

```javascript
// sc-drFUgV fXEjrf
$(document).ready(function() {

  $('#start_machine').click(function(e) {
    var isVIPE = document.getElementById("isVIP");
    var isVIP = (isVIPE.value.toLowerCase() === 'true');
    if (isVIP) {
      $("#splitScreenRight").attr("class", "sc-drFUgV bROZdw");
      $("#main1").attr("class", "sc-bKNmIE bYiuLB");
      $("#main2").attr("class", "sc-hZDbVM bksodH");
      $("#nav1").attr("class", "sc-krITIZ gMgnKr");
    } else {
      alert("This page is only for VIP users")
    }
  });

});

$(document).ready(function() {
  $('#exit_split').click(function(e) {
    $("#splitScreenRight").attr("class", "sc-drFUgV fXEjrf");
    $("#main1").attr("class", "sc-bKNmIE ipXaXG");
    $("#main2").attr("class", "sc-hZDbVM hgVIhb");
    $("#nav1").attr("class", "sc-krITIZ hoLoqS");
  });
});
```

### analysis: What is the secure token for accessing the admin panel? (command 2)

Entering the guest credentials, this was the first impression: First impression after entering the guest credentials.* The FREE tier room looked like a typical TryHackMe room. Viewing the FREE tier room.* Clicking on “Complete” did not mark the task as complete, though, so the site was not functional. To enter the VIP training room, I would need a subscription, which is precisely what is impossible as per the overall task description. Trying to enter the VIP room.* Doing some investigation, I re

Documented artifact:

### flag_recovery: What is the flag value after enabling the registration feature and getting 3M subscribers on the platform?

First, I tried to access http://admin1337special.hackme.thm:40009 in my browser by adding admin1337special.hackme.thm to my hosts file using echo "{target_ip} admin1337special.hackme.thm" >> /etc/hosts, even though my initial nmap scan did not show port 40009, but to be fair, I think the basic scan doesn’t cover that port. Upon trying to visit that page, I got an error, but the URL being changed to /public/html showed me that I was on the right track: Trying to visit the new URL.* Since I had a

```javascript
function login() {
    var username = document.getElementById('username').value;
    var password = <REDACTED_SECRET>'password').value;
    fetch('../../api/login.php', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        username: username,
        password: <REDACTED_SECRET>,
      }),
    })
    .then(response => response.json())
    .then(data => {
      if (data.error) {
        alert(data.error);
      } else {
        // Redirect to the dashboard or the admin page based on the role
        window.location.href = data.role == 'admin' ? 'dashboard.php' : 'dashboard.php';
      }
    })
    .catch((error) => {
      console.error('Error:', error);
    });
  }
```

**Expected:** POST /api/login.php HTTP/1.1
Host: admin1337special.hackme.thm:40009
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/115.0
Accept: */*
Accept-Language: en-US,en;q=0.5
Accept-Encoding: gzip, deflate
Referer: http://admin1337special.hackme.thm:40009/public/html/login.php
Content-Type: application/json
Content-Length: 45
Origin: http://admin1337special.hackme.thm:40009
Connection: keep-alive
Cookie: PHPSESSID=oosokb8l3hko18cqlr6std67eq

{"username":"username","password":"password"}
...
Database: hackme
[2 tables]
+--------+
| config |
| users  |
+--------+
...
Database: hackme
Table: users
[1 entry]
+----+------------------+------------+--------+----------+--------------+----------+
| id | email            | name       | role   | status   | password     | username |
+----+------------------+------------+--------+----------+--------------+----------+
| 1  | admin@hackme.thm | Admin User | admin  | 1        | adminisadm1n | admin    |
+----+------------------+------------+--------+----------+--------------+----------+

## Source

- Repository: `url/blog-michweb-de-0a5852243c`
- Path: `https://blog.michweb.de/2024/06/16/tryhackme-tryhack3m-subscribe-write-up/`
- Commit: ``
- URL: https://blog.michweb.de/2024/06/16/tryhackme-tryhack3m-subscribe-write-up/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

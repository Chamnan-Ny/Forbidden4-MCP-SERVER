# OWASP API Security Top 10 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D28968F2C6259643`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: OWASP API Security Top 10 - 2.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/OWASP%20API%20Security%20Top%2010%20-%202.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Start Machine In the previous room, we studied the first five principles of OWASP API Security. Now in this room, we will briefly discuss the remaining principles and their potential impact and mitigation measures. Learning Objectives Identification of security misconfigurations. Preventing Denial of Service (DoS) against the API. Ensuring appropriate logging and monitoring. Learning Pre-requisites An understanding of the following topics is recommended before starting the room: How websites work. HTTP protocols & methods. Principles of security. OWASP top 10 web vulnerabilities. Connecting to the Machine We will be using Windows as a development/test machine along with Talend API Tester - f

## Concept

﻿How does it happen? Mass assignment reflects a scenario where client-side data is automatically bound with server-side objects or class variables. However, hackers exploit the feature by first understanding the application's business logic and sending specially crafted data to the server, acquiring administrative access or inserting tampered data. This functionality is widely exploited in the latest frameworks like Laravel, Code Ignitor etc. Consider a user's profiles dashboard where users can update their profile like associated email, name, address etc. The username of the user is a read-only attribute and cannot be changed; however, a malicious actor can edit the username and submit the

## Objective

Reproduce the documented solution for OWASP API Security Top 10 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Vulnerability VI - Mass Assignment
- Vulnerability VII - Security Misconfiguration
- Vulnerability VIII - Injection
- Vulnerability IX - Improper Assets Management

## Tools

python, file, john

## Phases

### analysis: Vulnerability VI - Mass Assignment

﻿How does it happen? Mass assignment reflects a scenario where client-side data is automatically bound with server-side objects or class variables. However, hackers exploit the feature by first understanding the application's business logic and sending specially crafted data to the server, acquiring administrative access or inserting tampered data. This functionality is widely exploited in the latest frameworks like Laravel, Code Ignitor etc. Consider a user's profiles dashboard where users can

```ruby
Mass assignment is a feature in some programming languages and frameworks that allows for the initialization of an object's properties with a single assignment statement. This is often used to set multiple properties of an object at once, and is particularly useful when working with forms in web development. In languages like Ruby on Rails, mass assignment can be used to set multiple attributes of a database model at once, using a hash or array of attribute values. This can be useful for reducing the amount of code required, but it also requires careful consideration of security, as it can open up the possibility of malicious users injecting unwanted values into an object's properties.

Sure, here is a simple example of mass assignment in Ruby on Rails:

class Person < ApplicationRecord
  attr_accessible :name, :age, :gender
end

#creating a new person
person = Person.new(name: "John", age: 30, gender: "male")
person.save

In this example, we have a `Person` model with `name`, `age`, and `gender` attributes. The `attr_accessible` line specifies which attributes can be mass-assigned. In the last line, we use the new method to create a new person, passing in a hash of attribute values, which sets the `name`, `age`, and `gender` attributes all at once.

This is a very simple example, but in real-world application, you may want to be more careful and make sure the data passed in is sanitized and in the right format.

Method POST

http://127.0.0.1/MHT/apirule6/user

Add form parameter

name:Bob
username:bob_mht
password:<REDACTED_SECRET>
credit:100 (more than 50)

Request Body

{
"name": "Bob",
"username": "bob_mht",
"credit": "110",
"id": 6
}

http://127.0.0.1/MHT/apirule6/user_s

{
"name": "Bob",
"username": "bob_mht",
"credit": 50,
"id": 7
}
```

### analysis: Vulnerability VII - Security Misconfiguration

﻿How does it happen? Security misconfiguration depicts an implementation of incorrect and poorly configured security controls that put the security of the whole API at stake. Several factors can result in security misconfiguration, including improper/incomplete default configuration, publically accessible cloud storage, Cross-Origin Resource Sharing (CORS), and error messages displayed with sensitive data. Intruders can take advantage of these misconfigurations to perform detailed reconnaissance

Documented artifact:
"Cross-origin" refers to the relationship between two different web sites, or origins. An origin is defined as a combination of a scheme (such as "http" or "https"), a hostname, and a port number.

So, when a request is made from one origin to a resource on another origin, it is considered a "cross-origin" request. For example, if a web page served from "[http://example.com](http://example.com/)" makes an HTTP request to "[http://other-site.com](http://other-site.com/)", that is a cross-origin request.

The same-origin policy is a security feature implemented by web browsers that limits the ability of web pages to access resources on different origins. This policy is in place to prevent malicious web pages from making unauthorized requests to other sites and potentially stealing sensitive information. CORS (Cross-Origin Resource Sharing) is a way for web servers to relax the same-origin policy and allow certain cross-origin requests.

CORS (Cross-Origin Resource

### exploitation: Vulnerability VIII - Injection

How does it happen? Injection attacks are probably among the oldest API/web-based attacks and are still being carried out by hackers on real-world applications. Injection flaws occur when user input is not filtered and is directly processed by an API; thus enabling the attacker to perform unintended API actions without authorisation. An injection may come from Structure Query Language (SQL), operating system (OS) commands, Extensible Markup Language (XML) etc. Nowadays, frameworks offer function

Documented artifact:
Denial of Service (DoS) is an attack on the target's availability to make the target service/system unavailable to legitimate users.

Method POST

Endpoint:

http://127.0.0.1/MHT/apirule8/user/login_v

Add form parameter

username:Text: admin
password:<REDACTED_SECRET> ' or 1=1--'      (like select * from users where username ='admin' or 1=1--')
								 -- comment      or 1=1    true   ' close parameter

Request Body

{
"success": "true",
"authkey": "oWsZ8vWNuECjCAiZVJHOzsNsNH08zWRZ"
}

Method Post

Endpoint:

http://127.0.0.1/MHT/apirule8/user/login_s

Add form parameter

username:Text: admin
password:<REDACTED_SECRET> ' or 1=1--'

Request Body

{
"success": "false",
"cause": "IncorrectUsernameOrPassword"
}

Response 403 (Forbidden)

### analysis: Vulnerability IX - Improper Assets Management

﻿How does it happen? Inappropriate Asset Management refers to a scenario where we have two versions of an API available in our system; let's name them APIv1 and APIv2. Everything is wholly switched to APIv2, but the previous version, APIv1, has not been deleted yet. Considering this, one might easily guess that the older version of the API, i.e., APIv1, doesn't have the updated or the latest security features. Plenty of other obsolete features of APIv1 make it possible to find vulnerable scenari

Documented artifact:
R&D stands for Research and Development. It refers to the work a company or organization does to develop new products, services, or technologies. This can include researching new ideas, designing prototypes, testing and refining products, and bringing new offerings to market.

QA stands for Quality Assurance. It is the process of verifying that a product, service, or system meets certain quality standards, and that it performs as intended. QA is typically focused on identifying and resolving defects, and ensuring that the final product meets the requirements and specifications set out by the company or organization.

Method POST

Endpoint:

http://127.0.0.1/MHT/apirule9/v1/user/login

Add form parameter

username:Text:alice
password:<REDACTED_SECRET>

Request Body

{
"id": 1,
"username": "alice",
" Balance": "100",
"country": "USA"
}

Method POST

Endpoint:

http://127.0.0.1/MHT/apirule9/v2/user/login

Add form parameter

username:Text:alice
password:<REDACTED_SECRET>

### analysis: Vulnerability X - Insufficient Logging & Monitoring

How does it happen? Insufficient logging & monitoring reflects a scenario when an attacker conducts malicious activity on your server; however, when you try to track the hacker, there is not enough evidence available due to the absence of logging and monitoring mechanisms. Several organisations only focus on infrastructure logging like network events or server logging but lack API logging and monitoring. Information like the visitor's IP address, endpoints accessed, input data etc., along with a

Documented artifact:
Method POST

Endpoint:

http://127.0.0.1/MHT/apirule10/logging

Request Body:

{
"message": "Hi, an abnormal activity has been detected. Your IP address 127.0.0.1 Browser: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{target_ip} Safari/537.36 Timestamp: 2023-01-25 22:56:48 has been logged"
}

Response 200 OK

**Expected:** shown below).

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `OWASP API Security Top 10 - 2.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/OWASP%20API%20Security%20Top%2010%20-%202.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

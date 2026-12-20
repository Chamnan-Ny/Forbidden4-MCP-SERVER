---
id: challenge-owasp-api-security-top-10-1-ca6cb9
name: OWASP API Security Top 10 1
description: Start Machine OWASP - Open Web Application Security Project (OWASP) is a non-profit and collaborative online community that aims to improve application security via a set of security principles, articles, documentation etc. Back in 2019, OWASP released a list of the top 10 API vulnerabilities, which will be discussed in detail, along with its potential impact and a few effective mitigation measures. We have split this room into two parts. In Part 1, you will study the top 5 principles, and in Part 2 (coming soon), you will learn the remaining principles. Learning Objectives Best practices for 
category: web
triggers: [owasp api security top 10 1, idor, unknown, owasp, api, security, top]
tools: [python, strings, john]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-966f072d24ef
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OWASP API Security Top 10 1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-966f072d24ef.json` (`TECH-819CDF41A7435CDB`)
**Source validation:** `imported`

## When to use

- OWASP API Security Top 10 1
- idor
- Unknown

## Steps

### 1. Understanding APIs - A refresher

What is an API & Why is it important? API stands for Application Programming Interface. It is a middleware that facilitates the communication of two software components utilising a set of protocols and definitions. In the API context, the term 'application' refers to any software having specific functionality, and 'interface' refers to the service contract between two apps that make communication possible via requests and responses. The API documentation contains all the information on how devel Documented artifact: An API, or Application Programming Interface, is a set of rules and protocols that allows different software programs to communicate with each other. It allows different systems to share data and functionality, and enables different software programs to interact with one another in a predefined way. A simple example of an API is the one used to check the weather forecast. A weather forecasting website, for example, has a database of weather information that it makes availab

**Expected:** showed Twitter's handle against a mobile number or email.

### 2. Vulnerability I - Broken Object Level Authorisation (BOLA)

How does it Happen? Generally, API endpoints are utilised for a common practice of retrieving and manipulating data through object identifiers. BOLA refers to Insecure Direct Object Reference (IDOR) - which creates a scenario where the user uses the input functionality and gets access to the resources they are not authorised to access. In an API, such controls are usually implemented through programming in Models (Model-View-Controller Architecture) at the code level. Likely Impact The absence o Documented artifact: Model-View-Controller (MVC) is a design pattern that is commonly used in software development. It is a way of separating the code for an application into three distinct components: the model, the view, and the controller. - The Model represents the data and the business logic of the application. It is responsible for storing and manipulating the data. - The View is responsible for displaying the data to the user. It is the user interface of the application, such as the layo

### 3. Vulnerability II - Broken User Authentication (BUA)

How does it happen? User authentication is the core aspect of developing any application containing sensitive data. Broken User Authentication (BUA) reflects a scenario where an API endpoint allows an attacker to access a database or acquire a higher privilege than the existing one. The primary reason behind BUA is either invalid implementation of authentication like using incorrect email/password queries etc., or the absence of security mechanisms like authorisation headers, tokens etc. Conside Documented artifact: JSON (JavaScript Object Notation) is a lightweight data-interchange format that is easy for humans to read and write and easy for machines to parse and generate. It is a text format that is completely language independent but uses conventions that are familiar to programmers of the C family of languages, including C, C++, C#, Java, JavaScript, Perl, Python, and many others. JSON is often used to transmit data between a server and a web application, as well as between differ

### 4. Vulnerability III - Excessive Data Exposure

How does it happen? Excessive data exposure occurs when applications tend to disclose more than desired information to the user through an API response. The application developers tend to expose all object properties (considering the generic implementations) without considering their sensitivity level. They leave the filtration task to the front-end developer before it is displayed to the user. Consequently, an attacker can intercept the response through the API and quickly extract the desired c Documented artifact: Avoiding the use of generic methods such as `to_string()` and `to_json()` when working with APIs is a best practice for API security. This is because these methods can expose sensitive data that should not be accessible to the client. `to_string()` and `to_json()` methods are often used to convert objects to a string or JSON representation, but they may include sensitive data such as passwords, private keys, or other confidential information. If these methods are used witho

**Expected:** returned or sensitive data.

### 5. Vulnerability IV - Lack of Resources & Rate Limiting

How does it happen? Lack of resources and rate limiting means that APIs do not enforce any restriction on the frequency of clients' requested resources or the files' size, which badly affects the API server performance and leads to the DoS (Denial of Service) or non-availability of service. Consider a scenario where an API limit is not enforced, thus allowing a user (usually an intruder) to upload several GB files simultaneously or make any number of requests per second. Such API endpoints will Documented artifact: OTP stands for One-Time Password, it's a password that is valid for only one login session or transaction, on a computer system or other digital device. OTPs provide an additional layer of security beyond a traditional username and password combination. They are often used in two-factor authentication (2FA) systems to protect against unauthorized access to an account. An OTP is generated by an algorithm, it is typically a string of characters that is unique and cannot be pre

### 6. Vulnerability V - Broken Function Level Authorisation

How does it happen? Broken Function Level Authorisation reflects a scenario where a low privileged user (e.g., sales) bypasses system checks and gets access to confidential data by impersonating a high privileged user (Admin). Consider a scenario of complex access control policies with various hierarchies, roles, and groups and a vague separation between regular and administrative functions leading to severe authorisation flaws. By taking advantage of these issues, the intruders can easily acces Documented artifact: Non-repudiation is a principle of security that refers to the ability to prove that a specific individual or system was responsible for a particular action or event. It is used to ensure that parties cannot deny having performed an action, and it is a critical aspect of many security systems. There are two types of non-repudiation: proof of origin and proof of receipt. Proof of origin ensures that the sender of a message cannot deny having sent it, while proof of receipt en

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

---
id: challenge-privilege-escalation-via-server-side-prototype-pollution-348b34
name: Privilege escalation via server-side prototype pollution
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Privilege escalation via server-side prototype pollution! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [privilege escalation via server-side prototype pollution, prototype_pollution, unknown, privilege, escalation, server-side, prototype, pollution]
tools: [burpsuite]
artifacts: [.log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-c4b38e24c9d3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Privilege escalation via server-side prototype pollution

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-c4b38e24c9d3.json` (`TECH-C0E99E601E6203E9`)
**Source validation:** `imported`

## When to use

- Privilege escalation via server-side prototype pollution
- prototype_pollution
- Unknown

## Steps

### 1. 1. Find a prototype pollution source that you can use to add arbitrary properties to the global `Object.prototype`

Home page: Login as user wiener: In the "My account" page, we can update our billing and delivery address. Let's click on the "Submit" button and capture the request in Burp Suite HTTP history: When we clicked the "Submit" button, it'll send a POST request to /my-account/change-address, with parameter address_line_1, address_line_2, city, postcode, country, sessionId in JSON format. If the action has no error, it'll response a JSON data: What's interesting for us is the isAdmin key. Now, what if Documented artifact: { "username":"wiener", "firstname":"Peter", "lastname":"Wiener", "address_line_1":"Wiener HQ", "address_line_2":"One Wiener Way", "city":"Wienerville", "postcode":"BU1 1RP", "country":"UK", "isAdmin":false }

**Expected:** returned properties in a response, this can provide a simple way to probe for server-side prototype pollution.

### 2. 1. Find a prototype pollution source that you can use to add arbitrary properties to the global `Object.prototype` (command 2)

Home page: Login as user wiener: In the "My account" page, we can update our billing and delivery address. Let's click on the "Submit" button and capture the request in Burp Suite HTTP history: When we clicked the "Submit" button, it'll send a POST request to /my-account/change-address, with parameter address_line_1, address_line_2, city, postcode, country, sessionId in JSON format. If the action has no error, it'll response a JSON data: What's interesting for us is the isAdmin key. Now, what if

```bash
const myObject = { a: 1, b: 2 }; 

// pollute the prototype with an arbitrary property
Object.prototype.foo = 'bar';

// confirm myObject doesn't have its own foo property
myObject.hasOwnProperty('foo'); // false

// list names of properties of myObject
for(const propertyKey in myObject){
    console.log(propertyKey);
}

// Output: a, b, foo
```

**Expected:** returned properties in a response, this can provide a simple way to probe for server-side prototype pollution.

### 3. 1. Find a prototype pollution source that you can use to add arbitrary properties to the global `Object.prototype` (command 3)

Home page: Login as user wiener: In the "My account" page, we can update our billing and delivery address. Let's click on the "Submit" button and capture the request in Burp Suite HTTP history: When we clicked the "Submit" button, it'll send a POST request to /my-account/change-address, with parameter address_line_1, address_line_2, city, postcode, country, sessionId in JSON format. If the action has no error, it'll response a JSON data: What's interesting for us is the isAdmin key. Now, what if

```bash
const myArray = ['a','b'];
Object.prototype.foo = 'bar';

for(const arrayKey in myArray){
    console.log(arrayKey);
} 

// Output: 0, 1, foo
```

**Expected:** returned properties in a response, this can provide a simple way to probe for server-side prototype pollution.

### 4. 3. Access the admin panel and delete the user `carlos`

To do so, we can our inject isAdmin property in /my-account/change-address:* Nice! We now can access to the admin panel! Let's delete user carlos: Documented artifact: { "address_line_1":"Wiener HQ", "address_line_2":"One Wiener Way", "city":"Wienerville", "postcode":"BU1 1RP", "country":"UK", "sessionId":"FrxyDjNVyE7jx17mQ7LQBmPAkFXFcXEC", "__proto__": { "isAdmin": true } }

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

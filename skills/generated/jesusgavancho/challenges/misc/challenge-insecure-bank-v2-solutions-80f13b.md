---
id: challenge-insecure-bank-v2-solutions-80f13b
name: Insecure Bank v2 solutions
description: The server starts running on port 8888. Install the app on your phone and connect to the same network as the server. After opening the app on your phone, go to preferences and add your server's IP and port number. Log in using the credentials given in the documentation. Checklist [x] Flawed Broadcast Receivers [x] Intent Sniffing and Injection [x] Weak Authorization mechanism [ ] Local Encryption issues [ ] Vulnerable Activity Components [ ] Root Detection and Bypass [ ] Emulator Detection and Bypass [ ] Insecure Content Provider access [ ] Insecure Webview implementation [ ] Weak Cryptography
category: misc
triggers: [insecure bank v2 solutions, general, unknown, insecure, bank, solutions]
tools: [python, strings, file, git]
artifacts: [.xml]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-e8ba259c99ac
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Insecure Bank v2 solutions

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-e8ba259c99ac.json` (`TECH-C7B4579EC3730A9D`)
**Source validation:** `imported`

## When to use

- Insecure Bank v2 solutions
- general
- Unknown

## Steps

### 1. Flawed Broadcast Receivers

In AndroidManifest.xml, we have this code: You can learn more about it over here and here. Essentially, a broadcast receiver is a form of intent. Intents themselves are of two types: explicit and implicit. Explicit intents need the exact application name that is supposed to handle the action, whereas implicit intents can give you the option to choose between several apps that can handle the intent. "By declaring an intent filter for an activity, you make it possible for other apps to directly st Documented artifact:

**Expected:** We see that it uses the class MyBroadCastReceiver.

### 2. Flawed Broadcast Receivers (command 2)

In AndroidManifest.xml, we have this code: You can learn more about it over here and here. Essentially, a broadcast receiver is a form of intent. Intents themselves are of two types: explicit and implicit. Explicit intents need the exact application name that is supposed to handle the action, whereas implicit intents can give you the option to choose between several apps that can handle the intent. "By declaring an intent filter for an activity, you make it possible for other apps to directly st Documented artifact: String phn = intent.getStringExtra("phonenumber"); String newpass = intent.getStringExtra("newpass");

**Expected:** We see that it uses the class MyBroadCastReceiver.

### 3. Flawed Broadcast Receivers (command 3)

In AndroidManifest.xml, we have this code: You can learn more about it over here and here. Essentially, a broadcast receiver is a form of intent. Intents themselves are of two types: explicit and implicit. Explicit intents need the exact application name that is supposed to handle the action, whereas implicit intents can give you the option to choose between several apps that can handle the intent. "By declaring an intent filter for an activity, you make it possible for other apps to directly st Documented artifact: public void broadcastChangepasswordSMS(String phoneNumber, String pass) { if (TextUtils.isEmpty(phoneNumber.toString().trim())) { System.out.println("Phone number Invalid."); return; } Intent smsIntent = new Intent(); smsIntent.setAction("theBroadcast"); smsIntent.putExtra("phonenumber", phoneNumber); smsIntent.putExtra("newpass", pass); sendBroadcast(smsIntent); }

**Expected:** We see that it uses the class MyBroadCastReceiver.

### 4. Weak change password implementation

Client-side check requires password to be complex, but can be circumvented by intercepting and modifying request through a proxy. Documented artifact: POST /changepassword HTTP/1.1 Content-Length: 46 Content-Type: application/x-www-form-urlencoded Host: {target_ip}:8888 Connection: close User-Agent: Apache-HttpClient/UNAVAILABLE (java 1.4) username=dinesh&newpassword=dinesh

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

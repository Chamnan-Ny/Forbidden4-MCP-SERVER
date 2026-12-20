# Insecure Bank v2 solutions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7B4579EC3730A9D`
> Repository: jesusgavancho/obsidian
> Original path: labs/mobile/ibv2.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/ibv2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The server starts running on port 8888. Install the app on your phone and connect to the same network as the server. After opening the app on your phone, go to preferences and add your server's IP and port number. Log in using the credentials given in the documentation. Checklist [x] Flawed Broadcast Receivers [x] Intent Sniffing and Injection [x] Weak Authorization mechanism [ ] Local Encryption issues [ ] Vulnerable Activity Components [ ] Root Detection and Bypass [ ] Emulator Detection and Bypass [ ] Insecure Content Provider access [ ] Insecure Webview implementation [ ] Weak Cryptography implementation [ ] Application Patching [ ] Sensitive Information in Memory [ ] Insecure Logging me

## Concept

The server starts running on port 8888. Install the app on your phone and connect to the same network as the server. After opening the app on your phone, go to preferences and add your server's IP and port number. Log in using the credentials given in the documentation. Checklist [x] Flawed Broadcast Receivers [x] Intent Sniffing and Injection [x] Weak Authorization mechanism [ ] Local Encryption issues [ ] Vulnerable Activity Components [ ] Root Detection and Bypass [ ] Emulator Detection and Bypass [ ] Insecure Content Provider access [ ] Insecure Webview implementation [ ] Weak Cryptography implementation [ ] Application Patching [ ] Sensitive Information in Memory [ ] Insecure Logging me

## Objective

Reproduce the documented solution for Insecure Bank v2 solutions and recover the flag.

## Prerequisites

- The server starts running on port 8888. Install the app on your phone and connect to the same network as the server. After opening the app on your phone, go to preferences and add your server's IP and port number. Log in using the credentials given in the documentation. Checklist [x] Flawed Broadcast Receivers [x] Intent Sniffing and Injection [x] Weak Authorization mechanism [ ] Local Encryption  Install: pip install -r requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flawed Broadcast Receivers
- Flawed Broadcast Receivers (command 2)
- Flawed Broadcast Receivers (command 3)
- Weak change password implementation

## Tools

python, strings, file, git

## Phases

### analysis: Flawed Broadcast Receivers

In AndroidManifest.xml, we have this code: You can learn more about it over here and here. Essentially, a broadcast receiver is a form of intent. Intents themselves are of two types: explicit and implicit. Explicit intents need the exact application name that is supposed to handle the action, whereas implicit intents can give you the option to choose between several apps that can handle the intent. "By declaring an intent filter for an activity, you make it possible for other apps to directly st

Documented artifact:

**Expected:** We see that it uses the class MyBroadCastReceiver.

### analysis: Flawed Broadcast Receivers (command 2)

In AndroidManifest.xml, we have this code: You can learn more about it over here and here. Essentially, a broadcast receiver is a form of intent. Intents themselves are of two types: explicit and implicit. Explicit intents need the exact application name that is supposed to handle the action, whereas implicit intents can give you the option to choose between several apps that can handle the intent. "By declaring an intent filter for an activity, you make it possible for other apps to directly st

Documented artifact:
String phn = intent.getStringExtra("phonenumber");
String newpass = intent.getStringExtra("newpass");

**Expected:** We see that it uses the class MyBroadCastReceiver.

### analysis: Flawed Broadcast Receivers (command 3)

In AndroidManifest.xml, we have this code: You can learn more about it over here and here. Essentially, a broadcast receiver is a form of intent. Intents themselves are of two types: explicit and implicit. Explicit intents need the exact application name that is supposed to handle the action, whereas implicit intents can give you the option to choose between several apps that can handle the intent. "By declaring an intent filter for an activity, you make it possible for other apps to directly st

Documented artifact:
public void broadcastChangepasswordSMS(String phoneNumber, String pass) {

    if (TextUtils.isEmpty(phoneNumber.toString().trim())) {
        System.out.println("Phone number Invalid.");
        return;
    }

    Intent smsIntent = new Intent();
    smsIntent.setAction("theBroadcast");
    smsIntent.putExtra("phonenumber", phoneNumber);
    smsIntent.putExtra("newpass", pass);
    sendBroadcast(smsIntent);

}

**Expected:** We see that it uses the class MyBroadCastReceiver.

### analysis: Weak change password implementation

Client-side check requires password to be complex, but can be circumvented by intercepting and modifying request through a proxy.

Documented artifact:
POST /changepassword HTTP/1.1
Content-Length: 46
Content-Type: application/x-www-form-urlencoded
Host: {target_ip}:8888
Connection: close
User-Agent: Apache-HttpClient/UNAVAILABLE (java 1.4)

username=dinesh&newpassword=dinesh

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/mobile/ibv2.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/ibv2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

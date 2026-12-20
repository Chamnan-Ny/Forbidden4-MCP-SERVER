# Blocking main page to steal postmessage

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E5DF12EAD873A62B`
> Repository: shishirsub10/hacktricks
> Original path: pentesting-web/postmessage-vulnerabilities/blocking-main-page-to-steal-postmessage.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/postmessage-vulnerabilities/blocking-main-page-to-steal-postmessage.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

According to this Terjanq writeup blob documents created from null origins are isolated for security benefits, which means that if you maintain busy the main page, the iframe page is going to be executed. Basically in that challenge an isolated iframe is executed and right after it's loaded the parent page is going to send a post message with the flag.\ However, that postmessage communication is vulnerable to XSS (the iframe can execute JS code). Therefore, the goal of the attacker is to let the parent create the iframe, but before let the parent page send the sensitive data (flag) keep it busy and send the payload to the iframe. While the parent is busy the iframe executes the payload which

## Concept

According to this Terjanq writeup blob documents created from null origins are isolated for security benefits, which means that if you maintain busy the main page, the iframe page is going to be executed. Basically in that challenge an isolated iframe is executed and right after it's loaded the parent page is going to send a post message with the flag.\ However, that postmessage communication is vulnerable to XSS (the iframe can execute JS code). Therefore, the goal of the attacker is to let the parent create the iframe, but before let the parent page send the sensitive data (flag) keep it busy and send the payload to the iframe. While the parent is busy the iframe executes the payload which

## Objective

Reproduce the documented solution for Blocking main page to steal postmessage and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Winning RCs with Iframes
- Winning RCs with Iframes (command 2)

## Phases

### analysis: Winning RCs with Iframes

According to this Terjanq writeup blob documents created from null origins are isolated for security benefits, which means that if you maintain busy the main page, the iframe page is going to be executed. Basically in that challenge an isolated iframe is executed and right after it's loaded the parent page is going to send a post message with the flag.\ However, that postmessage communication is vulnerable to XSS (the iframe can execute JS code). Therefore, the goal of the attacker is to let the

```javascript
window.addEventListener('message', (e) => {
    if (e.data == 'blob loaded') {
        $("#previewModal").modal();
    }
});
```

### analysis: Winning RCs with Iframes (command 2)

According to this Terjanq writeup blob documents created from null origins are isolated for security benefits, which means that if you maintain busy the main page, the iframe page is going to be executed. Basically in that challenge an isolated iframe is executed and right after it's loaded the parent page is going to send a post message with the flag.\ However, that postmessage communication is vulnerable to XSS (the iframe can execute JS code). Therefore, the goal of the attacker is to let the

```bash
const buffer = new Uint8Array(1e7);
win?.postMessage(buffer, '*', [buffer.buffer]);
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `pentesting-web/postmessage-vulnerabilities/blocking-main-page-to-steal-postmessage.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/pentesting-web/postmessage-vulnerabilities/blocking-main-page-to-steal-postmessage.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

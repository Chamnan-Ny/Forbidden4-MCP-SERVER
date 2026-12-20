# gomail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69CAA34D1778F6A3`
> Repository: WheeledCord/DownUnderCTF-2025-Writeup
> Original path: gomail/WRITEUP.md
> Source: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/gomail/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

gomail ====== web challenge with a go app where you need to exploit an integer overflow bug to bypass auth and read mc fat monke's emails 1. looked at the go code and saw there's two endpoints - /login and /emails 2. /emails needs admin token to see mc-fat@monke.zip's emails (which has the flag) 3. /login either validates password for mc-fat@monke.zip or creates guest session 4. password for mc fat monke is random 64 bytes so can't brute force 5. noticed the session token creation has integer overflow bug in email length handling the bug is in claims.go where email length gets cast to uint16: 6. crafted payload email that overflows length to make token think email is just "mc-fat@monke.zip" 7. payload structure: "mc-fat@monke.zip" + padding + isAdmin_override + filler 8. sent login request with the long email, got back admin token 9. used token to call /emails and got the flag flag: DUCT

## Concept

gomail ====== web challenge with a go app where you need to exploit an integer overflow bug to bypass auth and read mc fat monke's emails 1. looked at the go code and saw there's two endpoints - /login and /emails 2. /emails needs admin token to see mc-fat@monke.zip's emails (which has the flag) 3. /login either validates password for mc-fat@monke.zip or creates guest session 4. password for mc fat monke is random 64 bytes so can't brute force 5. noticed the session token creation has integer overflow bug in email length handling the bug is in claims.go where email length gets cast to uint16: 6. crafted payload email that overflows length to make token think email is just "mc-fat@monke.zip" 7. payload structure: "mc-fat@monke.zip" + padding + isAdmin_override + filler 8. sent login request with the long email, got back admin token 9. used token to call /emails and got the flag flag: DUCT

## Objective

Reproduce the documented solution for gomail and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```go
func (ss *SessionSerializer) writeLength(l int) {
    el := uint16(l) // overflow here if email > 65535 chars
    // ... writes only 2 bytes for length
}

func (ss *SessionSerializer) writeEmail(email string) {
    ss.writeLength(len(email))
    ss.buf.WriteString(email) // but writes full email
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
email = "mc-fat@monke.zip" + "z"*8 + "t" + "A"*((1 << 16) - 9)
```

## Source

- Repository: `WheeledCord/DownUnderCTF-2025-Writeup`
- Path: `gomail/WRITEUP.md`
- Commit: `0b5d25fadda7a8e17ec3c153c3a66d22c721fab7`
- URL: https://github.com/WheeledCord/DownUnderCTF-2025-Writeup/blob/0b5d25fadda7a8e17ec3c153c3a66d22c721fab7/gomail/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

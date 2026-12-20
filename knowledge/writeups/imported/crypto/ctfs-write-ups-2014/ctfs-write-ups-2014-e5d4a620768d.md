# Hack.lu CTF 2014: Hidden in ρlaιn sιght

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C13487C9AAE7F0C6`
> Repository: ctfs/write-ups-2014
> Original path: hack-lu-ctf-2014/hidden-in-plain-sight/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/hidden-in-plain-sight/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Hack Lu CTF 2014
**Difficulty:** 

## Description

The provided JavaScript source code reveals that the file access tokens are encrypted as follows: HMAC_SECRET is generated as follows: So, it looks like that’s a randomly generated value that gets regenerated whenever the service is restarted. This would make it impossible to figure out the access token for a given file — in this case, testuser/files/flag.txt. However, inside the for loop, two different variable names are actually being used: one is HMAC_S\u0395CRET with U+0395 GREEK CAPITAL LETTER EPSILON, and the other is just HMAC_SECRET in plain ASCII. This can be observed using a hex viewer. Because of that, the HMAC_SECRET that is used is always the same value: the empty string! The au

## Concept

The provided JavaScript source code reveals that the file access tokens are encrypted as follows: HMAC_SECRET is generated as follows: So, it looks like that’s a randomly generated value that gets regenerated whenever the service is restarted. This would make it impossible to figure out the access token for a given file — in this case, testuser/files/flag.txt. However, inside the for loop, two different variable names are actually being used: one is HMAC_S\u0395CRET with U+0395 GREEK CAPITAL LETTER EPSILON, and the other is just HMAC_SECRET in plain ASCII. This can be observed using a hex viewer. Because of that, the HMAC_SECRET that is used is always the same value: the empty string! The au

## Objective

Reproduce the documented solution for Hack.lu CTF 2014: Hidden in ρlaιn sιght and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

curl, file

## Phases

### analysis: Write-up

The provided JavaScript source code reveals that the file access tokens are encrypted as follows: HMAC_SECRET is generated as follows: So, it looks like that’s a randomly generated value that gets regenerated whenever the service is restarted. This would make it impossible to figure out the access token for a given file — in this case, testuser/files/flag.txt. However, inside the for loop, two different variable names are actually being used: one is HMAC_S\u0395CRET with U+0395 GREEK CAPITAL LET

```js
function hmac_sign(path) {
  var hmac = crypto.createHmac('sha256', HMAC_SECRET)
  hmac.update(path)
  return hmac.digest('hex')
}
```

**Expected:** reveals that the file access tokens are encrypted as follows: HMAC_SECRET is generated as follows: So, it looks like that’s a randomly generated value that gets regenerated whenever the service is restarted.

### analysis: Write-up (command 2)

The provided JavaScript source code reveals that the file access tokens are encrypted as follows: HMAC_SECRET is generated as follows: So, it looks like that’s a randomly generated value that gets regenerated whenever the service is restarted. This would make it impossible to figure out the access token for a given file — in this case, testuser/files/flag.txt. However, inside the for loop, two different variable names are actually being used: one is HMAC_S\u0395CRET with U+0395 GREEK CAPITAL LET

```js
var HMAC_SECRET = ''
for (var i=0; i<20; i++) {
  HMAC_SΕCRET = HMAC_SECRET + (Math.random()+'').substr(2)
}
```

**Expected:** reveals that the file access tokens are encrypted as follows: HMAC_SECRET is generated as follows: So, it looks like that’s a randomly generated value that gets regenerated whenever the service is restarted.

### analysis: Write-up (command 3)

The provided JavaScript source code reveals that the file access tokens are encrypted as follows: HMAC_SECRET is generated as follows: So, it looks like that’s a randomly generated value that gets regenerated whenever the service is restarted. This would make it impossible to figure out the access token for a given file — in this case, testuser/files/flag.txt. However, inside the for loop, two different variable names are actually being used: one is HMAC_S\u0395CRET with U+0395 GREEK CAPITAL LET

```js
res.redirect('/files/'+user+'/'+file+'/'+hmac_sign(user+'/'+file))
```

**Expected:** reveals that the file access tokens are encrypted as follows: HMAC_SECRET is generated as follows: So, it looks like that’s a randomly generated value that gets regenerated whenever the service is restarted.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hack-lu-ctf-2014/hidden-in-plain-sight/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/hidden-in-plain-sight/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

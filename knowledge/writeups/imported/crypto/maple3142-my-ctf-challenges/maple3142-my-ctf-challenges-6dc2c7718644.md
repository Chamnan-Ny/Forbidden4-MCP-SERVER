# Secure Paste

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F60E80334D009F87`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2022/Secure Paste/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202022/Secure%20Paste/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** HITCON CTF 2022
**Difficulty:** 

## Description

Welcome to Secure Paste™, an end-to-end encrypted paste sharing service. Paste content will be encrypted at client-side so the server can only see the ciphertext. If you find any bugs please report to the admin here.

## Concept

Welcome to Secure Paste™, an end-to-end encrypted paste sharing service. Paste content will be encrypted at client-side so the server can only see the ciphertext. If you find any bugs please report to the admin here.

## Objective

Reproduce the documented solution for Secure Paste and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- JSONP callback injection
- JSONP callback injection (command 2)
- cu.decrypt` called with wrong `this
- cu.decrypt` called with wrong `this` (command 2)

## Tools

python, sage

## Phases

### exploitation: JSONP callback injection

In app/views/paste.ejs we see this: Since id is user controlled, we can set id to random_id?callback=alert# then the returned response will be: But this JSONP feature is provided by express.js, which remove some bad characters so we can't get XSS from this.

```javascript
window.onload = () => {
    const id = new URLSearchParams(location.search).get('id')
    const script = document.createElement('script')
    script.src = `/api/pastes/${id}?callback=load`
    script.nonce = ''
    document.body.appendChild(script)
}
```

**Expected:** we see this: Since id is user controlled, we can set id to random_id?callback=alert# then the returned response will be: But this JSONP feature is provided by express.

### exploitation: JSONP callback injection (command 2)

In app/views/paste.ejs we see this: Since id is user controlled, we can set id to random_id?callback=alert# then the returned response will be: But this JSONP feature is provided by express.js, which remove some bad characters so we can't get XSS from this.

```javascript
/**/ typeof alert === 'function' && alert(...)
```

**Expected:** we see this: Since id is user controlled, we can set id to random_id?callback=alert# then the returned response will be: But this JSONP feature is provided by express.

### exploitation: `cu.decrypt` called with wrong `this`

Still, in app/views/paste.ejs we see this: with CryptoUtils defined as: Although it isn't obvious, but any people who are familiar with JavaScript should know that this is not bound to CryptoUtils instance in cu.decrypt function. Instead, the this is bound to window inside decrypt. It is easy to verify this by setting a breakpoint inside the decrypt function. So what does this means? This means the decryption algorithm name comes from window.name, which is controllable by us! But if it is from w

```javascript
const cu = new CryptoUtils()
// ...
const getContent = fputils.acompose(updateTitleAndGetContent, JSON.parse, utils.textDecode, cu.decrypt)
```

**Expected:** we see this: with CryptoUtils defined as: Although it isn't obvious, but any people who are familiar with JavaScript should know that this is not bound to CryptoUtils instance in cu.

### exploitation: `cu.decrypt` called with wrong `this` (command 2)

Still, in app/views/paste.ejs we see this: with CryptoUtils defined as: Although it isn't obvious, but any people who are familiar with JavaScript should know that this is not bound to CryptoUtils instance in cu.decrypt function. Instead, the this is bound to window inside decrypt. It is easy to verify this by setting a breakpoint inside the decrypt function. So what does this means? This means the decryption algorithm name comes from window.name, which is controllable by us! But if it is from w

```javascript
function CryptoUtils() {
    this.name ||= 'AES-GCM'
    this.additionalData ||= utils.textEncode('Secure Paste Encrypted Data')
}
// ...
CryptoUtils.prototype.decrypt = async function (obj) {
    const ctx = { ...obj, name: this.name, additionalData: this.additionalData }
    const key = await crypto.subtle.importKey(ctx.key.type, ctx.key.data, ctx, true, ['decrypt'])
    return new Uint8Array(await crypto.subtle.decrypt(ctx, key, ctx.ct))
}
```

**Expected:** we see this: with CryptoUtils defined as: Although it isn't obvious, but any people who are familiar with JavaScript should know that this is not bound to CryptoUtils instance in cu.

### exploitation: `cu.decrypt` called with wrong `this` (command 3)

Still, in app/views/paste.ejs we see this: with CryptoUtils defined as: Although it isn't obvious, but any people who are familiar with JavaScript should know that this is not bound to CryptoUtils instance in cu.decrypt function. Instead, the this is bound to window inside decrypt. It is easy to verify this by setting a breakpoint inside the decrypt function. So what does this means? This means the decryption algorithm name comes from window.name, which is controllable by us! But if it is from w

```javascript
const bundlejs = (() => {
	// poor man's javascript bundler
	const DIR = 'static/js'
	let js = ''
	for (const f of ['utils.js', 'crypto.js', 'fputils.js', 'jsonplus.js']) {
		js += fs.readFileSync(`${DIR}/${f}`, 'utf-8') + '\n'
	}
	return js
})()
```

**Expected:** we see this: with CryptoUtils defined as: Although it isn't obvious, but any people who are familiar with JavaScript should know that this is not bound to CryptoUtils instance in cu.

### exploitation: CSP Bypass

Now we can inject arbitrary HTML into the page, but the page still have a CSP rule need to be bypassed: Paste this into CSP Evaluator and you will see that base-uri is missing here, so we can use the classic combined with "> to bypass right? If you tried this and you will still get a CSP error because it is missing a nonce, so this doesn't work. The intended CSP bypass is to notice that the page use window.onload assignment here: As you can see, what it does is to load a script nonce. So after t

Documented artifact:
default-src 'self'; script-src 'self' 'nonce-847db7aeb5c44a033b5d34c55a18879a'; style-src 'self' 'unsafe-inline'; img-src *; frame-src 'none'; object-src 'none'

**Fallback:** If you tried this and you will still get a CSP error because it is missing a nonce, so this doesn't work.

### exploitation: CSP Bypass (command 2)

Now we can inject arbitrary HTML into the page, but the page still have a CSP rule need to be bypassed: Paste this into CSP Evaluator and you will see that base-uri is missing here, so we can use the classic combined with "> to bypass right? If you tried this and you will still get a CSP error because it is missing a nonce, so this doesn't work. The intended CSP bypass is to notice that the page use window.onload assignment here: As you can see, what it does is to load a script nonce. So after t

```javascript
window.onload = () => {
    const id = new URLSearchParams(location.search).get('id')
    const script = document.createElement('script')
    script.src = `/api/pastes/${id}?callback=load`
    script.nonce = ''
    document.body.appendChild(script)
}
```

**Fallback:** If you tried this and you will still get a CSP error because it is missing a nonce, so this doesn't work.

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2022/Secure Paste/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202022/Secure%20Paste/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

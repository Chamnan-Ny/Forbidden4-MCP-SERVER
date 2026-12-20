# Canvas

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-61EB908F0C6889C7`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2023/Canvas/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/Canvas/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** HITCON CTF 2023
**Difficulty:** 

## Description

A safer and faster alternative to Dwitter.

## Concept

A safer and faster alternative to Dwitter.

## Objective

Reproduce the documented solution for Canvas and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Escaping JS Jail
- Escaping JS Jail (command 2)
- Escaping Web Worker
- Escaping Web Worker (command 2)

## Tools

file, docker

## Phases

### analysis: Escaping JS Jail

There are probably many ways to do it. The eastiest one is to get the global from this of a new function: another way is to abuse V8 Stack Trace API: both of them will show a [object DedicatedWorkerGlobalScope], which is a global object of a web worker. BTW, I didn't catch the easier one before the CTF :cry: Only the stack trace api is my intended solution.

```javascript
(function(){ throw { message: this } })()
```

**Expected:** show a [object DedicatedWorkerGlobalScope], which is a global object of a web worker.

### analysis: Escaping JS Jail (command 2)

There are probably many ways to do it. The eastiest one is to get the global from this of a new function: another way is to abuse V8 Stack Trace API: both of them will show a [object DedicatedWorkerGlobalScope], which is a global object of a web worker. BTW, I didn't catch the easier one before the CTF :cry: Only the stack trace api is my intended solution.

```javascript
try {
	null.f()
} catch (e) {
	TypeError = e.constructor
}
Error = TypeError.prototype.__proto__.constructor
Error.prepareStackTrace = (err, structuredStackTrace) => structuredStackTrace
try{
	null.f()
} catch(e) {
	const g = e.stack[2].getFunction().arguments[0].target
	if (g) { throw { message: g } }
}
```

**Expected:** show a [object DedicatedWorkerGlobalScope], which is a global object of a web worker.

### analysis: Escaping Web Worker

Arbitrary code execution in a web worker doesn't give you a way to access localStorage, so you still need to get out of it. The fact that web worker isn't a secure way to sandbox JavaScript code is because it still same-origin as the main page, so you can still do a lot of things like fetch easily. But that's is completely useless here as this challenge is actually a static website, there is no server-side logic to exploit :P Another thing that you can do with this same-origin privilege is to cr

```javascript
(function(){
	const u = this.URL.createObjectURL(new this.Blob(['peko'], { type: 'text/html' }))
	throw { message: u }
})()
```

**Expected:** show you a page with a big, bold peko text on it, and you can open the console to check the origin is still the same.

### analysis: Escaping Web Worker (command 2)

Arbitrary code execution in a web worker doesn't give you a way to access localStorage, so you still need to get out of it. The fact that web worker isn't a secure way to sandbox JavaScript code is because it still same-origin as the main page, so you can still do a lot of things like fetch easily. But that's is completely useless here as this challenge is actually a static website, there is no server-side logic to exploit :P Another thing that you can do with this same-origin privilege is to cr

```javascript
worker.addEventListener('message', function (event) {
	if (event.data.type === 'error') {
		document.getElementById('error-output').setHTML(event.data.content)
	}
})
```

**Expected:** show you a page with a big, bold peko text on it, and you can open the console to check the origin is still the same.

### analysis: Escaping Web Worker (command 3)

Arbitrary code execution in a web worker doesn't give you a way to access localStorage, so you still need to get out of it. The fact that web worker isn't a secure way to sandbox JavaScript code is because it still same-origin as the main page, so you can still do a lot of things like fetch easily. But that's is completely useless here as this challenge is actually a static website, there is no server-side logic to exploit :P Another thing that you can do with this same-origin privilege is to cr

```javascript
(function(){
	const u = this.URL.createObjectURL(new this.Blob(['peko'], { type: 'text/html' }))
	this.postMessage({ type: 'error', content: 'hello' + '' })
})()
```

**Expected:** show you a page with a big, bold peko text on it, and you can open the console to check the origin is still the same.

### exploitation: Bypassing CSP

Now you can have arbitrary HTML displayed on the same origin, but blob URL still inherit the CSP policy so you still need to find a way around it: There isn't much possibility to try as there is only two scripts: main.js and worker.js. Apparently main.js is not exploitable, so the only candidate is worker.js. Thanks to the similarity between worker globals and window globals, worker.js actually works just fine when being included in window context, so all you need is to postMessage from another

Documented artifact:
default-src 'self' 'unsafe-eval'

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2023/Canvas/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/Canvas/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

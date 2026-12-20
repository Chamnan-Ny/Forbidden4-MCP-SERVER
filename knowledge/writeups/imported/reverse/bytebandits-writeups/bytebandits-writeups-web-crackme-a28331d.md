# Web Crackme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-26EC70F4701418B8`
> Repository: ByteBandits/writeups
> Original path: inferno-ctf-2019/rev/webcrackme/vn-ki/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/inferno-ctf-2019/rev/webcrackme/vn-ki/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Inferno CTF 2019
**Difficulty:** 

## Description

http://{target_ip}:17030/#challenge Looking at sources, we see some code is constructed and evaled and there are 2 wasm functions. Put a breakpoint in one of the function and enter some input. Go up the call stack. We will see the generated evaled script. In the console, check the variable finalres Converting to ascii, we get the flag.

## Concept

Reproduce the documented solution for Web Crackme and recover the flag.

## Objective

Reproduce the documented solution for Web Crackme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- wasm

## Phases

### analysis: Pts: 399

http://{target_ip}:17030/#challenge Looking at sources, we see some code is constructed and evaled and there are 2 wasm functions. Put a breakpoint in one of the function and enter some input. Go up the call stack. We will see the generated evaled script. In the console, check the variable finalres Converting to ascii, we get the flag.

```js
async execute() {

			var key = document.getElementById('key').value;
			var stringFromKey = "";
			for (var i = 0; i < key.length; i++) {
  				stringFromKey+=key.charCodeAt(i).toString(16);
			}
            const parsedWat = wabtCompiler.parseWat("", this.wat);
            const buffer = parsedWat.toBinary({}).buffer;
            const wasmModule = await WebAssembly.compile(buffer);

            eval(this.js);

            return 0;
        }
```

**Expected:** we see some code is constructed and evaled and there are 2 wasm functions.

### analysis: Pts: 399 (command 2)

http://{target_ip}:17030/#challenge Looking at sources, we see some code is constructed and evaled and there are 2 wasm functions. Put a breakpoint in one of the function and enter some input. Go up the call stack. We will see the generated evaled script. In the console, check the variable finalres Converting to ascii, we get the flag.

```js
const wasmInstance = new WebAssembly.Instance(wasmModule, {});
const { myFunction1,myFunction2 } = wasmInstance.exports;

let res1 = myFunction1().toString(16);
let res2 = myFunction2().toString(16);

let finalres = res1 + res2;

if (finalres ==  stringFromKey){
	alert("Here you go <REDACTED_FLAG>");
}
else{
	
	alert("Naah, Remember I'm the future!!");
	
}
```

**Expected:** we see some code is constructed and evaled and there are 2 wasm functions.

### analysis: Pts: 399 (command 3)

http://{target_ip}:17030/#challenge Looking at sources, we see some code is constructed and evaled and there are 2 wasm functions. Put a breakpoint in one of the function and enter some input. Go up the call stack. We will see the generated evaled script. In the console, check the variable finalres Converting to ascii, we get the flag.

Documented artifact:
>finalres
"665579592d4d6539"

**Expected:** we see some code is constructed and evaled and there are 2 wasm functions.

## Source

- Repository: `ByteBandits/writeups`
- Path: `inferno-ctf-2019/rev/webcrackme/vn-ki/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/inferno-ctf-2019/rev/webcrackme/vn-ki/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

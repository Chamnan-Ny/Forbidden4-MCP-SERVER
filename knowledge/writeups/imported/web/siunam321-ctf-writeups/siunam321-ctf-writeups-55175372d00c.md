# open-source

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2C06230579204AB8`
> Repository: siunam321/CTF-Writeups
> Original path: San-Diego-CTF-2024/Web/open-source/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/San-Diego-CTF-2024/Web/open-source/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** San Diego CTF 2024
**Difficulty:** 

## Description

Solved by: @siunam 106 solves / 100 points Difficulty: Easy Author: Sean Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Solved by: @siunam 106 solves / 100 points Difficulty: Easy Author: Sean Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for open-source and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Find the Flag
- Find the Flag (command 2)
- Find the Flag (command 3)

## Tools

burpsuite, file

## Phases

### enumeration: Enumeration

Index page: In here, we can submit a flag and the application will check whether the flag is correct or not in our browser console. Let's try it! As expected, our testing flag is wrong. Burp Suite HTTP history: By checking our HTTP history, the flag checking logic seems to be done on our client-side. Hmm... I wonder how it works... In our browser console, we can view the source in the "Debugger" by clicking the "index.js:1" link: Which pops up this JavaScript source map file (index.js.map): When

```javascript
const form = document.getElementById('form')
form.onsubmit = () => {
  console.log('Checking flag...!')
  alert(
    document.querySelector('[name=flag]').value === '<REDACTED_FLAG>'
      ? 'true!! this is the FAKE flag'
      : 'false'
  )
}

console.log('Flag checker time!')

//
console.log(require('moment').__LIB_ID)
```

**Expected:** [...]var xS=P3;var PS={};var kS=()=>"a";var ES=()=>"c",OS=()=>"d";var M1=()=>"f",TS=()=>"g",CS=()=>"l",N3=()=>"n",A3=()=>"p",DS=()=>"s",RS=()=>"t",L3=()=>"e",MS={not:N3,particularly:A3,interesting:L3};console.log("Flag checker time!");what.addEventListener("submit",()=>{console.log("Checking flag...!"),alert(new FormData(what).get(M1()+CS()+kS()+TS())===[DS,OS,ES,RS,M1,()=>`{${Object.keys(MS).join("_")}}`].map(e=>e()).join("")?"true!! this is the real flag":"false")});console.log(`{${Object.keys({...r0,...I3,...F3,...PS,...U3,...W3,...R1}).join("}{")}}`.length);})();

### flag_recovery: Find the Flag

First, we can go to js-beautify to clean the code: Much better now! Then, in the submit event listener, we can see that this alert() global function: What it does is basically this: Hence, we can get the real flag by executing this: Nice! We got the flag! Flag: <REDACTED_FLAG>

```javascript
var xS = P3;
var PS = {};
var kS = () => "a";

var ES = () => "c",
    OS = () => "d";
var M1 = () => "f",
    TS = () => "g",
    CS = () => "l",
    N3 = () => "n",
    A3 = () => "p",
    DS = () => "s",
    RS = () => "t",
    L3 = () => "e",
    MS = {
        not: N3,
        particularly: A3,
        interesting: L3
    };

console.log("Flag checker time!");

what.addEventListener("submit", () => {
    console.log("Checking flag...!")
    alert(new FormData(what).get(M1() + CS() + kS() + TS()) === [DS, OS, ES, RS, M1, () => `{${Object.keys(MS).join("_")}}`].map(e => e()).join("") ? "true!! this is the real flag" : "false")
});
console.log(`{${Object.keys({...r0,...I3,...F3,...PS,...U3,...W3,...R1}).join("}{")}}`.length);
})();
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/open-source)-[2024.05.13|16:53:12(HKT)]
└> nodejs       
[...]
> var ES = () => "c",
...     OS = () => "d";
undefined
> var M1 = () => "f",
...     TS = () => "g",
...     CS = () => "l",
...     N3 = () => "n",
...     A3 = () => "p",
...     DS = () => "s",
...     RS = () => "t",
...     L3 = () => "e",
...     MS = {
...         not: N3,
...         particularly: A3,
...         interesting: L3
...     };
undefined
> 
> let realFlag = [DS, OS, ES, RS, M1, () => `{${Object.keys(MS).join("_")}}`].map(e => e()).join("");
undefined
> console.log(realFlag);
<REDACTED_FLAG>
undefined

### flag_recovery: Find the Flag (command 2)

First, we can go to js-beautify to clean the code: Much better now! Then, in the submit event listener, we can see that this alert() global function: What it does is basically this: Hence, we can get the real flag by executing this: Nice! We got the flag! Flag: <REDACTED_FLAG>

```javascript
alert(new FormData(what).get(M1() + CS() + kS() + TS()) === [DS, OS, ES, RS, M1, () => `{${Object.keys(MS).join("_")}}`].map(e => e()).join("") ? "true!! this is the real flag" : "false")
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/open-source)-[2024.05.13|16:53:12(HKT)]
└> nodejs       
[...]
> var ES = () => "c",
...     OS = () => "d";
undefined
> var M1 = () => "f",
...     TS = () => "g",
...     CS = () => "l",
...     N3 = () => "n",
...     A3 = () => "p",
...     DS = () => "s",
...     RS = () => "t",
...     L3 = () => "e",
...     MS = {
...         not: N3,
...         particularly: A3,
...         interesting: L3
...     };
undefined
> 
> let realFlag = [DS, OS, ES, RS, M1, () => `{${Object.keys(MS).join("_")}}`].map(e => e()).join("");
undefined
> console.log(realFlag);
<REDACTED_FLAG>
undefined

### flag_recovery: Find the Flag (command 3)

First, we can go to js-beautify to clean the code: Much better now! Then, in the submit event listener, we can see that this alert() global function: What it does is basically this: Hence, we can get the real flag by executing this: Nice! We got the flag! Flag: <REDACTED_FLAG>

```javascript
let flagFormInputValue = new FormData(what).get("flag");
let realFlag = [DS, OS, ES, RS, M1, () => `{${Object.keys(MS).join("_")}}`].map(e => e()).join("");

if (flagFormInputValue === realFlag) {
    alert("true!! this is the real flag");
} else {
    alert("false");
}
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/open-source)-[2024.05.13|16:53:12(HKT)]
└> nodejs       
[...]
> var ES = () => "c",
...     OS = () => "d";
undefined
> var M1 = () => "f",
...     TS = () => "g",
...     CS = () => "l",
...     N3 = () => "n",
...     A3 = () => "p",
...     DS = () => "s",
...     RS = () => "t",
...     L3 = () => "e",
...     MS = {
...         not: N3,
...         particularly: A3,
...         interesting: L3
...     };
undefined
> 
> let realFlag = [DS, OS, ES, RS, M1, () => `{${Object.keys(MS).join("_")}}`].map(e => e()).join("");
undefined
> console.log(realFlag);
<REDACTED_FLAG>
undefined

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `San-Diego-CTF-2024/Web/open-source/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/San-Diego-CTF-2024/Web/open-source/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

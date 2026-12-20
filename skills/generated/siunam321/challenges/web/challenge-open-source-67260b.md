---
id: challenge-open-source-67260b
name: open-source
description: Solved by: @siunam 106 solves / 100 points Difficulty: Easy Author: Sean Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [open-source, general, san diego ctf 2024]
tools: [burpsuite, file]
artifacts: [.log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-55175372d00c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# open-source

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-55175372d00c.json` (`TECH-2C06230579204AB8`)
**Source validation:** `imported`

## When to use

- open-source
- general
- San Diego CTF 2024

## Steps

### 1. Enumeration

Index page: In here, we can submit a flag and the application will check whether the flag is correct or not in our browser console. Let's try it! As expected, our testing flag is wrong. Burp Suite HTTP history: By checking our HTTP history, the flag checking logic seems to be done on our client-side. Hmm... I wonder how it works... In our browser console, we can view the source in the "Debugger" by clicking the "index.js:1" link: Which pops up this JavaScript source map file (index.js.map): When

```bash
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

**Expected:** [...]var xS=P3;var PS={};var kS=()=>"a";var ES=()=>"c",OS=()=>"d";var M1=()=>"f",TS=()=>"g",CS=()=>"l",N3=()=>"n",A3=()=>"p",DS=()=>"s",RS=()=>"t",L3=()=>"e",MS={not:N3,particularly:A3,interesting:L3};console.log("Flag checker time!");what.addEventListener("submit",()=>{console.log("Checking flag...!"),alert(new FormData(what).get(M1()+CS()+kS()+TS())===[DS,OS,ES,RS,M1,()=>`{${Object.keys(MS).join("_")}}`].map(e=>e()).join("")?"true!! this is the real flag":"false")});console.log(`{${Object.keys

### 2. Find the Flag

First, we can go to js-beautify to clean the code: Much better now! Then, in the submit event listener, we can see that this alert() global function: What it does is basically this: Hence, we can get the real flag by executing this: Nice! We got the flag! Flag: <REDACTED_FLAG>

```bash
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

**Expected:** ┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/open-source)-[2024.05.13|16:53:12(HKT)] └> nodejs [...] > var ES = () => "c", ... OS = () => "d"; undefined > var M1 = () => "f", ... TS = () => "g", ... CS = () => "l", ... N3 = () => "n", ... A3 = () => "p", ... DS = () => "s", ... RS = () => "t", ... L3 = () => "e", ... MS = { ... not: N3, ... particularly: A3, ... interesting: L3 ... }; undefined > > let realFlag = [DS, OS, ES, RS, M1, () => `{${Object.keys(MS).join("_")}}`].map(e => e()).join(

### 3. Find the Flag (command 2)

First, we can go to js-beautify to clean the code: Much better now! Then, in the submit event listener, we can see that this alert() global function: What it does is basically this: Hence, we can get the real flag by executing this: Nice! We got the flag! Flag: <REDACTED_FLAG>

```bash
alert(new FormData(what).get(M1() + CS() + kS() + TS()) === [DS, OS, ES, RS, M1, () => `{${Object.keys(MS).join("_")}}`].map(e => e()).join("") ? "true!! this is the real flag" : "false")
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/open-source)-[2024.05.13|16:53:12(HKT)] └> nodejs [...] > var ES = () => "c", ... OS = () => "d"; undefined > var M1 = () => "f", ... TS = () => "g", ... CS = () => "l", ... N3 = () => "n", ... A3 = () => "p", ... DS = () => "s", ... RS = () => "t", ... L3 = () => "e", ... MS = { ... not: N3, ... particularly: A3, ... interesting: L3 ... }; undefined > > let realFlag = [DS, OS, ES, RS, M1, () => `{${Object.keys(MS).join("_")}}`].map(e => e()).join(

### 4. Find the Flag (command 3)

First, we can go to js-beautify to clean the code: Much better now! Then, in the submit event listener, we can see that this alert() global function: What it does is basically this: Hence, we can get the real flag by executing this: Nice! We got the flag! Flag: <REDACTED_FLAG>

```bash
let flagFormInputValue = new FormData(what).get("flag");
let realFlag = [DS, OS, ES, RS, M1, () => `{${Object.keys(MS).join("_")}}`].map(e => e()).join("");

if (flagFormInputValue === realFlag) {
    alert("true!! this is the real flag");
} else {
    alert("false");
}
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/open-source)-[2024.05.13|16:53:12(HKT)] └> nodejs [...] > var ES = () => "c", ... OS = () => "d"; undefined > var M1 = () => "f", ... TS = () => "g", ... CS = () => "l", ... N3 = () => "n", ... A3 = () => "p", ... DS = () => "s", ... RS = () => "t", ... L3 = () => "e", ... MS = { ... not: N3, ... particularly: A3, ... interesting: L3 ... }; undefined > > let realFlag = [DS, OS, ES, RS, M1, () => `{${Object.keys(MS).join("_")}}`].map(e => e()).join(

## Placeholders to review

`REDACTED_FLAG`, `FAKE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

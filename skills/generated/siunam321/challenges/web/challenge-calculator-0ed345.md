---
id: challenge-calculator-0ed345
name: Calculator
description: Solved by: @siunam 46 solves / 100 points Difficulty: Easy Author: Sean Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆
category: web
triggers: [calculator, general, san diego ctf 2024]
tools: [burpsuite, python, file]
artifacts: [.log, .zip]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-ba416c7cf9fc
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Calculator

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-ba416c7cf9fc.json` (`TECH-FEE72066335BB910`)
**Source validation:** `imported`

## When to use

- Calculator
- general
- San Diego CTF 2024

## Steps

### 1. Enumeration

Index page: In here, we can submit math expressions, then the web application will evaluate the expression and response the result back to us: Burp Suite HTTP history: When we submit the form, it'll send a POST request to / with parameter expression. Hmm... There's not much we can do here, let's read this web application's source code! In this challenge, we can download a file: After reviewing the source code, we have the following findings: In the Dockerfile, the web application is running the

```bash
┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/calculator)-[2024.05.13|17:02:43(HKT)]
└> file calculator.zip
calculator.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/calculator)-[2024.05.13|17:02:44(HKT)]
└> unzip calculator.zip
Archive:  calculator.zip
  inflating: calculate.py
  inflating: Dockerfile
  inflating: expression_parser.ts
  inflating: index.ts
  inflating: result.html
   creating: static/
  inflating: static/index.css
  inflating: static/index.html
```

**Expected:** [...] # You might be wondering what the point of using Deno is if I'm just going to # remove all the security features. CMD deno run -A index.ts ... ┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/calculator)-[2024.05.13|17:08:44(HKT)] └> deno run -h [...] -A, --allow-all Allow all permissions. Learn more about permissions in Deno: https://deno.land/manual@v1.43.3/basics/permissions [...] ... [...] export type Expression = | { op: '+' | '-' | '*' | '/'; a: Expression; b: Expression } | { value: 

### 2. Enumeration (command 2)

Index page: In here, we can submit math expressions, then the web application will evaluate the expression and response the result back to us: Burp Suite HTTP history: When we submit the form, it'll send a POST request to / with parameter expression. Hmm... There's not much we can do here, let's read this web application's source code! In this challenge, we can download a file: After reviewing the source code, we have the following findings: In the Dockerfile, the web application is running the Documented artifact: const result = await new Deno.Command('python3.11', { args: ['calculate.py', JSON.stringify(parsed)] }).output()

**Expected:** [...] # You might be wondering what the point of using Deno is if I'm just going to # remove all the security features. CMD deno run -A index.ts ... ┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/calculator)-[2024.05.13|17:08:44(HKT)] └> deno run -h [...] -A, --allow-all Allow all permissions. Learn more about permissions in Deno: https://deno.land/manual@v1.43.3/basics/permissions [...] ... [...] export type Expression = | { op: '+' | '-' | '*' | '/'; a: Expression; b: Expression } | { value: 

### 3. Enumeration (command 3)

Index page: In here, we can submit math expressions, then the web application will evaluate the expression and response the result back to us: Burp Suite HTTP history: When we submit the form, it'll send a POST request to / with parameter expression. Hmm... There's not much we can do here, let's read this web application's source code! In this challenge, we can download a file: After reviewing the source code, we have the following findings: In the Dockerfile, the web application is running the Documented artifact: const error = decoder.decode(result.stderr).trim() const json = decoder.decode(result.stdout).trim() if (error.length > 0) { output = error } else if (json.startsWith('{') && json.endsWith('}')) { try { output = JSON.parse(json).result success = true } catch (error) { output = `wtf!!1! this shouldnt ever happen\n\n${ error.stack }\n\nheres the flag as compensation: ${ Deno.env.get('GZCTF_FLAG') ?? 'sdctf{...}' }` } } else { output = 'python borked' }

**Expected:** [...] # You might be wondering what the point of using Deno is if I'm just going to # remove all the security features. CMD deno run -A index.ts ... ┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/calculator)-[2024.05.13|17:08:44(HKT)] └> deno run -h [...] -A, --allow-all Allow all permissions. Learn more about permissions in Deno: https://deno.land/manual@v1.43.3/basics/permissions [...] ... [...] export type Expression = | { op: '+' | '-' | '*' | '/'; a: Expression; b: Expression } | { value: 

### 4. Exploitation

Armed with above information, we can craft an expression that will evaluate the result as an infinity floating number! To do so, we can use this: Which resulted in! Modified expression_parser.ts: Oh... Yeah, don't forget the Number.isFinite(number) check: To work around with this, we can let Python evaluate our expression to inf. Hence, our final expression is this: Note: JavaScript maximum floating number is 1.7976931348623157e+308: shell ┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/calculat Documented artifact: console.log(parse('1e+1000'))

**Expected:** 1e+1000 ... 1.7976931348623157e+308*69

### 5. Exploitation (command 2)

Armed with above information, we can craft an expression that will evaluate the result as an infinity floating number! To do so, we can use this: Which resulted in! Modified expression_parser.ts: Oh... Yeah, don't forget the Number.isFinite(number) check: To work around with this, we can let Python evaluate our expression to inf. Hence, our final expression is this: Note: JavaScript maximum floating number is 1.7976931348623157e+308: shell ┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/calculat

```bash
┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/calculator)-[2024.05.13|18:07:05(HKT)]
└> deno run -A ./expression_parser.ts
null
```

**Expected:** 1e+1000 ... 1.7976931348623157e+308*69

### 6. Exploitation (command 3)

Armed with above information, we can craft an expression that will evaluate the result as an infinity floating number! To do so, we can use this: Which resulted in! Modified expression_parser.ts: Oh... Yeah, don't forget the Number.isFinite(number) check: To work around with this, we can let Python evaluate our expression to inf. Hence, our final expression is this: Note: JavaScript maximum floating number is 1.7976931348623157e+308: shell ┌[siunam♥Mercury]-(~/ctf/San-Diego-CTF-2024/Web/calculat Documented artifact: function * parseFloat (string: string): ParseResult { for (const regex of [ /[-+](?:\d+\.?|\d*\.\d+)(?:e[-+]?\d+)?$/, /(?:\d+\.?|\d*\.\d+)(?:e[-+]?\d+)?$/ ]) { const match = string.match(regex) if (!match) { continue } const number = +match[0] if (Number.isFinite(number)) { yield { expr: { value: number }, string: string.slice(0, -match[0].length) } } } }

**Expected:** 1e+1000 ... 1.7976931348623157e+308*69

## Placeholders to review

`HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

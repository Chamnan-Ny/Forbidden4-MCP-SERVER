---
id: challenge-terrific-trigonometry-tutor-c3d99b
name: Terrific Trigonometry Tutor
description: 69 Points / 99 Solves Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★
category: misc
triggers: [terrific trigonometry tutor, general, plaidctf 2023, terrific, trigonometry, tutor]
tools: [python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-beb1c2f43f8a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Terrific Trigonometry Tutor

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-beb1c2f43f8a.json` (`TECH-D7622C1AB232EF2A`)
**Source validation:** `imported`

## When to use

- Terrific Trigonometry Tutor
- general
- PlaidCTF 2023

## Steps

### 1. Enumeration

In this challenge, there's a web application: Which allows you to do some trigonometry calculations. We can also view the source code: trig.py: In this Flask web application, there's a POST route called /compute. This route needs a JSON data, and perform some trigonometry calculations. Right off the bat, I saw this: literal_eval?? After some Googling, I found this StackOverflow post: Hmm... Seems no luck to gain RCE (Remote Code Execution), just like normal eval. However, I decided to ask ChatGP

```python
from flask import Flask, url_for, render_template, request
from ast import literal_eval
import sympy

app = Flask(__name__)

@app.route("/")
def index():
    return render_template('index.html')

regular_operators = {
    'add': lambda x, y: x + y,
    'sub': lambda x, y: x - y,
    'mul': lambda x, y: x * y,
    'div': lambda x, y: x / y,
    'pow': lambda x, y: x ** y,
}

trig_operators = {
    'sin': sympy.sin,
    'cos': sympy.cos,
    'tan': sympy.tan,
    'cot': sympy.cot,
    'sec': sympy.sec,
    'csc': sympy.csc,
    'asin': sympy.asin,
    'acos': sympy.acos,
    'atan': sympy.atan,
    'acot': sympy.acot,
    'asec': sympy.asec,
    'acsc': sympy.acsc,
}

def postfix_calculator(inp):
    stack = []
    for (ty, val) in inp:
        if ty == 'num':
            stack.append(literal_eval(val))
        elif ty == 'var':
            stack.append(sympy.Symbol(val))
        elif ty == 'op':
            if val in regular_operators:
                a = stack.pop()
                b = stack.pop()
                stack.append(regular_operators[val](b, a))
            elif val in trig_operators:
                a = stack.pop()
                stack.append(trig_operators[val](a))
            else:
                raise ValueError("Invalid operator")
    return stack

@app.post("/compute")
def compute():
    try:
        expr = postfix_calculator(request.get_json())
        if len(expr) == 1:
            return sympy.latex(expr[0]) + r'\\=\\' + sympy.latex(sympy.simplify(expr[0]))
        else:
            return r'\quad{}'.join(map(sympy.latex, expr)) + r'\\=\\\cdots'
    except Exception as e:
        return "invalid expression"
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/misc/Terrific-Trigonometry-Tutor/TTT)-[2023.04.16|14:49:08(HKT)] └> file ttt.0317e9c2446d934d03676d0d506d7a77bbef1f2b7f500556cd29c2af16caae8d.tar tttt.0317e9c2446d934d03676d0d506d7a77bbef1f2b7f500556cd29c2af16caae8d.tar: POSIX tar archive ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/misc/Terrific-Trigonometry-Tutor/TTT)-[2023.04.16|14:49:14(HKT)] └> tar -xf ttt.0317e9c2446d934d03676d0d506d7a77bbef1f2b7f500556cd29c2af16caae8d.tar ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/m

### 2. Enumeration (command 2)

In this challenge, there's a web application: Which allows you to do some trigonometry calculations. We can also view the source code: trig.py: In this Flask web application, there's a POST route called /compute. This route needs a JSON data, and perform some trigonometry calculations. Right off the bat, I saw this: literal_eval?? After some Googling, I found this StackOverflow post: Hmm... Seems no luck to gain RCE (Remote Code Execution), just like normal eval. However, I decided to ask ChatGP

```python
if ty == 'num':
    stack.append(literal_eval(val))
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/misc/Terrific-Trigonometry-Tutor/TTT)-[2023.04.16|14:49:08(HKT)] └> file ttt.0317e9c2446d934d03676d0d506d7a77bbef1f2b7f500556cd29c2af16caae8d.tar tttt.0317e9c2446d934d03676d0d506d7a77bbef1f2b7f500556cd29c2af16caae8d.tar: POSIX tar archive ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/misc/Terrific-Trigonometry-Tutor/TTT)-[2023.04.16|14:49:14(HKT)] └> tar -xf ttt.0317e9c2446d934d03676d0d506d7a77bbef1f2b7f500556cd29c2af16caae8d.tar ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/m

### 3. Enumeration (command 3)

In this challenge, there's a web application: Which allows you to do some trigonometry calculations. We can also view the source code: trig.py: In this Flask web application, there's a POST route called /compute. This route needs a JSON data, and perform some trigonometry calculations. Right off the bat, I saw this: literal_eval?? After some Googling, I found this StackOverflow post: Hmm... Seems no luck to gain RCE (Remote Code Execution), just like normal eval. However, I decided to ask ChatGP

```bash
Prompt: Can you give an example of how to bypass the security measures of literal_eval?

Answer: While it is difficult to craft input that can bypass the security measures of literal_eval, there have been vulnerabilities in the past that allowed for code execution via literal_eval. One such example is the "pickle deserialization" vulnerability, which affects Python versions before 3.8.3.

In this vulnerability, an attacker can craft a malicious pickle object that, when deserialized using literal_eval, executes arbitrary code on the system. Here's an example:

import pickle

class Exploit:
    def __reduce__(self):
        import os
        return (os.system, ("echo 'exploited'",))

exploit = pickle.dumps(Exploit())

# This input executes the code in the pickle object
output = eval(pickle.loads(exploit))
In this example, we define a class Exploit that defines the __reduce__ method. This method is called when the object is pickled, and it returns a tuple that specifies the function to call and its arguments. In this case, we're returning the os.system function with the argument "echo 'exploited'", which will execute the echo command when literal_eval is called on the deserialized object.

When we pickle the Exploit object and pass it to literal_eval, the __reduce__ method is called and the os.system function is executed, which runs the echo command and outputs the message "exploited".

It's worth noting that this vulnerability has been patched in Python 3.8.3 and later versions, so it's important to keep your Python installation up-to-date to prevent these types of attacks. Additionally, it's important to sanitize and validate any input that is passed to literal_eval, or to use a safer alternative if possible.
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/misc/Terrific-Trigonometry-Tutor/TTT)-[2023.04.16|14:49:08(HKT)] └> file ttt.0317e9c2446d934d03676d0d506d7a77bbef1f2b7f500556cd29c2af16caae8d.tar tttt.0317e9c2446d934d03676d0d506d7a77bbef1f2b7f500556cd29c2af16caae8d.tar: POSIX tar archive ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/misc/Terrific-Trigonometry-Tutor/TTT)-[2023.04.16|14:49:14(HKT)] └> tar -xf ttt.0317e9c2446d934d03676d0d506d7a77bbef1f2b7f500556cd29c2af16caae8d.tar ┌[siunam♥earth]-(~/ctf/PlaidCTF-2023/m

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

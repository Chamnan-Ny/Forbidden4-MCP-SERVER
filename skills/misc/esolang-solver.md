---
id: gap-misc-esolang-solver
name: Esolang solving
description: Run and instrument Brainfuck, Piet, Befunge, and similar esolangs to recover the check or flag.
category: misc
triggers: [esolang, brainfuck, piet, befunge, malbolge, whitespace, ook]
tools: [python3, file, strings]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 74
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-lyra-4ac1d6]
references: [skill:misc-category-overview, skill:challenge-lyra-4ac1d6]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [npiet]
---
# Esolang solving

## Steps

### 1. Identify the language

```bash
file "{attachment}"
head -c 300 "{attachment}" | strings | head -20
```

Brainfuck uses only `+-<>[].,`; Piet is an image; Befunge uses a 2-D grid; Whitespace uses spaces/tabs/newlines only.

### 2. Run Brainfuck with a bounded interpreter

```python
import pathlib, sys
prog = pathlib.Path("{attachment}").read_text(errors="ignore")
code = [c for c in prog if c in "+-<>[].,"]
ip = ptr = 0; tape = [0]*30000; out=[]; steps=0
jump = {}; st=[]
for i,c in enumerate(code):
    if c=="[": st.append(i)
    elif c=="]": j=st.pop(); jump[i]=j; jump[j]=i
while ip < len(code) and steps < 5_000_000:
    c=code[ip]; steps+=1
    if c=="+": tape[ptr]=(tape[ptr]+1)%256
    elif c=="-": tape[ptr]=(tape[ptr]-1)%256
    elif c==">": ptr+=1
    elif c=="<": ptr-=1
    elif c==".": out.append(chr(tape[ptr]))
    elif c==",": tape[ptr]=0
    elif c=="[" and tape[ptr]==0: ip=jump[ip]
    elif c=="]" and tape[ptr]!=0: ip=jump[ip]
    ip+=1
print("".join(out)[:4000])
```

### 3. Piet / Befunge

```bash
command -v npiet >/dev/null && npiet "{attachment}" || echo "install npiet or write a codel walker"
command -v befunge >/dev/null && befunge "{attachment}" || true
```

For Piet, trace the codel path and stack; for Befunge, track the instruction pointer and direction. When the checker is interactive, feed candidate input and inspect the output.

## Expected

Program output, a validation routine, or the flag.

# CTF Reverse - Competition-Specific Patterns (Part 2) - Decision Tree Function Obfuscation (HTB WonderSMS)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AFBA0D2568A319FD`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-2.md#decision-tree-function-obfuscation-htb-wondersms
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Binary routes input through ~200+ auto-generated functions, each computing a polynomial expression from input positions, comparing against a constant, and branching left/right. The tree makes static analysis impractical without scripted extraction.

## Concept

Apply the documented Decision Tree Function Obfuscation (HTB WonderSMS) technique when a challenge shows the same pattern.

## Objective

Apply the documented Decision Tree Function Obfuscation (HTB WonderSMS) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Binary routes input through ~200+ auto-generated functions, each computing a polynomial expression from input positions, comparing against a constant, and branching left/right. The
- Decision Tree Function Obfuscation (HTB WonderSMS)

## Tools

python, ghidra, radare2

## Phases

### analysis: Recognize Decision Tree Function Obfuscation (HTB WonderSMS)

Binary routes input through ~200+ auto-generated functions, each computing a polynomial expression from input positions, comparing against a constant, and branching left/right. The tree makes static analysis impractical without scripted extraction.

### exploitation: Decision Tree Function Obfuscation (HTB WonderSMS)

Apply the documented decision tree function obfuscation (htb wondersms) technique with challenge-specific parameters and inspect the result.

```python
# Extract comparison constants from all tree functions
# Run via: analyzeHeadless project/ tmp -import binary -postScript extract_tree.py
from ghidra.program.model.listing import *
from ghidra.program.model.symbol import *

fm = currentProgram.getFunctionManager()
results = []
for func in fm.getFunctions(True):
    name = func.getName()
    if name.startswith('f') and name[1:].isdigit():
        # Find CMP instruction and extract immediate constant
        inst_iter = currentProgram.getListing().getInstructions(func.getBody(), True)
        for inst in inst_iter:
            if inst.getMnemonicString() == 'CMP':
                operand = inst.getOpObjects(1)
                if operand:
                    results.append((name, int(operand[0].getValue())))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-2.md#decision-tree-function-obfuscation-htb-wondersms

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Helm Hell - LACTF 2025 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4420BD9CE641488`
> Repository: hax1ng/LACTF2026
> Original path: rev/helm_hell/README.md
> Source: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/rev/helm_hell/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** LACTF 2026
**Difficulty:** 

## Description

I was migrating our CTF infrastructure over to Helm charts instead of our artisan hand-crafted Kubernetes manifests we've been using for years, but I think I messed up the templates, and now it always outputs false whenever I try and render the templates ._.. Can you help me figure out how to get it to output true? We're given a Helm chart (a Kubernetes package format) with some template files. When you run it, it outputs either "true" or "false" based on your input. Our job? Figure out what input makes it say "true".

## Concept

I was migrating our CTF infrastructure over to Helm charts instead of our artisan hand-crafted Kubernetes manifests we've been using for years, but I think I messed up the templates, and now it always outputs false whenever I try and render the templates ._.. Can you help me figure out how to get it to output true? We're given a Helm chart (a Kubernetes package format) with some template files. When you run it, it outputs either "true" or "false" based on your input. Our job? Figure out what input makes it say "true".

## Objective

Reproduce the documented solution for Helm Hell - LACTF 2025 Writeup and recover the flag.

## Prerequisites

- helm - To run the templates Python - For parsing and analysis Lots of grep and patience

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- First Look
- First Look (command 2)
- First Look (command 3)
- What The Heck Is This?

## Tools

python, file, dig

## Phases

### analysis: First Look

Let's see what we're working with: Wait, 652KB for a helper template file?! That's suspicious. Normal Helm templates are maybe a few KB at most. Running the chart with empty input: Yep, it outputs "false". Let's try a random guess: Still false. Time to dig into that massive _helpers.tpl file.

Documented artifact:
helm-hell/
├── Chart.yaml          # Basic chart metadata
├── values.yaml         # Contains input: ""
└── templates/
    ├── _helpers.tpl    # 652KB of... something
    └── output.yaml     # The output template

**Expected:** outputs "false".

### analysis: First Look (command 2)

Let's see what we're working with: Wait, 652KB for a helper template file?! That's suspicious. Normal Helm templates are maybe a few KB at most. Running the chart with empty input: Yep, it outputs "false". Let's try a random guess: Still false. Time to dig into that massive _helpers.tpl file.

```bash
helm template . --set input=""
---
apiVersion: v1
kind: ConfigMap
metadata:
  name: output
data:
  result:"false"
```

**Expected:** outputs "false".

### analysis: First Look (command 3)

Let's see what we're working with: Wait, 652KB for a helper template file?! That's suspicious. Normal Helm templates are maybe a few KB at most. Running the chart with empty input: Yep, it outputs "false". Let's try a random guess: Still false. Time to dig into that massive _helpers.tpl file.

```bash
helm template . --set input="<REDACTED_FLAG>"
...
  result:"false"
```

**Expected:** outputs "false".

### analysis: What The Heck Is This?

Opening the helpers file, we're greeted with 12,000+ lines of stuff like this: After staring at this for a while, patterns start to emerge: $sea - A dictionary that's being used like memory $helm - A number that moves around (like a pointer) $provisions - Our input string! $logbook - Tracks which input character we're reading $cargo - The output string being built This is Brainfuck implemented in Helm templates! For those unfamiliar, Brainfuck is an esoteric programming language with only 8 comm

**Expected:** {{- define "tideInlet200" -}}
{{- $sea := .sea -}}
{{- $helm := .helm -}}
{{- $cargo := .cargo -}}
{{- $provisions := .provisions -}}
{{- $logbook := .logbook -}}
{{- $gatewayData6832 := 9134 -}}
{{- $controllerStack6830 := printf "%d" $helm -}}
{{- $secretPool6829 := default 0 (index $sea $controllerStack6830) -}}
...

### analysis: How the Validation Works

After tracing through the code, here's how it checks each character: 1. Build expected value - Use increments to build up the ASCII value of the expected character 2. Read input - Get the next character from our input 3. Compare - Subtract one from the other in a loop 4. Check result - If both reach zero, they matched! The classic Brainfuck comparison pattern is:

**Expected:** [->-       // Move to cell 1
[...]   // If not zero (values didn't match), handle error

### flag_recovery: Extracting the Flag

The key insight is that somewhere in all those increment operations, the expected ASCII values for each flag character are being built up. After analyzing the code structure, I found that each character validation follows a pattern: 1. Build a counter value through increments 2. Multiply it (using a nested loop) 3. Add some post-loop increments 4. Compare with input Writing a solver to trace these operations and extract the expected values gave us:

Documented artifact:
Position 0:  'l' (108)
Position 1:  'a' (97)
Position 2:  'c' (99)
Position 3:  't' (116)
Position 4:  'f' (102)
Position 5:  '{' (123)
Position 6:  't' (116)
Position 7:  '4' (52)
Position 8:  'k' (107)
...and so on

### flag_recovery: The Flag

Flag: <REDACTED_FLAG> Which decodes to: "taking the helm of helm templates" A perfect pun for a challenge about controlling (taking the helm of) Helm templates!

```bash
helm template . --set 'input=<REDACTED_FLAG>'
---
apiVersion: v1
kind: ConfigMap
metadata:
  name: output
data:
  result:"true"
```

## Lessons Learned

- Helm templates are Turing complete - You can implement any computation, including Brainfuck interpreters 2.
- Obfuscation through naming - Nautical themes made everything confusing but oddly thematic 3.
- Pattern recognition is key - Once you recognize the Brainfuck patterns, the structure becomes clear 4.
- Don't give up on big files - 652KB looks scary, but it's just repetitive patterns

## Source

- Repository: `hax1ng/LACTF2026`
- Path: `rev/helm_hell/README.md`
- Commit: `53a87adf323c6e03326965f13b4286ea2867df82`
- URL: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/rev/helm_hell/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

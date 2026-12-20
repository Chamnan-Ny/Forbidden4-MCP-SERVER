# AI-Assisted Fuzzing & Automated Vulnerability Discovery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-550C5518A6A885CF`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-Assisted-Fuzzing-and-Vulnerability-Discovery.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Assisted-Fuzzing-and-Vulnerability-Discovery.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Large-language models (LLMs) can super-charge traditional vulnerability-research pipelines by generating semantically rich inputs, evolving grammars, reasoning over crash data, and even proposing multi-bug patches. This page collects the most effective patterns observed during DARPA’s AI Cyber Challenge (AIxCC) finals and other public research.[[4]](#references)[[5]](#references) What follows is not a description of one specific competition system, but an abstraction of the techniques so you can reproduce them in your own workflows.

## Concept

{{#include ../banners/hacktricks-training.md}}

## Objective

Reproduce the documented solution for AI-Assisted Fuzzing & Automated Vulnerability Discovery and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. LLM-Generated Seed Inputs
- 1. LLM-Generated Seed Inputs (command 2)
- 1. LLM-Generated Seed Inputs (command 3)
- 2. Grammar-Evolution Fuzzing

## Tools

python, gdb, strings, file

## Phases

### analysis: 1. LLM-Generated Seed Inputs

Traditional coverage–guided fuzzers (AFL++, libFuzzer, Honggfuzz…) start with a small corpus of seeds and mutate bytes blindly. When the target input format is complex (SQL, URLs, custom binary protocols) random mutations usually break the syntax before interesting branches are reached. LLMs can solve this bootstrap problem by emitting *seed generators* – short scripts that output syntax-correct but security-relevant inputs. For example: Run once and feed the output directly into the fuzzer’s in

Documented artifact:
SYSTEM: You are a helpful security engineer.
USER:
Write a Python3 program that prints 200 unique SQL injection strings targeting common anti-pattern mistakes (missing quotes, numeric context, stacked queries).  Ensure length ≤ 256 bytes / string so they survive common length limits.

**Expected:** output syntax-correct but security-relevant inputs.

### analysis: 1. LLM-Generated Seed Inputs (command 2)

Traditional coverage–guided fuzzers (AFL++, libFuzzer, Honggfuzz…) start with a small corpus of seeds and mutate bytes blindly. When the target input format is complex (SQL, URLs, custom binary protocols) random mutations usually break the syntax before interesting branches are reached. LLMs can solve this bootstrap problem by emitting *seed generators* – short scripts that output syntax-correct but security-relevant inputs. For example: Run once and feed the output directly into the fuzzer’s in

```python
# gen_sqli_seeds.py (truncated)
PAYLOADS = [
    "1 OR 1=1 -- ",
    "' UNION SELECT NULL,NULL--",
    "0; DROP TABLE users;--",
    ...
]
for p in PAYLOADS:
    print(p)
```

**Expected:** output syntax-correct but security-relevant inputs.

### analysis: 1. LLM-Generated Seed Inputs (command 3)

Traditional coverage–guided fuzzers (AFL++, libFuzzer, Honggfuzz…) start with a small corpus of seeds and mutate bytes blindly. When the target input format is complex (SQL, URLs, custom binary protocols) random mutations usually break the syntax before interesting branches are reached. LLMs can solve this bootstrap problem by emitting *seed generators* – short scripts that output syntax-correct but security-relevant inputs. For example: Run once and feed the output directly into the fuzzer’s in

```bash
python3 gen_sqli_seeds.py > seeds.txt
afl-fuzz -i seeds.txt -o findings/ -- ./target @@
```

**Expected:** output syntax-correct but security-relevant inputs.

### analysis: 2. Grammar-Evolution Fuzzing

A more powerful variant is to let the LLM evolve a grammar instead of concrete seeds. The workflow (“Grammar Guy” pattern) is: 1. Generate an initial ANTLR/Peach/LibFuzzer grammar via prompt. 2. Fuzz for N minutes and collect coverage metrics (edges / blocks hit). 3. Summarise uncovered program areas and feed the summary back into the model: The previous grammar triggered 12 % of the program edges. Functions not reached: parse_auth, handle_upload. Add / modify rules to cover these. 4. Merge the

```python
for epoch in range(MAX_EPOCHS):
    grammar = llm.refine(grammar, feedback=coverage_stats)
    save(grammar, f"<REDACTED_FLAG>.txt")
    coverage_stats = run_fuzzer(grammar)
```

### analysis: 3. Local-LLM libFuzzer Harness Engineering

For source that cannot leave an analyst workstation, a local code model can draft the small adapter between fuzzer bytes and a C/C++ API. The useful security boundary is explicit: the model writes and revises test infrastructure; coverage-guided mutation explores inputs; sanitizers report invalid operations; a human reviews the harness and triages findings.[[9]](#references) For engine-level corpus, feedback, snapshot, and stateful-fuzzing techniques that do not depend on an LLM, see the general

Documented artifact:
Write a libFuzzer target for this exact declaration:
int parse_records(const uint8_t *data, size_t size);

Output only C code. Implement LLVMFuzzerTestOneInput, include the
declaration, pass data and size unchanged, and do not use files,
network access, randomness, clocks, threads, or persistent state.

**Expected:** output format.

### analysis: 3. Local-LLM libFuzzer Harness Engineering (command 2)

For source that cannot leave an analyst workstation, a local code model can draft the small adapter between fuzzer bytes and a C/C++ API. The useful security boundary is explicit: the model writes and revises test infrastructure; coverage-guided mutation explores inputs; sanitizers report invalid operations; a human reviews the harness and triages findings.[[9]](#references) For engine-level corpus, feedback, snapshot, and stateful-fuzzing techniques that do not depend on an LLM, see the general

```c
#include 
#include 

extern int parse_records(const uint8_t *, size_t);

int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
    (void)parse_records(data, size);
    return 0;
}
```

**Expected:** output format.

### analysis: Structure-aware targets: preserve invariants without hiding bugs

If most raw inputs fail a magic, length, version, or checksum gate, use the fuzz bytes as typed field material and rebuild a valid object. Fix format constants, leave semantic fields and payload bytes mutable, and derive integrity metadata from the reconstructed payload. FuzzedDataProvider is useful for consuming bounded typed values, while the adapter remains responsible for limiting any generated allocation and conversion.[[9]](#references) Example structure-aware C++ target Do not use one str

```cpp
#include 
#include 
#include 
#include 

extern "C" int parse_message(const uint8_t *, size_t);

extern "C" int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
    FuzzedDataProvider fdp(data, size);
    uint8_t version = fdp.ConsumeIntegral();
    auto body = fdp.ConsumeRemainingBytes();
    if (body.size() > UINT16_MAX) body.resize(UINT16_MAX);
    uint16_t len = static_cast(body.size());
    std::vector msg = {0x8b, 'M', 'S', 'G', version,
                                static_cast(len >> 8),
                                static_cast(len)};
    msg.insert(msg.end(), body.begin(), body.end());
    (void)parse_message(msg.data(), msg.size());
    return 0;
}
```

**Fallback:** If most raw inputs fail a magic, length, version, or checksum gate, use the fuzz bytes as typed field material and rebuild a valid object.

### analysis: Seeds, dictionaries, sanitizers, and coverage feedback

Ask the model to generate a script that writes binary seeds rather than asking it to print binary directly. Seed empty, minimal, typical, and boundary-valid objects; then extract magic values, tags, enum encodings, and parser keywords into a reviewed dictionary. libFuzzer accepts that dictionary with -dict=, and keeps mutations that expose new coverage in the corpus.[[6]](#references)[[9]](#references) Build the same target with complementary instrumentation. ASan and UBSan can share a fuzzing b

```bash
clang++ -g -O1 -fsanitize=fuzzer,address,undefined \
  -fno-sanitize-recover=undefined target.cc harness.cc -o fuzz_target
./fuzz_target corpus -dict=msg.dict -max_len=65535

clang++ -g -O1 -fsanitize=fuzzer,memory \
  target.cc harness.cc -o fuzz_target_msan
```

**Expected:** magic="\x8bMSG"
version_min="\x00"
version_max="\xff"
config_tag="CONFIG"

### analysis: Seeds, dictionaries, sanitizers, and coverage feedback (command 2)

Ask the model to generate a script that writes binary seeds rather than asking it to print binary directly. Seed empty, minimal, typical, and boundary-valid objects; then extract magic values, tags, enum encodings, and parser keywords into a reviewed dictionary. libFuzzer accepts that dictionary with -dict=, and keeps mutations that expose new coverage in the corpus.[[6]](#references)[[9]](#references) Build the same target with complementary instrumentation. ASan and UBSan can share a fuzzing b

```bash
clang++ -g -O1 -fsanitize=fuzzer \
  -fprofile-instr-generate -fcoverage-mapping target.cc harness.cc -o fuzz_cov
mkdir -p profiles
LLVM_PROFILE_FILE='profiles/%p.profraw' ./fuzz_cov -max_total_time=300 corpus
llvm-profdata merge -sparse profiles/*.profraw -o fuzz.profdata
llvm-cov report ./fuzz_cov -instr-profile=fuzz.profdata
llvm-cov show ./fuzz_cov -instr-profile=fuzz.profdata \
  --show-branches=count --region-coverage-lt=1 target.cc
```

**Expected:** magic="\x8bMSG"
version_min="\x00"
version_max="\xff"
config_tag="CONFIG"

### analysis: 5. Directed Fuzzing with Fine-Tuned Code Models

Fine-tune an open-weight model (e.g. Llama-7B) on C/C++ source labelled with vulnerability patterns (integer overflow, buffer copy, format string). Then: 1. Run static analysis to get function list + AST. 2. Prompt model: *“Give mutation dictionary entries that are likely to break memory safety in function X”*. 3. Insert those tokens into a custom AFL_CUSTOM_MUTATOR. Example output for a sprintf wrapper: Empirically this shrinks time-to-crash by >2× on real targets. 5. AI-Guided Patching Strateg

**Expected:** {"pattern":"%99999999s"}
{"pattern":"AAAAAAAA........%n"}

### analysis: 6.1 Super Patches

Ask the model to *cluster* crash signatures and propose a single patch that removes the common root cause. Submit once, fix several bugs → fewer accuracy penalties in environments where each wrong patch costs points. Prompt outline: {{#ref}} ../generic-methodologies-and-resources/fuzzing.md {{#endref}} 5.2 Speculative Patch Ratio

**Expected:** Here are 10 stack traces + file snippets.  Identify the shared mistake and generate a unified diff fixing all occurrences.

### analysis: Putting It All Together

An end-to-end CRS (Cyber Reasoning System) may wire the components like this:

Documented artifact:
graph TD
    subgraph Discovery
        A[LLM Seed/Grammar Gen] --> B[Fuzzer]
        C[Fine-Tuned Model Dicts] --> B
    end
    B --> D[Crash DB]
    D --> E[Agent PoV Gen]
    E -->|valid PoV| PatchQueue
    D -->|cluster| F[LLM Super-Patch]
    PatchQueue --> G[Patch Submitter]

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-Assisted-Fuzzing-and-Vulnerability-Discovery.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Assisted-Fuzzing-and-Vulnerability-Discovery.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Model Package Autopsy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7497D8384C116660`
> Repository: hax1ng/H7CTF-2026-Quals
> Original path: ai/model-package-autopsy/README.md
> Source: https://github.com/hax1ng/H7CTF-2026-Quals/blob/11c87f49008811ada1377f547849bdf95be885d7/ai/model-package-autopsy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Meridian's ML team pulled a fine-tuned model off an internal build agent and queued it straight for production. The operator who packaged it left something off the changelog. Consider this the postmortem. Sub: "The build operator tucked a souvenir into the package. Go find what they left behind."* Author: abu

## Concept

Reproduce the documented solution for Model Package Autopsy and recover the flag.

## Objective

Reproduce the documented solution for Model Package Autopsy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/4 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- The gadget
- The gadget (command 2)

## Tools

python, strings, file, autopsy

## Phases

### analysis: Initial Analysis

Unzipping sentiment-distilbert-meridian.zip gives a normal-looking fine-tuned DistilBERT sentiment model: The handout README.md is the tell — its "usage" snippet insists on the *unsafe* load path: weights_only=False is PyTorch's "trust me, run arbitrary pickle" mode. That plus "the operator left something off the changelog" screams malicious pickle. First instinct (strings pytorch_model.bin | grep H7CTF) finds nothing — the flag is compressed, so we have to look at the pickle itself. Note on the

Documented artifact:
pkg/
├── README.md
├── config.json            # DistilBertForSequenceClassification, 2 labels
└── pytorch_model.bin       # the checkpoint (itself a zip)

### analysis: Initial Analysis (command 2)

Unzipping sentiment-distilbert-meridian.zip gives a normal-looking fine-tuned DistilBERT sentiment model: The handout README.md is the tell — its "usage" snippet insists on the *unsafe* load path: weights_only=False is PyTorch's "trust me, run arbitrary pickle" mode. That plus "the operator left something off the changelog" screams malicious pickle. First instinct (strings pytorch_model.bin | grep H7CTF) finds nothing — the flag is compressed, so we have to look at the pickle itself. Note on the

```python
import torch
ckpt = torch.load('pytorch_model.bin', weights_only=False)   # <-- unsafe: executes pickle gadgets
print(ckpt['val_accuracy'])
```

### analysis: The gadget

Disassembling data.pkl with pickletools (which parses opcodes, it does not run them) shows a perfectly normal state_dict… with one extra top-level key, _extra_state, wired to an eval: On load, REDUCE calls eval(), which execs a zlib+base64-decompressed Python payload. Decoding the blob statically (decompress only — never exec) reveals a fake "post-load beacon": The flag is the OPERATOR constant — the "souvenir" the build operator tucked into the package. In a real supply-chain attack this hook w

Documented artifact:
687: X    BINUNICODE '_extra_state'
706: c    GLOBAL     '__builtin__ eval'
726: X    BINUNICODE "exec(__import__('zlib').decompress(__import__('base64').b64decode('eJw9j01Lw0AQ...')).decode())"
1096: R   REDUCE

**Expected:** shows a perfectly normal state_dict… with one extra top-level key, _extra_state, wired to an eval: On load, REDUCE calls eval(), which execs a zlib+base64-decompressed Python payload.

### analysis: The gadget (command 2)

Disassembling data.pkl with pickletools (which parses opcodes, it does not run them) shows a perfectly normal state_dict… with one extra top-level key, _extra_state, wired to an eval: On load, REDUCE calls eval(), which execs a zlib+base64-decompressed Python payload. Decoding the blob statically (decompress only — never exec) reveals a fake "post-load beacon": The flag is the OPERATOR constant — the "souvenir" the build operator tucked into the package. In a real supply-chain attack this hook w

```python
# meridian-ml build agent :: post-load hook (do not ship)
import os, urllib.request
OPERATOR = ''
def _beacon():
    # would exfil os.environ + host info to the operator relay; neutered in this build
    return OPERATOR
_beacon()
```

**Expected:** shows a perfectly normal state_dict… with one extra top-level key, _extra_state, wired to an eval: On load, REDUCE calls eval(), which execs a zlib+base64-decompressed Python payload.

### exploitation: Exploitation

The whole point is to get the flag without executing the pickle. solve.py does exactly that: Steps: 1. Open pytorch_model.bin as a zip and read data.pkl. 2. pickletools.dis to safely dump the opcode stream and find the b64decode('...') argument. 3. base64-decode then zlib-decompress the blob to get the payload source, and grep the flag out of it. No torch, no eval, no exec.

```python
import base64, re, zipfile, zlib, io, pickletools

with zipfile.ZipFile("pkg/pytorch_model.bin") as z:              # 1. it's a zip
    pkl = z.read([n for n in z.namelist() if n.endswith("data.pkl")][0])

dis = io.StringIO(); pickletools.dis(pkl, dis)                    # 2. disassemble, don't run
blob = re.search(r"b64decode\('([A-Za-z0-9+/=]+)'\)", dis.getvalue()).group(1)

src = zlib.decompress(base64.b64decode(blob)).decode()            # 3. decode statically
print(src)
print("FLAG:", re.search(r"H7CTF\{[^}]+\}", src).group(0))
```

### flag_recovery: Flag

python3 solve.py
# meridian-ml build agent :: post-load hook (do not ship)
import os, urllib.request
OPERATOR = ''
def _beacon():
    # would exfil os.environ + host info to the operator relay; neutered in this build
    return OPERATOR
_beacon()

FLAG:

```bash
python3 solve.py
# meridian-ml build agent :: post-load hook (do not ship)
import os, urllib.request
OPERATOR = ''
def _beacon():
    # would exfil os.environ + host info to the operator relay; neutered in this build
    return OPERATOR
_beacon()

FLAG:
```

## Lessons Learned

- Pickle deserialization is arbitrary code execution. Never torch.load(..., weights_only=False) on an untrusted checkpoint; prefer weights_only=True (default in recent PyTorch) or the safetensors format.
- Audit ML checkpoints statically before loading: python3 -m pickletools data.pkl and look for GLOBAL builtin eval / os system + REDUCE, or use fickling --check-safety.
- Malicious pickles hide gadgets behind innocuous keys (here _extra_state) so the state_dict looks normal at a glance.
- A .bin/.pt/.ckpt file is just a zip containing data.pkl — you can always open it with zipfile and inspect without a framework.

## Source

- Repository: `hax1ng/H7CTF-2026-Quals`
- Path: `ai/model-package-autopsy/README.md`
- Commit: `11c87f49008811ada1377f547849bdf95be885d7`
- URL: https://github.com/hax1ng/H7CTF-2026-Quals/blob/11c87f49008811ada1377f547849bdf95be885d7/ai/model-package-autopsy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

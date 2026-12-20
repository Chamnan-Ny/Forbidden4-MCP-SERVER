# LOST FOREST

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3665464BECD2B97`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: Blockchain/lost_forest/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/Blockchain/lost_forest/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Description: "" The provided files include raw RLP blocks, call traces, mempool snapshots, and some helper scripts to parse the raw data.

## Concept

Description: "" The provided files include raw RLP blocks, call traces, mempool snapshots, and some helper scripts to parse the raw data.

## Objective

Reproduce the documented solution for LOST FOREST and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Identifying the Bot (Fingerprinting)
- Step 2: Espionage and Secret Codes (Traces)
- Step 4: Cracking the Vault (EVM Reversing)
- Step 4: Cracking the Vault (EVM Reversing) (command 2)

## Tools

python, pycryptodome

## Phases

### analysis: Step 1: Identifying the Bot (Fingerprinting)

We are given raw block data containing thousands of transactions. We don't know the bot's addresses. However, a bot executing complex sandwich attacks needs to ensure its transactions stay grouped together in the exact right order. To do this, it manipulates the "tip" it pays to the network validators (the maxPriorityFeePerGas). By parsing the EIP-1559 transactions in the blocks, we look for a behavioral fingerprint. We search for pairs of addresses that consistently send transactions in the sam

```python
import rlp

RATIO = 1.5
TOL = 0.02
```

### analysis: Step 2: Espionage and Secret Codes (Traces)

Now that we know who W1 is, we look at the internal call traces to see what it is actually doing. W1 doesn't attack directly; it calls a Factory contract, which then deploys disposable, ephemeral contracts to do the dirty work. First, we spot a unique deployment. W1 calls the Factory to deploy a "Mixer" contract using a specific CREATE2 salt: 0x67676767. We extract the bytecode of this Mixer for later. Next, we look at how the bot communicates with its ephemeral contracts during an attack. The b

```python
secret = <REDACTED_SECRET> * 6767) + block_number
```

### analysis: Step 4: Cracking the Vault (EVM Reversing)

We have the bytecode of the Mixer, which acts as the final vault protecting the cold wallet. We disassemble the raw hex into EVM opcodes. Reading the assembly, a clear pattern emerges: The bot is using a classic obfuscation technique. It pushes two large constants onto the stack and uses the XOR instruction to combine them. The result of this XOR is the SECRET_CONSTANT. The code then takes the current block number (NUMBER), pushes 100 (0x64), and divides them. This calculates an "Epoch". The ful

```python
Epoch = Block_Number // 100
Destination = keccak256(Epoch ++ SECRET_CONSTANT)[-20:]
```

**Expected:** PUSH32 0x... (Value A)
PUSH32 0x... (Value B)
XOR
NUMBER
PUSH1 0x64
DIV
MSTORE
RETURN

### analysis: Step 4: Cracking the Vault (EVM Reversing) (command 2)

We have the bytecode of the Mixer, which acts as the final vault protecting the cold wallet. We disassemble the raw hex into EVM opcodes. Reading the assembly, a clear pattern emerges: The bot is using a classic obfuscation technique. It pushes two large constants onto the stack and uses the XOR instruction to combine them. The result of this XOR is the SECRET_CONSTANT. The code then takes the current block number (NUMBER), pushes 100 (0x64), and divides them. This calculates an "Epoch". The ful

```python
from Crypto.Hash import keccak

epoch = 190455
payload = epoch.to_bytes(32, "big") + secret_constant.to_bytes(32, "big")
k = keccak.new(digest_bits=256)
k.update(payload)
cold_wallet = "0x" + k.hexdigest()[-40:]
```

**Expected:** PUSH32 0x... (Value A)
PUSH32 0x... (Value B)
XOR
NUMBER
PUSH1 0x64
DIV
MSTORE
RETURN

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `Blockchain/lost_forest/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/Blockchain/lost_forest/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

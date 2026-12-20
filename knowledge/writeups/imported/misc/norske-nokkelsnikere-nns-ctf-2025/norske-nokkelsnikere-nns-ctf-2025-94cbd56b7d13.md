# spy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55E51A30399F34F2`
> Repository: norske-nokkelsnikere/nns-ctf-2025
> Original path: writeups/blockchain/spy/datasnok/README.md
> Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/writeups/blockchain/spy/datasnok/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Nns CTF 2025
**Difficulty:** 

## Description

I belive someone accidentally leaked some very sensitive data and deleted it straight away. Let's remind them of one of the blockchain's core principles, everything is immutable 🕵️

## Concept

I belive someone accidentally leaked some very sensitive data and deleted it straight away. Let's remind them of one of the blockchain's core principles, everything is immutable 🕵️

## Objective

Reproduce the documented solution for spy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Checking the Challenge Address
- 2. Checking the Current Block Number
- 3. Inspecting Block 1
- 4. Analyzing the Transaction

## Tools

cyberchef

## Phases

### analysis: 1. Checking the Challenge Address

We begin by checking whether there is a contract deployed at the challenge address: The result is: This indicates no contract is currently deployed at that address.

```bash
cast code 0x8389439d8C910bF286ccB6386BFdCDA46899a8b0 \
  --rpc-url https://3560776d-0bfb-4bf6-8ae0-15f628670cef.chall.nnsc.tf/rpc
```

**Expected:** 0x

### analysis: 2. Checking the Current Block Number

Next, we check the current block number to understand the blockchain's state: This returns: So we are currently at block 1.

```bash
cast block-number \
  --rpc-url https://3560776d-0bfb-4bf6-8ae0-15f628670cef.chall.nnsc.tf/rpc
```

**Expected:** 1

### analysis: 3. Inspecting Block 1

Let’s investigate block 1 for transactions: We find a transaction: This could be related to our challenge.

```bash
cast block 1 \
  --rpc-url https://3560776d-0bfb-4bf6-8ae0-15f628670cef.chall.nnsc.tf/rpc
```

**Expected:** transactions: [
  0x1bb3069a68d7adf79d11c23e74a9ad7bc8059fc6bd06a1b26fe9722337a4ba78
]

### analysis: 4. Analyzing the Transaction

Let’s get the full transaction details: Within the output, we find a long input field containing raw bytecode: This is bytecode, yay!

```bash
cast tx 0x1bb3069a68d7adf79d11c23e74a9ad7bc8059fc6bd06a1b26fe9722337a4ba78 \
  --rpc-url https://3560776d-0bfb-4bf6-8ae0-15f628670cef.chall.nnsc.tf/rpc
```

**Expected:** input                0x608060405234801561000f575f5ffd5b5060405161024c38038061024c833981810160405281019061003191906101f1565b8073ffffffffffffffffffffffffffffffffffffffff16ff5b5f604051905090565b5f5ffd5b5f5ffd5b5f5ffd5b5f5ffd5b5f601f19601f8301169050919050565b7f4e487b71000000000000000000000000000000000000000000000000000000005f52604160045260245ffd5b6100a982610063565b810181811067ffffffffffffffff821117156100c8576100c7610073565b5b80604052505050565b5f6100da61004a565b90506100e682826100a0565b919050565b5f67ffffffffffffffff82111561010557610104610073565b5b61010e82610063565b9050602081019050919050565b8281835e5f83830152505050565b5f61013b610136846100eb565b6100d1565b9050828152602081018484840111156101575761015661005f565b5b61016284828561011b565b509392505050565b5f82601f83011261017e5761017d61005b565b5b815161018e848260208601610129565b91505092915050565b5f73ffffffffffffffffffffffffffffffffffffffff82169050919050565b5f6101c082610197565b9050919050565b6101d0816101b6565b81146101da575f5ffd5b50565b5f815190506101eb81610

### exploitation: 6. Decoding Embedded Data

We extract the trailing portion of the bytecode and decode it using CyberChef: Apply Hex Decode three times The result is: Anyone who has ever played any CTF feels the cold steel of brutus knive in their back. There is a caesar in there!

Documented artifact:
<REDACTED_FLAG>

**Expected:** The result is: Anyone who has ever played any CTF feels the cold steel of brutus knive in their back.

### exploitation: 7. Decrypting with Caesar Cipher

The decoded string is Caesar-encrypted. After shifting the characters, we get: 🎉 Flag recovered!

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `norske-nokkelsnikere/nns-ctf-2025`
- Path: `writeups/blockchain/spy/datasnok/README.md`
- Commit: `809215777309f17e658dcace45992410ed3f9883`
- URL: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/writeups/blockchain/spy/datasnok/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

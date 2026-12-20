# The Quiet Divide

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E7B1B2D537CE5B51`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: network/The Quiet Divide/The Quiet Divide.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/network/The%20Quiet%20Divide/The%20Quiet%20Divide.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The final AES-GCM authentication succeeded in the recorded solve. The winning transaction was 6dd9ec588c9914ca95df44b2, in the third recovered archive.

## Concept

The final AES-GCM authentication succeeded in the recorded solve. The winning transaction was 6dd9ec588c9914ca95df44b2, in the third recovered archive.

## Objective

Reproduce the documented solution for The Quiet Divide and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Result
- Recover the evidence chain
- Select and authenticate the transaction

## Tools

python, tshark

## Phases

### analysis: Result

The final AES-GCM authentication succeeded in the recorded solve. The winning transaction was 6dd9ec588c9914ca95df44b2, in the third recovered archive.

**Expected:** <REDACTED_FLAG>

### exploitation: Recover the evidence chain

the-quiet-divide.zip had SHA-256 15c7f337f5eae52865fbece148237ca5f01b2f4fa703d64a54c4f35a7bb40225. Its packet capture contained 110,248 packets spanning about 98.8 seconds. Start with protocol hierarchy and conversations, then export HTTP objects: The relevant traffic supplied an SDK, split firmware, attestations, frames, audit records, checkpoints, and encrypted archives. The SDK was valuable because it specified the encoding and cryptographic derivations. Review that code before using it; netw

```bash
tshark -r the-quiet-divide.pcap -q -z io,phs -z conv,tcp
tshark -r the-quiet-divide.pcap --export-objects http,objects
```

### analysis: Select and authenticate the transaction

For each transfer, read fragments in ord order. Apply unmask_fragment(codec, tx_id, ord, payload) to each and concatenate the recovered bytes. Check transaction_material_commit against the receipt's fragment_commit. Do not select a candidate merely because its disposition says accepted: several candidates carried plausible metadata. The successful row in archive three matched the production nonce and frozen checkpoint, and its reconstructed material passed the commitment check. The SDK's final d

```python
key = sdk.final_key(material, evidence, checkpoint_signature, body['salt_hex'])
plaintext = sdk.decrypt_seal(ciphertext, key, body['nonce_hex'], body)
```

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `network/The Quiet Divide/The Quiet Divide.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/network/The%20Quiet%20Divide/The%20Quiet%20Divide.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

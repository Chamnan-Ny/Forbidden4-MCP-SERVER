# Pruned Ledger

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3A7D9551CA0BD72D`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Blockchain/Pruned Ledger/Pruned Ledger.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Blockchain/Pruned%20Ledger/Pruned%20Ledger.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The task was to reconstruct case 0xca5ef11e after selected storage fields were cleared. The archive SHA-256 was aefb1f1300ca8758ba53fa17ae485a06ed1d48afd5bca941c305a23210dc78fd.

## Concept

The task was to reconstruct case 0xca5ef11e after selected storage fields were cleared. The archive SHA-256 was aefb1f1300ca8758ba53fa17ae485a06ed1d48afd5bca941c305a23210dc78fd.

## Objective

Reproduce the documented solution for Pruned Ledger and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Result
- Reconstruct the case fields
- Recover the caller-bound note

## Tools

python

## Phases

### analysis: Result

The task was to reconstruct case 0xca5ef11e after selected storage fields were cleared. The archive SHA-256 was aefb1f1300ca8758ba53fa17ae485a06ed1d48afd5bca941c305a23210dc78fd.

**Expected:** <REDACTED_FLAG>

### recon: Reconstruct the case fields

The relevant contract was 0x68fb8760b1353f7349c431442d6e97ab61685ee7. Its constructor's last 96 argument bytes supplied the reference and masked note material. The reference decoded to pruned_storage. Track authorized configure(bytes32) calls in sequence. Transaction 123 set the record to calldata; transaction 136 sealed the entry. Later calls changed the current record, so decoding only the final state would lose the value needed for sealing. The seal mask used the contract address and the reco

```python
# K is Keccak-256; address is the raw 20-byte address; record is bytes32.
mask = K(K(b'hictf.pruned-ledger.seal') + address + record)
entry = bytes(a ^ b for a, b in zip(seal_argument, mask))
```

**Expected:** 0x7fecf3326bbe68a7d2e335f9cc6846a837d09eae111b401eaef20dadbac9ce59

### exploitation: Recover the caller-bound note

The final note was masked using another domain separator and a caller address: Tracing the settlement participants and testing candidate addresses identified 0x123332679fb9643cb4302de5dc8f7efba76d060f. Its decoded note was forgets. Join the reference, the record at sealing, the recovered archive entry, and the caller-bound note with underscores. The key observation is that clearing storage does not erase signed transaction calldata or deployment arguments.

```python
mask = K(K(b'hictf.pruned-ledger.note') + address + caller)
note = bytes(a ^ b for a, b in zip(masked_note, mask)).rstrip(b'\0')
```

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Blockchain/Pruned Ledger/Pruned Ledger.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Blockchain/Pruned%20Ledger/Pruned%20Ledger.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

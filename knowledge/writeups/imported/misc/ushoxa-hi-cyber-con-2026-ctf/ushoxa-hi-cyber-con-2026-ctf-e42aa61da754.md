# Tasmota Vault

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-70050B79AEE1FC69`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: hardware/Tasmota Vault/Tasmota Vault.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/hardware/Tasmota%20Vault/Tasmota%20Vault.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The lab archive contains a 4 MiB ESP32 flash image, an MQTT packet capture, and pinned Tasmota source. Its recovery note identifies Tasmota 15.6.0, LittleFS disk format 2.0, and Berry bytecode v4 with 32-bit integers and floats. Archive SHA-256: The task is offline. The MQTT traffic is a generated lab capture; no live broker is needed.

## Concept

The lab archive contains a 4 MiB ESP32 flash image, an MQTT packet capture, and pinned Tasmota source. Its recovery note identifies Tasmota 15.6.0, LittleFS disk format 2.0, and Berry bytecode v4 with 32-bit integers and floats. Archive SHA-256: The task is offline. The MQTT traffic is a generated lab capture; no live broker is needed.

## Objective

Reproduce the documented solution for Tasmota Vault and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reassemble the rotation messages
- Derive the key and authenticate the plaintext
- Derive the key and authenticate the plaintext (command 2)
- Reproduce

## Tools

python, strings, file, tshark

## Phases

### analysis: Reassemble the rotation messages

The MQTT capture contains historical state, a newer rotation split across TCP packets, and retransmission. Inspecting raw packet strings alone can select the wrong event. The original investigation used tshark's MQTT dissection: The two relevant epoch and nonce pairs recovered were: The keyring uses 36-byte entries: a four-byte little-endian epoch followed by a 32-byte secret. Select the unique keyring entry matching the rotation epoch.

```bash
tshark -r mqtt.pcap -Y mqtt -T fields \
  -e frame.number -e mqtt.topic -e mqtt.msg
```

**Expected:** epoch 7: 9bb1ebe2f5663269d3be1348ee57dc7dbce22b373243aebd67897581cf6f65f0
epoch 8: 1a3dfb1382455e073f25450c8c8cee24ba89b0a924f86b7103a732ab902a2606

### analysis: Derive the key and authenticate the plaintext

The agent's derivation is: The sealed record contains a 12-byte AES-GCM nonce, ciphertext, and a final 16-byte tag: Epoch 7 fails authentication. Epoch 8 yields the flag and verifies its tag. That authentication check decides which historical rotation is relevant.

```python
material = (
    b"tasmota-vault/unwrap/v2\0"
    + device_id
    + epoch.to_bytes(4, "little")
    + rotation_nonce
)
key = hmac.new(epoch_secret, material, hashlib.sha256).digest()
```

### analysis: Derive the key and authenticate the plaintext (command 2)

The agent's derivation is: The sealed record contains a 12-byte AES-GCM nonce, ciphertext, and a final 16-byte tag: Epoch 7 fails authentication. Epoch 8 yields the flag and verifies its tag. That authentication check decides which historical rotation is relevant.

```python
cipher = AES.new(key, AES.MODE_GCM, nonce=sealed[:12])
flag = cipher.decrypt_and_verify(sealed[12:-16], sealed[-16:])
```

### analysis: Reproduce

Place solve.py beside the extracted flash.bin. Extract the supplied Tasmota source so the opcode header is at: Run python3 solve.py with PyCryptodome installed. The saved solver prints the disassembly followed by: The script contains the two rotation nonces already recovered from the capture; it does not itself reassemble MQTT. To repeat the entire analysis, recover those messages first and compare them with the script. Source chat: “Locate the file in Downloads”, 01a18d2d-f089-7cc3-97b8-51e3533

**Expected:** source/Tasmota-15.6.0/lib/libesp32/berry/src/be_opcodes.h
...
REJECTED 7
AUTHENTICATED 8 b'<REDACTED_FLAG>'

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `hardware/Tasmota Vault/Tasmota Vault.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/hardware/Tasmota%20Vault/Tasmota%20Vault.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

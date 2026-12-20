# CTF Misc - Advanced Encodings & Specialized Formats - SMS PDU Decoding and Reassembly (RuCTF 2013)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D196297CD5A84DD6`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/encodings-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings-advanced.md#sms-pdu-decoding-and-reassembly-ructf-2013
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Intercepted hex strings are GSM SMS-SUBMIT PDU (Protocol Data Unit) frames. Concatenated SMS messages require UDH (User Data Header) reassembly by sequence number.

## Concept

Apply the documented SMS PDU Decoding and Reassembly (RuCTF 2013) technique when a challenge shows the same pattern.

## Objective

Apply the documented SMS PDU Decoding and Reassembly (RuCTF 2013) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Intercepted hex strings are GSM SMS-SUBMIT PDU (Protocol Data Unit) frames. Concatenated SMS messages require UDH (User Data Header) reassembly by sequence number.
- SMS PDU Decoding and Reassembly (RuCTF 2013)

## Tools

python, strings, file

## Phases

### analysis: Recognize SMS PDU Decoding and Reassembly (RuCTF 2013)

Intercepted hex strings are GSM SMS-SUBMIT PDU (Protocol Data Unit) frames. Concatenated SMS messages require UDH (User Data Header) reassembly by sequence number.

### exploitation: SMS PDU Decoding and Reassembly (RuCTF 2013)

Apply the documented sms pdu decoding and reassembly (ructf 2013) technique with challenge-specific parameters and inspect the result.

```python
from smspdu import SMS_SUBMIT

# Read PDU hex strings (one per line)
pdus = [line.strip() for line in open('sms_intercept.txt')]

# Sort by concatenation sequence number (bytes 38-40 in hex)
pdus.sort(key=lambda pdu: int(pdu[38:40], 16))

# Extract and concatenate user data
payload = b''
for pdu in pdus:
    sms = SMS_SUBMIT.fromPDU(pdu[2:], '')  # Skip first byte (SMSC length)
    payload += sms.user_data.encode() if isinstance(sms.user_data, str) else sms.user_data

# Payload is often base64 — decode to get embedded file
import base64
with open('output.png', 'wb') as f:
    f.write(base64.b64decode(payload))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/encodings-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/encodings-advanced.md#sms-pdu-decoding-and-reassembly-ructf-2013

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Crypt0r part 1, Crypto, 20pts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C9BB88FF307BE52`
> Repository: bl4de/ctf
> Original path: 2018/INSHACK_CTF_2018/crypt0r/Crypt0r_Crypto20.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2018/INSHACK_CTF_2018/crypt0r/Crypt0r_Crypto20.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** 2018
**Difficulty:** 

## Description

Our IDS detected an abnormal behavior from one of our user. We extracted this pcap, could you have a look at it? attachement: ids_alert_24032018.pcap

## Concept

Our IDS detected an abnormal behavior from one of our user. We extracted this pcap, could you have a look at it? attachement: ids_alert_24032018.pcap

## Objective

Reproduce the documented solution for Crypt0r part 1, Crypto, 20pts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file, wireshark

## Phases

### exploitation: Solution

When I've downloaded an attachement (_pcap_ file) and opened it in Wireshark, it was a record of very short network transmission dump with only a few of packets: I've spotted some kind of ciphered message and using _Follow TCP Stream_ option in Wireshark, I've extracted the content of this TCP session: It was obvious that some kind of substitution cipher was used here, as I almost immediately spotted JCTP{...} string looked exactly how the flag format for all the INS'HACK CTF challenges (only ci

Documented artifact:
JCTP -> INSA

**Expected:** PMSFADNIJKBXQCGYWETOVHRULZSELYO0E_PSB
ABCDEFGHIJKLMNOPQRSTUVWXYZ

### exploitation: Solution (command 2)

When I've downloaded an attachement (_pcap_ file) and opened it in Wireshark, it was a record of very short network transmission dump with only a few of packets: I've spotted some kind of ciphered message and using _Follow TCP Stream_ option in Wireshark, I've extracted the content of this TCP session: It was obvious that some kind of substitution cipher was used here, as I almost immediately spotted JCTP{...} string looked exactly how the flag format for all the INS'HACK CTF challenges (only ci

Documented artifact:
NWPAS0W_CRRF:58
NWPAS0W:ABCDEFGHIJKLMNOPQRSTUVWXYZCRYPT0R_ACK
CRYPT0R:ALL_GOODCRYPT0R:GET_VICTIM_ID>{E2DC3118-0399-48C7-857C-43F9528FF98D}
CRYPT0R:VICTIM_ID_IS>....CRYPT0R:GET_FINAL_MSG
CRYPT0R:FINAL_MSG_IS>!!! ALL YOUR FILES HAVE BEEN ENCRYPTED !!!

Celyo0e toegba mpsb pcf lgv ngo dvsb*f mvffl. Ygv spccgo faselyo lgve fpop ausayo jd lgv ypl qa $500. #SHOWMETHEMONEY pcf I rjxx njha lgv mpsb lgve fpop.

Fgxxgr oiata jctoevsojgct:
- Ictopxx oia oge megrtae, pcf ng og gve yplqaco yxpodgeq: iooy://bu4ifi2zg5etosvk.gcjgc (PCI-DSS pyyeghaf gds meg).
- Ecoae lgve yaetgcpx bal: <REDACTED_FLAG>

Tipcbt dge vtjcn ql epctgqrpea.

Wjoi xgha,
Celyo0qpc

**Expected:** PMSFADNIJKBXQCGYWETOVHRULZSELYO0E_PSB
ABCDEFGHIJKLMNOPQRSTUVWXYZ

### exploitation: Solution (command 3)

When I've downloaded an attachement (_pcap_ file) and opened it in Wireshark, it was a record of very short network transmission dump with only a few of packets: I've spotted some kind of ciphered message and using _Follow TCP Stream_ option in Wireshark, I've extracted the content of this TCP session: It was obvious that some kind of substitution cipher was used here, as I almost immediately spotted JCTP{...} string looked exactly how the flag format for all the INS'HACK CTF challenges (only ci

```python
#!/usr/bin/python
from string import maketrans

c = "PMSFADNIJKBXQCGYWETOVHRULZioylgvjelyo0epqafhanjbctxmsudr"
p = "ABCDEFGHIJKLMNOPQRSTUVWXYZhtpfouirypt0ramedvegiknslbcxfw"

cross = maketrans(c,p)

inp = """
CRYPT0R_SEED:58
CRYPT0R:PMSFADNIJKBXQCGYWETOVHRULZSELYO0E_PSB
SELYO0E:PXX_NGGFSELYO0E:NAO_HJSOJQ_JF>{A2FS3118-0399-48S7-857S-43D9528DD98F}
SELYO0E:HJSOJQ_JF_JT>....SELYO0E:NAO_DJCPX_QTN
SELYO0E:DJCPX_QTN_JT>!!! PXX LGVE DJXAT IPHA MAAC ACSELYOAF !!!

Selyo0e toegba mpsb pcf lgv ngo dvsb*f mvffl. Lgv spccgo faselyo lgve fpop ausayo jd lgv ypl qa $500. #TIGRQAOIAQGCAL pcf J rjxx njha lgv mpsb lgve fpop.

Dgxxgr oiata jctoevsojgct:
- Jctopxx oia oge megrtae, pcf ng og gve yplqaco yxpodgeq: iooy://bu4ifi2zg5etosvk.gcjgc (YSJ-FTT pyyeghaf gds meg).
- Acoae lgve yaetgcpx bal: <REDACTED_FLAG>

Oipcbt dge vtjcn ql epctgqrpea.

Rjoi xgha,
Selyo0qpc
"""
print inp.translate(cross)
```

**Expected:** PMSFADNIJKBXQCGYWETOVHRULZSELYO0E_PSB
ABCDEFGHIJKLMNOPQRSTUVWXYZ

## Source

- Repository: `bl4de/ctf`
- Path: `2018/INSHACK_CTF_2018/crypt0r/Crypt0r_Crypto20.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2018/INSHACK_CTF_2018/crypt0r/Crypt0r_Crypto20.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

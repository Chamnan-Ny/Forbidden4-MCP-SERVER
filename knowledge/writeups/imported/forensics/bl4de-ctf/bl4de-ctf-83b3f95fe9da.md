# Kill (Forensic, 50pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-108EC387444F53EB`
> Repository: bl4de/ctf
> Original path: 2016/CSAW_CTF_2016/kill/Kill_Forensic50.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2016/CSAW_CTF_2016/kill/Kill_Forensic50.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** 2016
**Difficulty:** 

## Description

Is kill can fix? Sign the autopsy file? [pcapng file attachement]

## Concept

Is kill can fix? Sign the autopsy file? [pcapng file attachement]

## Objective

Reproduce the documented solution for Kill (Forensic, 50pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

strings, file, wireshark, autopsy, dig

## Phases

### exploitation: Solution

This problem was quite weird - we got _kill.pcapng_ file, but when I've tried to open it in Wireshark, it refused with error because file was not in PCAPNG format. When I checked filetype in the console it was totally new and unknown for me: I dig a little and found that it refers to (probably) APL language. I've started from head command and immediately spotted some plaintext ASCII strings: Next step was just simple strings command with some grep support - and, surprisingly, it was more than en

```bash
file kill.pcapng
kill.pcapng: Dyalog APL version 221 .170
```

### exploitation: Solution (command 2)

This problem was quite weird - we got _kill.pcapng_ file, but when I've tried to open it in Wireshark, it refused with error because file was not in PCAPNG format. When I checked filetype in the console it was totally new and unknown for me: I dig a little and found that it refers to (probably) APL language. I've started from head command and immediately spotted some plaintext ASCII strings: Next step was just simple strings command with some grep support - and, surprisingly, it was more than en

Documented artifact:
$ head -n 10 kill.pcapng

��ݪ�M<+��������/Mac OS X 10.11.6, build 15G1004 (Darwin 15.6.0)4Dumpcap 1.12.4 (v1.12.4-0-gb4861da from master-1.12)�`vmnet8
                                        /Mac OS X 10.11.6, build 15G1004 (Darwin 15.6.0)`\lo0
        /Mac OS X 10.11.6, build 15G1004 (Darwin 15.6.0)\L�;��@A**������PV�����L\�;��@A<<PV�
  )��
   )�Ĭ��PV��\p�;݆@ANN
                    )��PE@��@@#ͬ�����7+����<8�
5�b+pl�;Q�@AJJPV�
                )�E<@@�ˬ�ͬ��7n[��+��q ���
%��5�b+ld�;��@ABB
                 )��PE4%K@@҈������7+�n[�ր@W*i
5�b+%��dx�;�@AVVPV�
                  )�EHY
                       @@����ͬ��7n[��+����
%��5�b+220 (vsFTPd 3.0.2)
xd�;=�@ABB
          )��PE4��@@9
                     ������7+�n[��@T*T
5�b.%��dp�;��AMM
                )��PE?�?@@&y������7+�n[��@To?
5�r�%��USER user
pd�;��ABBPV�
           )�E4Y
                @@�Ǭ�ͬ��7n[��+���U(
%��5�r�d��;[�AddPV�
�@����ͬ��7n[��+��� )�EVY

### exploitation: Solution (command 3)

This problem was quite weird - we got _kill.pcapng_ file, but when I've tried to open it in Wireshark, it refused with error because file was not in PCAPNG format. When I checked filetype in the console it was totally new and unknown for me: I dig a little and found that it refers to (probably) APL language. I've started from head command and immediately spotted some plaintext ASCII strings: Next step was just simple strings command with some grep support - and, surprisingly, it was more than en

```bash
strings kill.pcapng | grep <REDACTED_FLAG>
=<REDACTED_FLAG>
```

## Source

- Repository: `bl4de/ctf`
- Path: `2016/CSAW_CTF_2016/kill/Kill_Forensic50.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2016/CSAW_CTF_2016/kill/Kill_Forensic50.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

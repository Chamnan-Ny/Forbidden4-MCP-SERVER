# p0isonp4wn] Haxxor4.0 CTF Writeups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F9755653ED18668F`
> Repository: Hope0351/CTF-collection
> Original path: 03-crypto/writeups/medium/p0isonp4wn-haxxor4-0-ctf-writeups-31ca7ce6570d.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/03-crypto/writeups/medium/p0isonp4wn-haxxor4-0-ctf-writeups-31ca7ce6570d.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

p0isonP4wn decided to split into two teams and named it p0isonp4wn A & p0isonp4wn B. At first we thought that dominating in haxxor4.0 is impossible due to lack of members and versatility plus the competition has categories that are not included in our area of expertise. Despite of difficulties, we are very lucky that we managed to secure 2nd and 3rd place from the competition. haxxor 4.0* Following Writeups that are written here are selected challenges that we thought are new and fun to learn. So I’m not gonna waste more of your time so let’s start !

## Concept

Reproduce the documented solution for p0isonp4wn] Haxxor4.0 CTF Writeups and recover the flag.

## Objective

Reproduce the documented solution for p0isonp4wn] Haxxor4.0 CTF Writeups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- 2. Try and Stop Them
- 2. Try and Stop Them (command 2)

## Tools

python, strings, file, binwalk, volatility, wireshark, tshark, dig

## Phases

### analysis: 2. Try and Stop Them

Category: Network In this challenge, we were given a .pcap file named 0x.pcap Opening the .pcap via wireshark displays👇👇 0x.pcap* Following UDP of the first packet 👇👇. UDP* After seeing this, I can tell that the hex is actually a hex dump of JPEG image because of ffd8ffe0👈 obviously a file signature of JPEG image. I can point out that the creator of the challenge wants us to export those hex that were split to all the packets and compile it to bin (Viewable JPEG image). To get all the DNS querie

```bash
tshark -Y "dns && dns.flags.response == 0" -T fields -e "dns.qry.name" -r 0x.pcap | cut -d '.' -f1 | tr -d '\n' > p0isonp4wn.txt
```

### analysis: 2. Try and Stop Them (command 2)

Category: Network In this challenge, we were given a .pcap file named 0x.pcap Opening the .pcap via wireshark displays👇👇 0x.pcap* Following UDP of the first packet 👇👇. UDP* After seeing this, I can tell that the hex is actually a hex dump of JPEG image because of ffd8ffe0👈 obviously a file signature of JPEG image. I can point out that the creator of the challenge wants us to export those hex that were split to all the packets and compile it to bin (Viewable JPEG image). To get all the DNS querie

Documented artifact:
xxd -r -p p0isonp4wn.txt > p0isonp4wn.jpg

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `03-crypto/writeups/medium/p0isonp4wn-haxxor4-0-ctf-writeups-31ca7ce6570d.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/03-crypto/writeups/medium/p0isonp4wn-haxxor4-0-ctf-writeups-31ca7ce6570d.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

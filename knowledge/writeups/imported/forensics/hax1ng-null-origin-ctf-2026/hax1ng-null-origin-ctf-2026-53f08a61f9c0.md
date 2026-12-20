# Handoff

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0C779E7B51DD84F9`
> Repository: hax1ng/null-origin-ctf-2026
> Original path: forensics/15-handoff/README.md
> Source: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/forensics/15-handoff/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Null Origin CTF 2026
**Difficulty:** 

## Description

A handoff is the moment a thing stops being one party's problem. It is also the moment nobody is quite watching. We get handoff.pcap, a local checker, and a sealed confirmation file. The flag comes out of the capture; the sealed file isn't needed. Note: part of the internal forensics chain — chain-internal flag format is Null0rigin{...} (with a zero).

## Concept

Reproduce the documented solution for Handoff and recover the flag.

## Objective

Reproduce the documented solution for Handoff and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- Initial Analysis
- The Vulnerability / Core Concept
- Exploitation
- Exploitation (command 2)

## Tools

python, strings, file, wireshark, tshark

## Phases

### analysis: Initial Analysis

The capture is loud with decoys. Following the short TCP streams and decoding the DNS traffic hands you four different flag-shaped strings: All planted. The checker locks after three genuine wrong answers, so throwing strings at it is how you lose. The real evidence is the traffic nobody bothers to look at: 72 UDP packets to UDP/5004, the RTP rendezvous port. Wireshark won't auto-decode a dynamic payload type as RTP, so force the dissector and pull the header fields: That exposes two synchroniza

```bash
tshark -r handoff.pcap -d udp.port==5004,rtp -Y rtp \
  -T fields -e rtp.ssrc -e rtp.marker -e rtp.p_type \
  -e rtp.seq -e rtp.timestamp -e rtp.payload
```

**Expected:** <REDACTED_FLAG>         # HTTP User-Agent
<REDACTED_FLAG>    # HTTP response body
<REDACTED_FLAG>     # Base32 labels before .tun.io (DNS)
<REDACTED_FLAG>     # fake FTP banner
...
SSRC          M      PT   packets   sequence   timestamps      payload
0x7e11a0c1    True   96      36       0..35     0..105000       1092 bytes
0x7e115ca0    False  96      36       0..35     0..105000       1092 bytes

### analysis: The Vulnerability / Core Concept

Every 1,092-byte media payload is made entirely of 00 and ff bytes, and each SSRC has 36 packets with sequence numbers 0–35. That's a raster image hiding in plain sight: Each payload is one 8-bit black-and-white scanline. Rows must be ordered by RTP sequence number, not capture order. Reassembling *either* SSRC draws readable text — but the competing 0x7e115ca0 stream renders yet another decoy, <REDACTED_FLAG>. The active handoff feed is the one the marker bit selects: ever

**Expected:** width  = 1092   (bytes per payload = one scanline)
height = 36     (sequence numbers = rows)

### exploitation: Exploitation

solve_handoff.py parses RTP out of each UDP payload (handling CSRC and header extensions), groups by SSRC, selects the all-marker-bit stream, sorts its 36 scanlines by sequence, and renders them: Verify:

```python
rows = [packets[seq][2] for seq in sorted(packets)]   # marker-selected SSRC
image = Image.frombytes("L", (1092, 36), b"".join(rows))
image = image.resize((1092*3, 36*3), Image.Resampling.NEAREST)
```

### exploitation: Exploitation (command 2)

solve_handoff.py parses RTP out of each UDP payload (handling CSRC and header extensions), groups by SSRC, selects the all-marker-bit stream, sorts its 36 scanlines by sequence, and renders them: Verify:

```bash
python3 solve_handoff.py
# Selected SSRC 0x7e11a0c1
# Wrote handoff_scanlines.png (3276x108)
```

### exploitation: Exploitation (command 3)

solve_handoff.py parses RTP out of each UDP payload (handling CSRC and header extensions), groups by SSRC, selects the all-marker-bit stream, sorts its 36 scanlines by sequence, and renders them: Verify:

```bash
./verify '<REDACTED_FLAG>'
# CORRECT.  handoff solved.
# next: stage 03 -- the clock lied, and it lied consistently
```

## Lessons Learned

- Loud application-layer "flags" (HTTP/DNS/FTP) are a classic distraction. The
- RTP structure carries the answer: split by SSRC, use the marker bit to
- tshark -d udp.port==N,rtp forces the RTP dissector when the payload type is

## Source

- Repository: `hax1ng/null-origin-ctf-2026`
- Path: `forensics/15-handoff/README.md`
- Commit: `57584281593077d9fa43d9607d8e3ee7b9d4030a`
- URL: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/forensics/15-handoff/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Save the Water

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8CE196396FB4F5C2`
> Repository: hax1ng/compfest-ctf-2026
> Original path: forensics/save-the-water/README.md
> Source: https://github.com/hax1ng/compfest-ctf-2026/blob/aa0743c843bd72a77c79b2bfd77c1d32521d75bb/forensics/save-the-water/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Compfest CTF 2026
**Difficulty:** 

## Description

My AI agent is running slowly; it keeps loading and never finishes. WARNING: the attachment contains active, dangerous malware — only run in isolation. The attachment is public.7z, which extracts to a single large packet capture. The service at REMOTE_HOST:7000 is a questionnaire — it asks 11 questions about what you find in the traffic, and hands over the flag only after all 11 are answered correctly. Do not run any of the executables you extract. The warning is genuine. Archive extraction and static inspection are enough to solve the challenge completely.

## Concept

Reproduce the documented solution for Save the Water and recover the flag.

## Objective

Reproduce the documented solution for Save the Water and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 11/11 snippets parsed; none executed.

## Indicators

- Unpacking and sizing the capture
- Protocol triage with tshark
- What the HTTP requests reveal
- The TCP/4444 authentication magic

## Tools

python, strings, file, exiftool, wireshark, tshark, pycryptodome

## Phases

### analysis: Unpacking and sizing the capture

Perform the documented Unpacking and sizing the capture step.

```bash
7z x public.7z
ls -lh public.pcap   # 181,688,328 bytes — about 173 MB
```

### analysis: Protocol triage with tshark

The first thing to do with any packet capture is get a bird's-eye view of who is talking to whom and what protocols are in play. Almost all traffic is between two RFC1918 addresses: {target_ip} and {target_ip}. The machine at .10 initiates every HTTP download, which identifies it as the victim. A quick protocol breakdown reveals several distinct streams: Each stream turns out to answer one or more of the 11 questions.

```bash
tshark -r public.pcap -q -z conv,ip
```

**Expected:** reveals several distinct streams: Each stream turns out to answer one or more of the 11 questions.

### analysis: What the HTTP requests reveal

The User-Agent header contains: That PowerShell version string (5.1.26100.8521) is Q2. The victim downloaded two files: video.enc (an encrypted video) and private.676767 (a password-protected archive). We need to crack both.

```bash
tshark -r public.pcap \
  -Y 'http.request' \
  -T fields -e http.request.uri -e http.user_agent
```

**Expected:** Mozilla/5.0 (Windows NT; Windows NT 10.0; en-US) WindowsPowerShell/5.1.26100.8521

### analysis: The TCP/4444 authentication magic

Following the first TCP stream shows a raw binary handshake: The printable suffix is _AUTH_SUCCESS; the leading four bytes (de-ad-be-ef) are the authentication magic asked for by Q3.

**Expected:** de ad be ef 5f 41 55 54 48 5f 53 55 43 43 45 53 53

### analysis: Step 1: Identify the RTP SSRC (Q4)

Wireshark does not always auto-detect RTP on non-standard ports. Force the dissector: The script reconstruct_rtp_h264.py reassembles RFC 6184 H.264 NAL units from the RTP payloads. It handles single NAL, STAP-A (aggregated), and FU-A (fragmented) packet types. Run it after exporting the RTP CSV with tshark: The resulting .h264 file can be wrapped into a container and played back to read the authorization code displayed on screen.

```bash
tshark -r public.pcap \
  -d udp.port==1234,rtp \
  -Y rtp \
  -T fields -e rtp.ssrc | sort -u
# -> 0x82e7d63a
printf '%d\n' $((0x82e7d63a))   # -> 2196231738
```

### analysis: Step 1: Identify the RTP SSRC (Q4) (command 2)

Wireshark does not always auto-detect RTP on non-standard ports. Force the dissector: The script reconstruct_rtp_h264.py reassembles RFC 6184 H.264 NAL units from the RTP payloads. It handles single NAL, STAP-A (aggregated), and FU-A (fragmented) packet types. Run it after exporting the RTP CSV with tshark: The resulting .h264 file can be wrapped into a container and played back to read the authorization code displayed on screen.

```bash
tshark -r public.pcap -d udp.port==1234,rtp -Y rtp \
  -T fields -e frame.number -e rtp.seq -e rtp.timestamp \
  -e rtp.marker -e rtp.payload > artifacts/rtp.csv
python3 reconstruct_rtp_h264.py
# wrote N bytes; packet NAL types={...}; dropped FU fragments=0
```

### exploitation: Step 2: Decode the ICMP timing covert channel (Q5)

Export the beacon ping timestamps: Decode the inter-packet delays into bits: Important: there are 281 packets, giving 280 intervals. Taking all 280 produces a spurious trailing character. Stop at 272 bits (the challenge tells you the answer is 34 characters).

```bash
tshark -r public.pcap \
  -Y 'icmp.type==8 && icmp.ident==9999' \
  -T fields -e frame.time_epoch -e icmp.seq > beacon.tsv
```

### exploitation: Step 2: Decode the ICMP timing covert channel (Q5) (command 2)

Export the beacon ping timestamps: Decode the inter-packet delays into bits: Important: there are 281 packets, giving 280 intervals. Taking all 280 produces a spurious trailing character. Stop at 272 bits (the challenge tells you the answer is 34 characters).

```python
times = [float(line.split("\t")[0]) for line in open("beacon.tsv")]

bits = "".join(
    "1" if curr - prev > 1.5 else "0"
    for prev, curr in zip(times, times[1:])
)

# The challenge tells us the result is 34 characters (272 bits).
message = bytes(int(bits[i:i+8], 2) for i in range(0, 272, 8))
print(message.decode())
# d0nt_ruN_th3_m4lw4r3_y4hh_82117caa
```

### exfiltration: Step 3: Reassemble the ICMP memory dump (Q6)

The script reconstruct_icmp.py does the heavy lifting. It parses the raw pcap, filters for ICMP echo requests with identifier 1337, strips the EXFIL prefix from each payload, and joins the chunks in sequence-number order. The script parses the pcap at the raw byte level (no tshark subprocess, no libpcap dependency), which matters here because we want to be completely sure we are not accidentally executing anything from the dump. The file header is MDMP — a Windows minidump format.

```bash
python3 reconstruct_icmp.py
# wrote 45109394 bytes from 32221 chunks to artifacts/exfil.dmp

md5sum artifacts/exfil.dmp
# c61e123e24a6025bc1aac86391385070
```

### exploitation: Step 4: Recover the AES key from memory (Q7)

The Python process that encrypted the video was dumped while the AES key and IV were still allocated in heap memory. A simple strings search finds them: The key is 32 ASCII bytes (AES-256); the IV is 16 ASCII bytes (one AES block). The service wants them joined with an underscore:

```bash
strings -a -n 16 artifacts/exfil.dmp | grep -E 'bd7bf|tr4pp'
# bd7bf788d62bdec9c219316da4487314
# y0u_g0t_tr4pp3d!
```

**Expected:** bd7bf788d62bdec9c219316da4487314_y0u_g0t_tr4pp3d!

### exploitation: Step 5: Decrypt the video and read the code (Q8)

Export the encrypted file from the pcap: Decrypt with Python (avoids any ambiguity about whether the tool treats the key as ASCII or hex): Playing the resulting MP4 shows an authorization code on screen: 16031115.

```bash
mkdir http_objects
tshark -r public.pcap -q --export-objects http,http_objects
```

**Expected:** shows an authorization code on screen: 16031115.

### exploitation: Step 5: Decrypt the video and read the code (Q8) (command 2)

Export the encrypted file from the pcap: Decrypt with Python (avoids any ambiguity about whether the tool treats the key as ASCII or hex): Playing the resulting MP4 shows an authorization code on screen: 16031115.

```python
from pathlib import Path
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

KEY = b"bd7bf788d62bdec9c219316da4487314"
IV  = b"y0u_g0t_tr4pp3d!"

ct = Path("http_objects/video.enc").read_bytes()
pt = AES.new(KEY, AES.MODE_CBC, IV).decrypt(ct)
Path("video.mp4").write_bytes(unpad(pt, AES.block_size))
```

**Expected:** shows an authorization code on screen: 16031115.

## Lessons Learned

- ICMP timing channels encode information in inter-packet delays, not in packet content. If ICMP payloads look boring, check the timestamps. A 1 s / 2 s cadence is a classic binary encoding.
- ICMP data exfiltration is straightforward to implement (chunk the file, send one chunk per ping, use the sequence number as an index) and straightforward to detect in a pcap once you know to look for a non-standard payload prefix.
- Memory forensics without a debugger — if a process was dumped while it held cryptographic material in memory, strings on the dump often finds keys and IVs in plaintext, especially when the keys were originally ASCII strings (as they were here).
- PE overlay math — the overlay starts at raw_offset(last_section) + raw_size(last_section) and ends at the physical EOF. pefile.get_overlay_data_start_offset() does this automatically.
- Zero-pad your hex answers — CTF answer checkers are often strict about formatting. When the expected format says "hexadecimal", try zero-padded uppercase (00009600) before concluding your math is wrong. We wasted time here before spotting this.
- Static-only malware triage — you can answer questions about malware structure (PE sections, embedded archives, metadata, string tables) without executing a single byte. 7z, pefile, exiftool, and a text editor are enough.
- Tools used: tshark, 7z, pefile, exiftool, hashlib (PBKDF2), Crypto.Cipher.AES, and the three scripts in this directory (reconstruct_icmp.py, reconstruct_rtp_h264.py, crack_wzaes_verifier.py).

## Source

- Repository: `hax1ng/compfest-ctf-2026`
- Path: `forensics/save-the-water/README.md`
- Commit: `aa0743c843bd72a77c79b2bfd77c1d32521d75bb`
- URL: https://github.com/hax1ng/compfest-ctf-2026/blob/aa0743c843bd72a77c79b2bfd77c1d32521d75bb/forensics/save-the-water/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

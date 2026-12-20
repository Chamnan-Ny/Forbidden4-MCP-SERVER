# Signal Fracture

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D117B1DAA18DDA7`
> Repository: hax1ng/css-ctf-2026-return-of-nexus
> Original path: forensics/signal-fracture/README.md
> Source: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/forensics/signal-fracture/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Css CTF 2026 Return Of Nexus
**Difficulty:** 

## Description

KBR-17 came back online for only fourteen seconds before the Nexus fabric collapsed. A passive tap captured the relay's final uplink, and technicians imaged the relay drive exactly as it was after emergency shutdown. The object we want (emergency_burst_17) was split into eight ordered fragments and scattered across three locations — some of them in duplicate, with a stale copy mixed in among the good ones. Attachment: Signal_Fracture.zip → a 64 MiB MBR disk image + a PCAP (see Files).

## Concept

Reproduce the documented solution for Signal Fracture and recover the flag.

## Objective

Reproduce the documented solution for Signal Fracture and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- Initial analysis
- Initial analysis (command 2)
- Exploitation
- Exploitation (command 2)

## Tools

python, tshark

## Phases

### analysis: Initial analysis

The archive contains KBR17_relay.img (64 MiB, MBR) and KBR17_uplink.pcap. Partition 1 is ext4; icat pulls out the maintenance note, a transfer log, the fragment format spec, the SQLite scheduler catalog, and three cache blobs — all committed under recovered/. The maintenance note sets the rules: The transfer manager keeps authoritative ordering and hashes in the scheduler catalog. The raw spool is a ring buffer: purging removes its index but does not zero old records. Passive uplink taps may con

```bash
mmls KBR17_relay.img         # p1 = ext4 @ sector 2048, p2 = raw spool ring
```

### analysis: Initial analysis (command 2)

The archive contains KBR17_relay.img (64 MiB, MBR) and KBR17_uplink.pcap. Partition 1 is ext4; icat pulls out the maintenance note, a transfer log, the fragment format spec, the SQLite scheduler catalog, and three cache blobs — all committed under recovered/. The maintenance note sets the rules: The transfer manager keeps authoritative ordering and hashes in the scheduler catalog. The raw spool is a ring buffer: purging removes its index but does not zero old records. Passive uplink taps may con

Documented artifact:
0x00  magic = "NXFR"       0x0C  payload_length (u32)
0x04  session_id (u32)     0x10  payload_crc32  (u32)
0x08  sequence (u16)       0x14  payload bytes ...
0x0A  total_fragments (u16)

### exploitation: Exploitation

recover.py loads the catalog from relay.db, then scans every candidate source for NXFR records, parses the header, and accepts a fragment only when both the CRC32 checks out *and* the payload SHA-256 equals the catalog entry for that sequence: It sweeps the raw image for NXFR magic, reads the ext4 cache *.blob files, and pulls the uplink payloads out of the PCAP with tshark: With all eight catalog-verified payloads in hand, it joins sequences 0..7 in order: The 6,725-byte object passes gzip -t a

```python
session, seq, total, length, crc = struct.unpack('>IHHII', data[4:20])
payload = data[20:20+length]
crc_ok  = zlib.crc32(payload) == crc
match   = f'{session:08X}' == SESSION and catalog.get(seq) == sha256(payload).hexdigest()
if match and crc_ok:
    records[seq].append((source, payload))
```

### exploitation: Exploitation (command 2)

recover.py loads the catalog from relay.db, then scans every candidate source for NXFR records, parses the header, and accepts a fragment only when both the CRC32 checks out *and* the payload SHA-256 equals the catalog entry for that sequence: It sweeps the raw image for NXFR magic, reads the ext4 cache *.blob files, and pulls the uplink payloads out of the PCAP with tshark: With all eight catalog-verified payloads in hand, it joins sequences 0..7 in order: The 6,725-byte object passes gzip -t a

```bash
tshark -r KBR17_uplink.pcap -Y 'udp.port == 4711' -T fields -e data.data
```

### exploitation: Exploitation (command 3)

recover.py loads the catalog from relay.db, then scans every candidate source for NXFR records, parses the header, and accepts a fragment only when both the CRC32 checks out *and* the payload SHA-256 equals the catalog entry for that sequence: It sweeps the raw image for NXFR magic, reads the ext4 cache *.blob files, and pulls the uplink payloads out of the PCAP with tshark: With all eight catalog-verified payloads in hand, it joins sequences 0..7 in order: The 6,725-byte object passes gzip -t a

```bash
python3 recover.py
image @0x...: seq=2/8 crc=True  catalog=False   <-- stale ring copy, rejected
pcap record 5: seq=6/8 crc=True catalog=False   <-- stale retry, rejected
...
reassembled: recovered/emergency_burst_17.bin size: 6725 sha256: 36d5a38f...2cb8
```

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- CRC32 proves integrity *of a copy*, not that the copy is the right one — a stale retry is
- Purging a ring-buffer index does not zero its records; raw-partition carving still yields
- When fragments come from multiple channels (disk, raw spool, network), key every candidate

## Source

- Repository: `hax1ng/css-ctf-2026-return-of-nexus`
- Path: `forensics/signal-fracture/README.md`
- Commit: `7cbcbb44022c3743af5d20968d431f7a55caf583`
- URL: https://github.com/hax1ng/css-ctf-2026-return-of-nexus/blob/7cbcbb44022c3743af5d20968d431f7a55caf583/forensics/signal-fracture/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

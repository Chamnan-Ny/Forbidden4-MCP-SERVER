# Torrent Analyze picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D936081284383111`
> Repository: url/picoctfsolutions-com-797ec47ab6
> Original path: https://picoctfsolutions.com/picoctf-2022-torrent-analyze
> Source: https://picoctfsolutions.com/picoctf-2022-torrent-analyze
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

A network capture shows BitTorrent traffic. Identify which file was downloaded by extracting the most frequent info_hash; the file name becomes the flag. Setup Download torrent.pcap Open the PCAP in Wireshark and filter for BitTorrent DHT traffic (e.g., bt-dht ). Wireshark has no dedicated bt-dht.info_hash field: the DHT dissector renders the value as a bencoded string and (on Wireshark 4.2 and newer) appends Info_hash= to the Info column, so read the hashes from there (or from the bencoded dictionary in the packet detail pane). The bittorrent.info_hash field exists only for the TCP handshake, and this capture carries no BitTorrent TCP sessions at all, so sorting on that field shows nothing. If you prefer the command line, tshark -r torrent.pcap -Y bt-dht -T fields -e _ws.col.info | grep -oE 'Info_hash=[0-9a-f]+' | sort | uniq -c | sort -rn | head ranks the DHT hashes by count instantly.

## Concept

A network capture shows BitTorrent traffic. Identify which file was downloaded by extracting the most frequent info_hash; the file name becomes the flag. Setup Download torrent.pcap Open the PCAP in Wireshark and filter for BitTorrent DHT traffic (e.g., bt-dht ). Wireshark has no dedicated bt-dht.info_hash field: the DHT dissector renders the value as a bencoded string and (on Wireshark 4.2 and newer) appends Info_hash= to the Info column, so read the hashes from there (or from the bencoded dictionary in the packet detail pane). The bittorrent.info_hash field exists only for the TCP handshake, and this capture carries no BitTorrent TCP sessions at all, so sorting on that field shows nothing. If you prefer the command line, tshark -r torrent.pcap -Y bt-dht -T fields -e _ws.col.info | grep -oE 'Info_hash=[0-9a-f]+' | sort | uniq -c | sort -rn | head ranks the DHT hashes by count instantly.

## Objective

Reproduce the documented solution for Torrent Analyze picoCTF 2022 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, strings, file, wireshark, tshark

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. For more PCAP triage workflow (display filters, follow-stream, exporting objects, working with tshark on the command line), see the Wireshark PCAP for CTF guide . 1. Step 1Locate the info_hashObservationThe capture carries BitTorrent DHT traffic with many info_hash values at differing frequencies. Count the occurrences and take the most frequent, which separates the real download target from routine routing m

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-797ec47ab6`
- Path: `https://picoctfsolutions.com/picoctf-2022-torrent-analyze`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-torrent-analyze

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# L3akCTF 2026 — L3ak APT (Forensics, 114 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7D09D76CDD1E5BC3`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/L3akCTF-2026/Forensics/l3akctf_2026_l3ak_apt.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/L3akCTF-2026/Forensics/l3akctf_2026_l3ak_apt.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** CTF Archive
**Difficulty:** 

## Description

A hacker bragged on a dark web forum about possessing "super secret data" and claimed to have joined an APT. We have a forensic copy of his system — prove he's a fraud.

## Concept

Discord leveldb is encrypted (safeStorage) — dead end for message content; the Cache_Data f_* files held cached images but were not the primary payload. The real content lived in Explorer thumbnails: carved JPEG/PNG blobs from thumbcache_1280.db, thumbcache_768.db, thumbcache_256.db (scan for FF D8 FF / 89 50 4E 47).

## Objective

Reproduce the documented solution for L3akCTF 2026 — L3ak APT (Forensics, 114 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon
- Analysis
- Exploit / Find

## Tools

file

## Phases

### recon: Recon

1. uTorrent — resume.dat (bencode) showed important files.7z downloaded to C:\Users\Max\Downloads\important files.7z (added 2026-06-07 21:21:56 UTC, done in 17 s). important files.torrent: single file important files.7z (7,168,714 B), tracker udp://tracker.opentrackr.org:1337/announce, created by qBittorrent v5.2.3 (created_torrent=0 → he did NOT make it — got it from the "dark web forum"). 2. Recent .lnk files (pylnk3) revealed the layout: Downloads\important files\Projects\media\ARS-SEC-154.pn

**Expected:** showed important files.

### analysis: Analysis

Discord leveldb is encrypted (safeStorage) — dead end for message content; the Cache_Data f_* files held cached images but were not the primary payload. The real content lived in Explorer thumbnails: carved JPEG/PNG blobs from thumbcache_1280.db, thumbcache_768.db, thumbcache_256.db (scan for FF D8 FF / 89 50 4E 47).

### exploitation: Exploit / Find

The thumbnails are all AI-generated fan art / memes, not intelligence: "RIZZLER" cyberpunk character — pink text at the bottom reads: <REDACTED_FLAG> "Mantis Blade V3.2" spec sheet (Arasaka), "Soulkiller 2.0" poster (Cyberpunk 2077) Ben 10 game screenshot, "SKILL ISSUE" memes, synthwave wallpapers

## Lessons Learned

- Thumbcache is a content source when payload files are absent — Explorer caches thumbnails of every image the user actually viewed; carve FFD8FF/PNG signatures directly out of thumbcache_1280.db (also 768/256/96/32).
- Bencode artifacts: uTorrent resume.dat gives download paths + timestamps; created_torrent flag distinguishes torrents the user made vs.
- Discord leveldb (local storage) is encrypted with app safeStorage → parse the Cache_Data instead for plaintext cached attachments.
- Screenshot proportions (720x1280) hint the source (phone) — helps read the story.
- Recent .lnk files reconstruct folder structure of data that was never collected.

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/L3akCTF-2026/Forensics/l3akctf_2026_l3ak_apt.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/L3akCTF-2026/Forensics/l3akctf_2026_l3ak_apt.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

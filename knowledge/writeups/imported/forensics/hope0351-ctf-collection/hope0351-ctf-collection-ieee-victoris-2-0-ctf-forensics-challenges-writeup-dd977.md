# IEEE Victoris 2.0 CTF Forensics Challenges Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2791A624A141986A`
> Repository: Hope0351/CTF-collection
> Original path: 05-forensics/writeups/medium/ieee-victoris-2-0-ctf-forensics-challenges-writeup-36b04e427ef0.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/05-forensics/writeups/medium/ieee-victoris-2-0-ctf-forensics-challenges-writeup-36b04e427ef0.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Category: Memory ForensicsDownload the challenge from hereand try to solve it. It’s a *memory dump*, so I will use my lovely tool Volatility3. At first, we need to know the *processes* that were run, so will use the *Pslist *plugin, and then we will see the last program the user opened *KeePass*. Okay, now when using the *cmdline *plugin will see this file. Need to *dump *the file, so, use the *Filescan *plugin and *grep *for it to get the *Virtaddr.* Now, *dump *the second file with the *dumpfiles *plugin and the *Virtaddr *is *0xc60007b1b820, *and rename the file. Move the file on windows and try to open it, it needs a password. Note: You need to download and install the KeePassprogram to

## Concept

Reproduce the documented solution for IEEE Victoris 2.0 CTF Forensics Challenges Writeup and recover the flag.

## Objective

Reproduce the documented solution for IEEE Victoris 2.0 CTF Forensics Challenges Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- VulnPass:
- VulnPass: (command 2)
- VulnPass: (command 3)
- Another Method:

## Tools

python, strings, file, volatility

## Phases

### analysis: VulnPass:

Category: Memory ForensicsDownload the challenge from hereand try to solve it. It’s a *memory dump*, so I will use my lovely tool Volatility3. At first, we need to know the *processes* that were run, so will use the *Pslist *plugin, and then we will see the last program the user opened *KeePass*. Okay, now when using the *cmdline *plugin will see this file. Need to *dump *the file, so, use the *Filescan *plugin and *grep *for it to get the *Virtaddr.* Now, *dump *the second file with the *dumpfi

```bash
python3 vol.py MEMDUMP.mem windows.pslist.PsList
```

**Expected:** Return to the memory dump to search for the password but nothing.

### analysis: VulnPass: (command 2)

Category: Memory ForensicsDownload the challenge from hereand try to solve it. It’s a *memory dump*, so I will use my lovely tool Volatility3. At first, we need to know the *processes* that were run, so will use the *Pslist *plugin, and then we will see the last program the user opened *KeePass*. Okay, now when using the *cmdline *plugin will see this file. Need to *dump *the file, so, use the *Filescan *plugin and *grep *for it to get the *Virtaddr.* Now, *dump *the second file with the *dumpfi

```bash
python3 vol.py MEMDUMP.mem windows.cmdline.CmdLine
```

**Expected:** Return to the memory dump to search for the password but nothing.

### analysis: VulnPass: (command 3)

Category: Memory ForensicsDownload the challenge from hereand try to solve it. It’s a *memory dump*, so I will use my lovely tool Volatility3. At first, we need to know the *processes* that were run, so will use the *Pslist *plugin, and then we will see the last program the user opened *KeePass*. Okay, now when using the *cmdline *plugin will see this file. Need to *dump *the file, so, use the *Filescan *plugin and *grep *for it to get the *Virtaddr.* Now, *dump *the second file with the *dumpfi

```bash
python3 vol.py MEMDUMP.mem windows.filescan.FileScan
```

**Expected:** Return to the memory dump to search for the password but nothing.

### analysis: Another Method:

You can solve this challenge with *strings*. Just remove 0 from the end of the first line. I hate the challenges that the flag stored in it, I prefer the challenges with questions.

```bash
strings MEMDUMP.mem | grep -i -A 1 egcert
```

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `05-forensics/writeups/medium/ieee-victoris-2-0-ctf-forensics-challenges-writeup-36b04e427ef0.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/05-forensics/writeups/medium/ieee-victoris-2-0-ctf-forensics-challenges-writeup-36b04e427ef0.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

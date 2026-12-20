# NoConName 2014 Quals: MISCall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3433958DB519BE72`
> Repository: ctfs/write-ups-2014
> Original path: ncn-ctf-quals-2014/MISCall/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ncn-ctf-quals-2014/MISCall/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Ncn CTF Quals 2014
**Difficulty:** 

## Description

(Here's a shorter writeup by the Balalaika crew: ) First let's determine the file type... It's a bzip2 compressed archive, let's decompress it and try again. So there's a tar file in it. Let's unpack it. A new directory was created. Can't be that easy, right? Nope, not so easy ;) Let's take a closer look... Aha! It's a Git repository. This looks better. Let's look at the commit log... Not much to see here, just one commit with the file we've already seen. But the repo is a bit too big to contain only this, there must be something else hidden here. The two obvious locations are the branches and the stash. Gotcha! Let's recover the files. Now flag.txt has a completely different content, it's t

## Concept

(Here's a shorter writeup by the Balalaika crew: ) First let's determine the file type... It's a bzip2 compressed archive, let's decompress it and try again. So there's a tar file in it. Let's unpack it. A new directory was created. Can't be that easy, right? Nope, not so easy ;) Let's take a closer look... Aha! It's a Git repository. This looks better. Let's look at the commit log... Not much to see here, just one commit with the file we've already seen. But the repo is a bit too big to contain only this, there must be something else hidden here. The two obvious locations are the branches and the stash. Gotcha! Let's recover the files. Now flag.txt has a completely different content, it's t

## Objective

Reproduce the documented solution for NoConName 2014 Quals: MISCall and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file, git

## Phases

### analysis: Write-up

(Here's a shorter writeup by the Balalaika crew: ) First let's determine the file type... It's a bzip2 compressed archive, let's decompress it and try again. So there's a tar file in it. Let's unpack it. A new directory was created. Can't be that easy, right? Nope, not so easy ;) Let's take a closer look... Aha! It's a Git repository. This looks better. Let's look at the commit log... Not much to see here, just one commit with the file we've already seen. But the repo is a bit too big to contain

```bash
file ctf
ctf: bzip2 compressed data, block size = 900k
```

### analysis: Write-up (command 2)

(Here's a shorter writeup by the Balalaika crew: ) First let's determine the file type... It's a bzip2 compressed archive, let's decompress it and try again. So there's a tar file in it. Let's unpack it. A new directory was created. Can't be that easy, right? Nope, not so easy ;) Let's take a closer look... Aha! It's a Git repository. This looks better. Let's look at the commit log... Not much to see here, just one commit with the file we've already seen. But the repo is a bit too big to contain

```bash
mv ctf ctf.bz2
bzip2 -d ctf.bz2
file ctf
ctf: POSIX tar archive (GNU)
```

### analysis: Write-up (command 3)

(Here's a shorter writeup by the Balalaika crew: ) First let's determine the file type... It's a bzip2 compressed archive, let's decompress it and try again. So there's a tar file in it. Let's unpack it. A new directory was created. Can't be that easy, right? Nope, not so easy ;) Let's take a closer look... Aha! It's a Git repository. This looks better. Let's look at the commit log... Not much to see here, just one commit with the file we've already seen. But the repo is a bit too big to contain

```bash
mv ctf ctf.tar
tar -xf ctf.tar
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `ncn-ctf-quals-2014/MISCall/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ncn-ctf-quals-2014/MISCall/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

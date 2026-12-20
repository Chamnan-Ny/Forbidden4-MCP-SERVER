# Fullchain

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55FC50794C0EA193`
> Repository: google/google-ctf
> Original path: 2021/quals/pwn-fullchain/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/pwn-fullchain/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2021
**Difficulty:** 

## Description

!!! This does not rebuild Chromium, see below for that !!! We don't store the VM image and built Chromium in Git because they are too big. If you rebuild the challenge you will also need to recreate the attachment archive. challenge/make_attachment.py creates the zip file with all the attachments. You will still need to upload it to GCS and update Dockerfile and metadata.yaml with the new URLs. If you rebuild/change the kernel or the kernel module you might need to update the kernel exploit in healthcheck (healthcheck/kernel_exploit.c) (see instructions near the top of the file). To rebuild the kernel exploit use

## Concept

!!! This does not rebuild Chromium, see below for that !!! We don't store the VM image and built Chromium in Git because they are too big. If you rebuild the challenge you will also need to recreate the attachment archive. challenge/make_attachment.py creates the zip file with all the attachments. You will still need to upload it to GCS and update Dockerfile and metadata.yaml with the new URLs. If you rebuild/change the kernel or the kernel module you might need to update the kernel exploit in healthcheck (healthcheck/kernel_exploit.c) (see instructions near the top of the file). To rebuild the kernel exploit use

## Objective

Reproduce the documented solution for Fullchain and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to deploy on kCTF
- How to rebuild the challenge
- How to rebuild the challenge (command 2)

## Tools

python, file, git

## Phases

### analysis: How to deploy on kCTF

Perform the documented How to deploy on kCTF step.

```bash
kctf chal start
```

### analysis: How to rebuild the challenge

!!! This does not rebuild Chromium, see below for that !!! We don't store the VM image and built Chromium in Git because they are too big. If you rebuild the challenge you will also need to recreate the attachment archive. challenge/make_attachment.py creates the zip file with all the attachments. You will still need to upload it to GCS and update Dockerfile and metadata.yaml with the new URLs. If you rebuild/change the kernel or the kernel module you might need to update the kernel exploit in h

```bash
cd challenge
make
```

### analysis: How to rebuild the challenge (command 2)

!!! This does not rebuild Chromium, see below for that !!! We don't store the VM image and built Chromium in Git because they are too big. If you rebuild the challenge you will also need to recreate the attachment archive. challenge/make_attachment.py creates the zip file with all the attachments. You will still need to upload it to GCS and update Dockerfile and metadata.yaml with the new URLs. If you rebuild/change the kernel or the kernel module you might need to update the kernel exploit in h

```bash
cd healthcheck
make
```

## Source

- Repository: `google/google-ctf`
- Path: `2021/quals/pwn-fullchain/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/pwn-fullchain/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

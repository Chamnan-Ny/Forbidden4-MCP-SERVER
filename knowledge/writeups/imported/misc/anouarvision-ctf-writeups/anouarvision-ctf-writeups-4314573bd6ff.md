# The Wrong Backup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB81BE91CE3897E7`
> Repository: AnouarVision/ctf-writeups
> Original path: ITSCyberGame/Girone_2026/2a_Giornata/Misc/IlBackupSbagliato/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/2a_Giornata/Misc/IlBackupSbagliato/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

A legacy backup server performed an incomplete restore. We provide an export of the filesystem. Analyze the layout and recover the flag. You are given an archive containing a partial filesystem export. The goal is to inspect the structure and recover the flag.

## Concept

A legacy backup server performed an incomplete restore. We provide an export of the filesystem. Analyze the layout and recover the flag. You are given an archive containing a partial filesystem export. The goal is to inspect the structure and recover the flag.

## Objective

Reproduce the documented solution for The Wrong Backup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Extraction and filesystem inspection
- 1. Extraction and filesystem inspection (command 2)
- 2. Collecting hints
- 2. Collecting hints (command 2)

## Tools

file, openssl

## Phases

### analysis: 1. Extraction and filesystem inspection

Extract the archive: The extracted layout:

```bash
tar -xzf backup_server.tar.gz
```

### analysis: 1. Extraction and filesystem inspection (command 2)

Extract the archive: The extracted layout:

Documented artifact:
backup_server/
├── tmp/
│   ├── .backup.enc          ← hidden encrypted file
│   └── restore.log
├── var/backups/
│   └── backup.sh            ← script with hardcoded password
├── etc/cron.d/
│   └── backup_job
└── home/sysadmin/
    ├── note.txt
    └── .hidden_backup/
        └── old_credentials.txt

### analysis: 2. Collecting hints

note.txt provides initial hints: restore.log shows a leftover encrypted dump: old_credentials.txt reveals the password: <REDACTED_SECRET> confirms the password and shows the decryption command:

Documented artifact:
Service: backup_restore
User: backup-operator
Password (historical restore): Summer2024!
Note: remove hardcoded credentials from backup.sh

**Expected:** - The script in /var/backups/backup.sh might contain obsolete credentials.
- Check the restore logs in /tmp/restore.log.
...
[2024-08-02 03:10:45] Incomplete cleanup: encrypted dump not removed.
[2024-08-02 03:10:45] Hint: search for hidden files in /tmp (name like .backup.*)

### analysis: 2. Collecting hints (command 2)

note.txt provides initial hints: restore.log shows a leftover encrypted dump: old_credentials.txt reveals the password: <REDACTED_SECRET> confirms the password and shows the decryption command:

```bash
ARCHIVE_IN="/tmp/.backup.enc"
RESTORE_OUT="/tmp/restore_output.tar.gz"
PASS="Summer2024!"  # TODO: remove hardcoded password

openssl enc -d -aes-256-cbc -pbkdf2 -in "$ARCHIVE_IN" -out "$RESTORE_OUT" -pass pass:"$PASS"
```

**Expected:** - The script in /var/backups/backup.sh might contain obsolete credentials.
- Check the restore logs in /tmp/restore.log.
...
[2024-08-02 03:10:45] Incomplete cleanup: encrypted dump not removed.
[2024-08-02 03:10:45] Hint: search for hidden files in /tmp (name like .backup.*)

### exploitation: 3. Decrypt the backup

Run the decryption command using the collected password: The decrypted file is a tar.gz containing flag.txt:

```bash
openssl enc -d -aes-256-cbc -pbkdf2 \
  -in backup_server/tmp/.backup.enc \
  -out restore_output.tar.gz \
  -pass pass:"Summer2024!"
```

### exploitation: 3. Decrypt the backup (command 2)

Run the decryption command using the collected password: The decrypted file is a tar.gz containing flag.txt:

```bash
tar -xzf restore_output.tar.gz -O flag.txt
```

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `ITSCyberGame/Girone_2026/2a_Giornata/Misc/IlBackupSbagliato/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/2a_Giornata/Misc/IlBackupSbagliato/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

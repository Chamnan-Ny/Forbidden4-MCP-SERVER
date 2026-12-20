# Manual vs All-in-One Solving - Comparison

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E247EB73168E30FA`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: forensics/Freelanced/solve/MANUAL_VS_AUTOMATED.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/forensics/Freelanced/solve/MANUAL_VS_AUTOMATED.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Recommendation: Use all-in-one solver for faster, more reliable challenge solving! 🚀

## Concept

Recommendation: Use all-in-one solver for faster, more reliable challenge solving! 🚀

## Objective

Reproduce the documented solution for Manual vs All-in-One Solving - Comparison and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ❌ MANUAL SOLVING (Using Original Separate Scripts)
- ✅ ALL-IN-ONE SOLVING (New Combined Approach)
- All-in-One Output (Clean)

## Tools

curl, python, file, openssl

## Phases

### analysis: ❌ MANUAL SOLVING (Using Original Separate Scripts)

❌ Problems with manual approach: ⏱️ 1+ hour of waiting for key brute-force 🔧 Multiple separate tools to run 📋 Manual file management between steps ❌ No error handling if step fails 🤷 Unclear which files to save 📊 No progress indication 🐛 Easy to make mistakes copying data between steps

```bash
# Step 1: Find the encryption key
./brutekey.sh
# Takes ~1 hour
# Output: valid_key.txt
# Must manually check output and copy key

# Step 2: Parse Discord messages
./parse-discord-messages.sh > messages.txt
# Must copy bot token from script
# Must manually verify channel ID
# Output: raw message content mixed with headers

# Step 3: For EACH FILE, manually decrypt
# Must know which lines in output are encrypted files
# Must create separate files for each payload
# Then run decrypt on each one
KEY=$(cat valid_key.txt | cut -d: -f2)
echo "ENCRYPTED_DATA_HERE" > file1.txt
./decrypt.sh file1.txt $KEY  # (doesn't exist, need to manually run openssl)

# Step 4: Crack database (if found)
python3 crackdb.py usersconf.sqlite rockyou.txt
# Requires external wordlist
# Takes hours for large wordlists

# Step 5: Manually search results for flag
grep -r MCSC *.decrypted
# Hope you decrypted everything correctly
```

### analysis: ✅ ALL-IN-ONE SOLVING (New Combined Approach)

✅ Benefits: ⏱️ 30-40 minutes total (optimized key finding) 🎯 Single entry point 📁 Automatic file management ✨ Comprehensive error handling 📊 Progress bars for each step ✅ Verification at each stage 🔒 Built-in fail-safes

```bash
# Just run this ONE command:
python3 solve-comprehensive.py

# The script automatically:
# ✓ Step 1: Finds encryption key (with progress bar)
# ✓ Step 2: Fetches Discord messages (automatic)
# ✓ Step 3: Extracts all encrypted files (automatic)
# ✓ Step 4: Decrypts each file (batch processing)
# ✓ Step 5: Attempts database cracking (optional)
# ✓ Summary: Shows all generated files

# Check results:
ls -la *.decrypted
cat valid_key.txt
grep -r MCSC *.decrypted
```

### analysis: All-in-One Output (Clean)

Difference: Manual: Confusing output, requires parsing and manual actions All-in-One: Clear progress, automatic processing, organized results

```bash
python3 solve-comprehensive.py

============ STEP 1: FINDING ENCRYPTION KEY ==========

[*] Searching for key containing: 2b2a712
[*] System ID: pc, Architecture: x86_64
[*] Time range: 2025-12-12 16:43:00 to 2025-12-12 17:43:00
Brute-forcing key: [████████████████░░░░] 65%

[+] Key match found!
[+] Key: afe7f1f245d554034423efe0d6ae18264ca12a4a5c7383a0f9d96dd353b4f292
[+] Timestamp: 2025-12-12 17:13:24

============ STEP 2: PARSING DISCORD MESSAGES ==========

[*] Fetching Discord messages...
[+] Discord messages fetched
[*] Parsing encrypted file data from messages...
[+] Extracted: encrypted_file_0.txt
[+] Extracted: encrypted_file_1.txt
[+] Extracted: encrypted_file_2.txt

============ STEP 3: DECRYPTING FILES ==========

[*] Found 3 encrypted files to decrypt
Decrypting files: [██████████████████░░] 75%
[+] Decrypted to: encrypted_file_0.decrypted
[+] Decrypted to: encrypted_file_1.decrypted
[+] Decrypted to: encrypted_file_2.decrypted

============ STEP 4: OPTIONAL - CRACKING SQLCIPHER DATABASE ==========

[!] sqlcipher is not installed. Skipping database cracking.

============ FORENSICS CHALLENGE SUMMARY ==========

[+] Forensics challenge solving completed!
[*] Generated files:
    ✓ valid_key.txt - Extracted encryption key
    ✓ encrypted_file_0.decrypted - Decrypted content
    ✓ encrypted_file_1.decrypted - Decrypted content
    ✓ encrypted_file_2.decrypted - Decrypted content

[+] Done!
```

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `forensics/Freelanced/solve/MANUAL_VS_AUTOMATED.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/forensics/Freelanced/solve/MANUAL_VS_AUTOMATED.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

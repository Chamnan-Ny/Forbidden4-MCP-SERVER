---
id: gap-forensics-office-ooxml
name: Encrypted Office OOXML recovery
description: Detect an encrypted DOCX/XLSX/PPTX OLE2 wrapper, extract the verifier, crack it, and recover embedded media.
category: forensics
triggers: [office, docx, xlsx, pptx, encrypted, office2john, msoffcrypto, cdfv2, ooxml]
tools: [file, xxd, python3, john, hashcat, msoffcrypto-tool, unzip, olefile]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 80
network: false
validation: tested
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-bad-memory-forensics-255-solves-50-points-367ab6]
references: [skill:forensics-category-overview, skill:challenge-bad-memory-forensics-255-solves-50-points-367ab6]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# Encrypted Office OOXML recovery

## Steps

### 1. Confirm the OLE2 encrypted wrapper

```bash
file "{attachment}"
xxd -l 16 "{attachment}"
python3 -c "import olefile; print(olefile.OleFileIO('{attachment}').listdir())" 2>/dev/null || true
```

Look for `CDFV2 Encrypted` and streams `DataSpaces/`, `EncryptedPackage`, `EncryptionInfo`.

### 2. Extract the verifier hash

```bash
python3 /usr/local/bin/office2john.py "{attachment}" 2>/dev/null | cut -d: -f2- > "{workspace}/office.hash" || true
head -c 160 "{workspace}/office.hash" 2>/dev/null || true
```

`$office$*2013*` is hashcat mode 9600; older 2007/2010 modes are 9400/9500.

### 3. Crack with a wordlist

```bash
if [ -s "{workspace}/office.hash" ] && [ -f "{workspace}/words.txt" ]; then
  hashcat -m 9600 -a 0 "{workspace}/office.hash" "{workspace}/words.txt" \
    --force --quiet --potfile-disable -o "{workspace}/cracked.txt" 2>&1 | tail -3
  cat "{workspace}/cracked.txt" 2>/dev/null
else
  echo "place a wordlist at {workspace}/words.txt, then rerun this step"
fi
```

### 4. Decrypt and extract media

```bash
msoffcrypto-tool -p '<password>' "{attachment}" "{workspace}/decrypted.docx" 2>&1 | tail -3
unzip -o "{workspace}/decrypted.docx" -d "{workspace}/docx" >/dev/null 2>&1 || true
find "{workspace}/docx" -path '*media*' -type f 2>/dev/null | head -20
strings -a "{workspace}/docx/word/document.xml" 2>/dev/null | grep -iE 'flag|secret' | head
```

## Expected

A decrypted OOXML file and its embedded media/text containing the flag.

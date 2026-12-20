# DEADFACE CTF - Dead Browse 1 Reverse Engineering Challenge Write-Up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D8D57B28E2B0EC4`
> Repository: Hope0351/CTF-collection
> Original path: 04-reverse-engineering/writeups/medium/deadface-ctf-dead-browse-1-reverse-engineering-challenge-write-up-9be8a0231814.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/04-reverse-engineering/writeups/medium/deadface-ctf-dead-browse-1-reverse-engineering-challenge-write-up-9be8a0231814.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

First after downloading the zip and extracting it, I ran file command to check the type of the binary. As we can see, it’s a 64 bit linux executable. Then i check specifically for any strings with auth to see if the auth key is hard coded in the binary. That wasnt the case as we can see.

## Concept

Reproduce the documented solution for DEADFACE CTF - Dead Browse 1 Reverse Engineering Challenge Write-Up and recover the flag.

## Objective

Reproduce the documented solution for DEADFACE CTF - Dead Browse 1 Reverse Engineering Challenge Write-Up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Step 2: Dynamic Analysis
- Step 3: Reverse Engineering with Ghidra
- Validating the Result

## Tools

curl, python, strings, file, ghidra

## Phases

### analysis: Step 2: Dynamic Analysis

Running the binary directly results in an error due to my kali linux not being able to install libwebkit2gtk. There fore i created a dockerfile with the code above to try and run it. But it shows Error {Bad_auth_key} and that’s when i figured out that i need to get the auth_key from the binary by reverse engineering it.

Documented artifact:
FROM ubuntu:22.04

RUN apt-get update && \
apt-get install -y libwebkit2gtk-4.0-37 curl && \
apt-get clean

COPY dead_browse /usr/local/bin/

CMD ["/usr/local/bin/dead_browse", "--url=http://deadbrowse.deadface.io:3000", "--auth-key=;XImq]gny9m}#OT#O*o#v#"]

**Expected:** shows Error {Bad_auth_key} and that’s when i figured out that i need to get the auth_key from the binary by reverse engineering it.

### analysis: Step 3: Reverse Engineering with Ghidra

Analyzing the binary in Ghidra for diassembly and decompilation gave us an interesting function that is handling the auth_key processing. The function receives param_1, which is the user-provided auth-key. There are hardcoded data blocks (local_48, local_40, etc.) that collectively form the encrypted_data. There is also a hardcoded key (local_56, local_4e, local_4a) that we'll refer to as key_data. The function computes the lengths of the key_data and the user-provided auth-key. It then calls FU

Documented artifact:
void FUN_00102b0c(char *param_1)

{
int iVar1;
size_t sVar2;
size_t sVar3;
long in_FS_OFFSET;
undefined8 local_56;
undefined4 local_4e;
undefined2 local_4a;
undefined8 local_48;
undefined8 local_40;
undefined8 local_38;
undefined4 local_30;
undefined local_2c;
long local_20;

local_20 = *(long *)(in_FS_OFFSET + 0x28);
local_48 = 0x5621161e143e150b;
local_40 = 0xd54144a0e462c26;
local_38 = 0x463b471620501340;
local_30 = 0x4011609;
local_2c = 0;
local_56 = 0x65726365735f796d;
local_4e = 0x656b5f74;
local_4a = 0x79;
puts("Checking user key...");
sVar2 = strlen((char *)&local_56);
sVar3 = strlen(param_1);
FUN_00102aa1(param_1,&local_56,sVar3,sVar2);
iVar1 = strcmp((char *)&local_48,param_1);
if (iVar1 == 0) {
printf("good key");
}
if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
/* WARNING: Subroutine does not return */
__stack_chk_fail();
}
return;
}

**Expected:** outputs “good key”.

### analysis: Validating the Result

To ensure the correctness of our reverse-engineered auth-key, we can: Compare the length of the recovered auth-key with the length of the encrypted_data. Verify that the XOR of the recovered auth-key and the key_data matches the encrypted_data. The final python script:

```text
# Given hexadecimal values
local_48_hex = '0x5621161e143e150b'
local_40_hex = '0x0d54144a0e462c26'
local_38_hex = '0x463b471620501340'
local_30_hex = '0x04011609'
local_2c_hex = '0x00'

local_56_hex = '0x65726365735f796d'
local_4e_hex = '0x656b5f74'
local_4a_hex = '0x79'

import struct

def hex_to_bytes(hex_str, length):
# Remove '0x' and pad the hex string to the required length
hex_str = hex_str[2:].zfill(length * 2)
# Convert hex string to bytes (assuming little-endian format)
return bytes.fromhex(hex_str)[::-1]

# Extract bytes from the given values (assuming little-endian format)
local_48_bytes = hex_to_bytes(local_48_hex, 8)
local_40_bytes = hex_to_bytes(local_40_hex, 8)
local_38_bytes = hex_to_bytes(local_38_hex, 8)
local_30_bytes = hex_to_bytes(local_30_hex, 4)
local_2c_bytes = hex_to_bytes(local_2c_hex, 1)

# Combine the encrypted data bytes
encrypted_data = (
local_48_bytes +
local_40_bytes +
local_38_bytes +
local_30_bytes +
local_2c_bytes
)

# Extract bytes for the key
local_56_bytes = hex_to_bytes(local_56_hex, 8)
local_4e_bytes = hex_to_bytes(local_4e_hex, 4)
local_4a_bytes = hex_to_bytes(local_4a_hex, 1)

# Combine the key bytes
key_bytes = local_56_bytes + local_4e_bytes + local_4a_bytes

# Calculate the length of the key
key_length = len(key_bytes)

# Reverse the XOR operation to recover param_1
param_1_bytes = bytearray()

for i in range(len(encrypted_data)):
key_byte = key_bytes[i % key_length]
decrypted_byte = encrypted_data[i] ^ key_byte
param_1_bytes.append(decrypted_byte)

# Output the result
print("Recovered param_1 bytes:", param_1_bytes)
print("Recovered param_1 in hex:", param_1_bytes.hex())
```

## Lessons Learned

- Reverse Engineering Skills: Understanding how to analyze binaries and interpret assembly code is crucial.
- XOR Operations: Recognizing and reversing XOR encryption is a common task in reverse engineering challenges.
- Dynamic vs. Static Analysis: When dynamic analysis is impractical, static analysis can provide the necessary insights.
- Scripting: Writing custom scripts (in Python, for example) is invaluable for automating the reversal of encryption or encoding schemes.

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `04-reverse-engineering/writeups/medium/deadface-ctf-dead-browse-1-reverse-engineering-challenge-write-up-9be8a0231814.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/04-reverse-engineering/writeups/medium/deadface-ctf-dead-browse-1-reverse-engineering-challenge-write-up-9be8a0231814.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

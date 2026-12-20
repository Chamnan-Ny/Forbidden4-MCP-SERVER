---
id: challenge-secured-transfer-17fa6a
name: Secured Transfer
description: Ghosts have been sending messages to each other through the aether, but we can't understand a word of it! Can you understand their riddles? Difficulty: Medium Overall difficulty for me: Easy In this challenge, we can download a file:
category: reverse
triggers: [secured transfer, decompilation, unknown, secured, transfer]
tools: [python, gdb, strings, file, wireshark, cyberchef]
artifacts: [.zip, .pcap, .so]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-38a910e322fb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# Secured Transfer

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-38a910e322fb.json` (`TECH-D2E8C3AA0B50E71B`)
**Source validation:** `imported`

## When to use

- Secured Transfer
- decompilation
- Unknown

## Steps

### 1. Background

Ghosts have been sending messages to each other through the aether, but we can't understand a word of it! Can you understand their riddles? Difficulty: Medium Overall difficulty for me: Easy In this challenge, we can download a file: Documented artifact: ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Secured-Transfer] └─# unzip rev_securedtransfer.zip Archive: rev_securedtransfer.zip inflating: securetransfer inflating: trace.pcap

### 2. Find the flag

Let's inspect that in WireShark! We can see there are 8 packets. How about the securetransfer? strings: Let's reverse engineering it via ghidra: In this function, we can see something: Using OPENSSL_init_crypto to encrypt data If argument equals to 3, it'll send a file to the receiver, and run function FUN_00101835 If argument equals to 1, it'll get the file from the sender, and run function FUN_00101b37 Let's rename it to send_and_receive function: In the function FUN_00101529, it seems like it Documented artifact: ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Secured-Transfer] └─# file securetransfer securetransfer: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=0457997eda987eb100de85a2954fc8b8fc660a53, for GNU/Linux 3.2.0, stripped ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Secured-Transfer] └─# chmod +x securetransfer

**Expected:** ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Secured-Transfer] └─# file trace.pcap trace.pcap: pcap capture file, microsecond ts (little-endian) - version 2.4 (Ethernet, capture length 65535) ... ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Secured-Transfer] └─# wireshark trace.pcap ... ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Secured-Transfer] └─# strings securetransfer [...] someinitialvalue ERROR: Socket creation failed ERROR: Invalid input address '%s' ERROR: Connection failed ERROR: Can

### 3. Find the flag (command 2)

Let's inspect that in WireShark! We can see there are 8 packets. How about the securetransfer? strings: Let's reverse engineering it via ghidra: In this function, we can see something: Using OPENSSL_init_crypto to encrypt data If argument equals to 3, it'll send a file to the receiver, and run function FUN_00101835 If argument equals to 1, it'll get the file from the sender, and run function FUN_00101b37 Let's rename it to send_and_receive function: In the function FUN_00101529, it seems like it

```bash
local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_38 = 's';
  local_2f = 0x65;
  local_2e = 0x74;
  local_2d = 0x6b;
  local_1d = 0x74;
  local_1c = 0x69;
  local_37 = 0x75;
  local_36 = 0x70;
  local_22 = 0x6e;
  local_21 = 99;
  local_1b = 0x6f;
  local_32 = 0x65;
  local_31 = 99;
  local_33 = 0x73;
  local_20 = 0x72;
  local_1f = 0x79;
  local_30 = 0x72;
  local_26 = 0x66;
  local_25 = 0x6f;
  local_24 = 0x72;
  local_1a = 0x6e;
  local_2c = 0x65;
  local_2b = 0x79;
  local_2a = 0x75;
  local_29 = 0x73;
  local_28 = 0x65;
  local_27 = 100;
  local_23 = 0x65;
  local_35 = 0x65;
  local_34 = 0x72;
  local_1e = 0x70;
  local_19 = 0x21;
  local_48 = "someinitialvalue";
  local_40 = EVP_CIPHER_CTX_new();
  if (local_40 == (EVP_CIPHER_CTX *)0x0) {
    iVar1 = 0;
  }
  else {
    cipher = EVP_aes_256_cbc();
    iVar1 = EVP_EncryptInit_ex(local_40,cipher,(ENGINE *)0x0,&local_38,(uchar *)local_48);
    if (iVar1 == 1) {
      iVar1 = EVP_EncryptUpdate(local_40,param_3,&local_50,param_1,param_2);
      if (iVar1 == 1) {
        local_4c = local_50;
        iVar1 = EVP_EncryptFinal_ex(local_40,param_3 + local_50,&local_50);
        if (iVar1 == 1) {
          local_4c = local_4c + local_50;
          EVP_CIPHER_CTX_free(local_40);
          iVar1 = local_4c;
        }
        else {
          iVar1 = 0;
        }
      }
      else {
        iVar1 = 0;
      }
    }
    else {
      iVar1 = 0;
    }
  }
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return iVar1;
}
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Secured-Transfer] └─# file trace.pcap trace.pcap: pcap capture file, microsecond ts (little-endian) - version 2.4 (Ethernet, capture length 65535) ... ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Secured-Transfer] └─# wireshark trace.pcap ... ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Secured-Transfer] └─# strings securetransfer [...] someinitialvalue ERROR: Socket creation failed ERROR: Invalid input address '%s' ERROR: Connection failed ERROR: Can

### 4. Find the flag (command 3)

Let's inspect that in WireShark! We can see there are 8 packets. How about the securetransfer? strings: Let's reverse engineering it via ghidra: In this function, we can see something: Using OPENSSL_init_crypto to encrypt data If argument equals to 3, it'll send a file to the receiver, and run function FUN_00101835 If argument equals to 1, it'll get the file from the sender, and run function FUN_00101b37 Let's rename it to send_and_receive function: In the function FUN_00101529, it seems like it

```bash
local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_38 = 's';
  local_2f = 0x65;
  local_37 = 0x75;
  local_36 = 0x70;
  local_26 = 0x66;
  local_25 = 0x6f;
  local_24 = 0x72;
  local_21 = 99;
  local_2e = 0x74;
  local_2d = 0x6b;
  local_1d = 0x74;
  local_1b = 0x6f;
  local_32 = 0x65;
  local_31 = 99;
  local_33 = 0x73;
  local_20 = 0x72;
  local_2b = 0x79;
  local_2a = 0x75;
  local_29 = 0x73;
  local_1c = 0x69;
  local_28 = 0x65;
  local_27 = 100;
  local_23 = 0x65;
  local_1f = 0x79;
  local_30 = 0x72;
  local_34 = 0x72;
  local_1e = 0x70;
  local_19 = 0x21;
  local_1a = 0x6e;
  local_2c = 0x65;
  local_35 = 0x65;
  local_22 = 0x6e;
  local_48 = "someinitialvalue";
  local_40 = EVP_CIPHER_CTX_new();
  if (local_40 == (EVP_CIPHER_CTX *)0x0) {
    iVar1 = 0;
  }
  else {
    cipher = EVP_aes_256_cbc();
    iVar1 = EVP_DecryptInit_ex(local_40,cipher,(ENGINE *)0x0,&local_38,(uchar *)local_48);
    if (iVar1 == 1) {
      iVar1 = EVP_DecryptUpdate(local_40,param_3,&local_50,param_1,param_2);
      if (iVar1 == 1) {
        local_4c = local_50;
        iVar1 = EVP_DecryptFinal_ex(local_40,param_3 + local_50,&local_50);
        if (iVar1 == 1) {
          local_4c = local_4c + local_50;
          EVP_CIPHER_CTX_free(local_40);
          iVar1 = local_4c;
        }
        else {
          iVar1 = 0;
        }
      }
      else {
        iVar1 = 0;
      }
    }
    else {
      iVar1 = 0;
    }
  }
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return iVar1;
}
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Secured-Transfer] └─# file trace.pcap trace.pcap: pcap capture file, microsecond ts (little-endian) - version 2.4 (Ethernet, capture length 65535) ... ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Secured-Transfer] └─# wireshark trace.pcap ... ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Reversing/Secured-Transfer] └─# strings securetransfer [...] someinitialvalue ERROR: Socket creation failed ERROR: Invalid input address '%s' ERROR: Connection failed ERROR: Can

## Placeholders to review

`EVP_CIPHER_CTX`, `ENGINE`, `WARNING`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

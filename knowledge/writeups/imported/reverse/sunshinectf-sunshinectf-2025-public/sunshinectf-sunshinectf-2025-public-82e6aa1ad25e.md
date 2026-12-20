# SunshineCTF 2025 - PlutoChat Official Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-069806D2753A5148`
> Repository: SunshineCTF/SunshineCTF-2025-Public
> Original path: RE/PlutoChat/writeup.md
> Source: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/PlutoChat/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** SunshineCTF 2025 Public
**Difficulty:** 

## Description

The user is given a binary plutochat and a PCAP evidence.pcap. The description of the challenge is: We suspect one of our top engineers has been siphoning information from our space operations. We saw some weird chatting app on his computer, so we started capturing packets between him and the chat server. He must've caught on, though, because he shut down the server and these packets are all we have. We think there's some weird encryption going on - can you help us? This means we're looking for some sort of secret in a message sent with this chat application in this PCAP. The plutochat binary has the following file command output:

## Concept

The user is given a binary plutochat and a PCAP evidence.pcap. The description of the challenge is: We suspect one of our top engineers has been siphoning information from our space operations. We saw some weird chatting app on his computer, so we started capturing packets between him and the chat server. He must've caught on, though, because he shut down the server and these packets are all we have. We think there's some weird encryption going on - can you help us? This means we're looking for some sort of secret in a message sent with this chat application in this PCAP. The plutochat binary has the following file command output:

## Objective

Reproduce the documented solution for SunshineCTF 2025 - PlutoChat Official Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction
- Launching the Application
- Reversing in Ghidra
- Reversing in Ghidra (command 2)

## Tools

python, file, ghidra, pycryptodome

## Phases

### analysis: Introduction

The user is given a binary plutochat and a PCAP evidence.pcap. The description of the challenge is: We suspect one of our top engineers has been siphoning information from our space operations. We saw some weird chatting app on his computer, so we started capturing packets between him and the chat server. He must've caught on, though, because he shut down the server and these packets are all we have. We think there's some weird encryption going on - can you help us? This means we're looking for

Documented artifact:
plutochat: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=821a0876d2b443322aa3dcfa70b79e3c5095df27, for GNU/Linux 3.2.0, stripped

### analysis: Launching the Application

When launching the application and attempting to log in, you get a prompt like this: This is to be expected, as the description stated the servers were taken offline. So, without a server, what are we supposed to do?

```bash
./plutochat
Login to PlutoChat
Username: testing
Password: <REDACTED_SECRET>
Could not connect to PlutoChat servers. Try again later!
```

### analysis: Reversing in Ghidra

When opening the binary in Ghidra, you are led to the entry point, with the following code: This means FUN_00101d6d is our main() function. Let's rename it and hop in: main() appears to handle the prompt we were shown earlier for logging in to the application. It connects to 127.0.0.1 on port 0x7a69 (31337). We can positively identify some of the variables: local_c is the application's socket file descriptor (sockfd) local_118 is the username provided by the user local_218 is the password provid

```c
void processEntry entry(undefined8 param_1,undefined8 param_2)

{
  undefined1 auStack_8 [8];
  
  __libc_start_main(FUN_00101d6d,param_2,&stack0x00000008,FUN_00101ee0,FUN_00101f40,param_1,
                    auStack_8);
  do {
                    /* WARNING: Do nothing block with infinite loop */
  } while( true );
}
```

**Expected:** shown earlier for logging in to the application.

### analysis: Reversing in Ghidra (command 2)

When opening the binary in Ghidra, you are led to the entry point, with the following code: This means FUN_00101d6d is our main() function. Let's rename it and hop in: main() appears to handle the prompt we were shown earlier for logging in to the application. It connects to 127.0.0.1 on port 0x7a69 (31337). We can positively identify some of the variables: local_c is the application's socket file descriptor (sockfd) local_118 is the username provided by the user local_218 is the password provid

```c
undefined8 main(void)

{
  uint16_t uVar1;
  in_addr_t iVar2;
  int iVar3;
  sockaddr local_228;
  char local_218 [256];
  char local_118 [268];
  int local_c;
  
  puts("Login to PlutoChat");
  printf("Username: ");
  fgets(local_118,0x100,stdin);
  printf("Password: ");
  fgets(local_218,0x100,stdin);
  local_c = socket(2,1,0);
  if (local_c == -1) {
    puts("Could not connect to PlutoChat servers. Try again later!");
    exit(0);
  }
  local_228.sa_data[6] = '\0';
  local_228.sa_data[7] = '\0';
  local_228.sa_data[8] = '\0';
  local_228.sa_data[9] = '\0';
  local_228.sa_data[10] = '\0';
  local_228.sa_data[0xb] = '\0';
  local_228.sa_data[0xc] = '\0';
  local_228.sa_data[0xd] = '\0';
  local_228.sa_family = 2;
  local_228.sa_data[0] = '\0';
  local_228.sa_data[1] = '\0';
  local_228.sa_data[2] = '\0';
  local_228.sa_data[3] = '\0';
  local_228.sa_data[4] = '\0';
  local_228.sa_data[5] = '\0';
  iVar2 = inet_addr("127.0.0.1");
  local_228.sa_data._2_4_ = iVar2;
  uVar1 = htons(0x7a69);
  local_228.sa_data._0_2_ = uVar1;
  iVar3 = connect(local_c,&local_228,0x10);
  if (iVar3 != 0) {
    puts("Could not connect to PlutoChat servers. Try again later!");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  FUN_00101cd7(local_c);
  FUN_0010189a(local_c,local_118,local_218);
  while (DAT_0010422c == 0) {
    usleep(100000);
  }
  FUN_001019e3(local_c);
  return 0;
}
```

**Expected:** shown earlier for logging in to the application.

### analysis: Reversing in Ghidra (command 3)

When opening the binary in Ghidra, you are led to the entry point, with the following code: This means FUN_00101d6d is our main() function. Let's rename it and hop in: main() appears to handle the prompt we were shown earlier for logging in to the application. It connects to 127.0.0.1 on port 0x7a69 (31337). We can positively identify some of the variables: local_c is the application's socket file descriptor (sockfd) local_118 is the username provided by the user local_218 is the password provid

```c
undefined8 FUN_00101cd7(undefined4 param_1)
{
  undefined8 uVar1;
  pthread_t local_20;
  int local_14;
  undefined4 *local_10;
  
  local_10 = (undefined4 *)malloc(4);
  if (local_10 == (undefined4 *)0x0) {
    perror("There was an error initializing PlutoChat. Please try again.");
    uVar1 = 0xffffffff;
  }
  else {
    *local_10 = param_1;
    local_14 = pthread_create(&local_20,(pthread_attr_t *)0x0,FUN_00101cae,local_10);
    if (local_14 == 0) {
      pthread_detach(local_20);
      uVar1 = 0;
    }
    else {
      perror("There was an error initializing PlutoChat. Please try again.");
      free(local_10);
      uVar1 = 0xffffffff;
    }
  }
  return uVar1;
}
```

**Expected:** shown earlier for logging in to the application.

### exploitation: Examining and Decrypting Packets

Now that we know how the encryption works, we can go about this a few ways: Reimplement the key derivation function in another programming language Call the key derivation function with a debugger For the purposes of writeup, we are choosing the first option. Let's start by getting a basic program to print the packet bytes: For now, let's extract the seed and length: We now need to extract DAT_00104100 and DAT_00104120, the base arrays used in the key derivation function. We need to define the f

```py
import dpkt
import binascii

with open('evidence.pcap', 'rb') as f:
    pcap = dpkt.pcap.Reader(f)
    for timestamp, buf in pcap.readpkts():
        eth = dpkt.ethernet.Ethernet(buf)
        ip = eth.data
        if isinstance(ip.data, dpkt.tcp.TCP):
            tcp = ip.data
            packet_data = tcp.data
            if packet_data != b'':
                print(binascii.hexlify(packet_data))

# output:
# b'c6237f77200000007eba8d0f617bf90990dad469793c700fa16724ea028c3d4db57e0c80a077e0d5' ...
```

### exploitation: Examining and Decrypting Packets (command 2)

Now that we know how the encryption works, we can go about this a few ways: Reimplement the key derivation function in another programming language Call the key derivation function with a debugger For the purposes of writeup, we are choosing the first option. Let's start by getting a basic program to print the packet bytes: For now, let's extract the seed and length: We now need to extract DAT_00104100 and DAT_00104120, the base arrays used in the key derivation function. We need to define the f

```py
# new import
import struct

# continuing earlier code
if packet_data != b'':
    print(binascii.hexlify(packet_data))
    seed, length = struct.unpack("II", packet_data[:8])
    print(f"Seed: {hex(seed)}")
    print(f"Length: {length}")
```

### exploitation: Examining and Decrypting Packets (command 3)

Now that we know how the encryption works, we can go about this a few ways: Reimplement the key derivation function in another programming language Call the key derivation function with a debugger For the purposes of writeup, we are choosing the first option. Let's start by getting a basic program to print the packet bytes: For now, let's extract the seed and length: We now need to extract DAT_00104100 and DAT_00104120, the base arrays used in the key derivation function. We need to define the f

```py
DAT_104100 = [ 0x0d, 0x08, 0x11, 0x0c, 0x0e, 0x07, 0x00, 0x05, 0x09, 0x04, 0x0b, 0x10, 0x06, 0x12, 0x0a, 0x01, 0x02, 0x03, 0x0f, 0x13 ]
DAT_104120 = [ 0xba, 0x79, 0xce, 0x55, 0x64, 0x13, 0x62, 0x21, 0xbf, 0xcc, 0x96, 0x0f, 0x68, 0x95, 0x2d, 0x51, 
               ...
               0x7d, 0x4d, 0x97, 0x1a, 0x3c, 0xb0, 0x80, 0x90, 0x4a, 0xae, 0x24, 0x88, 0xad, 0x04, 0x30, 0xe3 ]
```

## Source

- Repository: `SunshineCTF/SunshineCTF-2025-Public`
- Path: `RE/PlutoChat/writeup.md`
- Commit: `2298771a7313a38d5bfbdca94f558b75b9eaf1ac`
- URL: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/PlutoChat/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

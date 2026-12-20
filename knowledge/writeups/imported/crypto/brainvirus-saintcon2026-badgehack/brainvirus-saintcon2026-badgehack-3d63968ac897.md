# Beginner's Guide to Hacking the SAINTCON 2026 Badge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92ABBAC363AD5DFD`
> Repository: BrainVirus/SAINTCON2026-BadgeHack
> Original path: BEGINNER_GUIDE.md
> Source: https://github.com/BrainVirus/SAINTCON2026-BadgeHack/blob/49373526e00e386a447698b4debd95974f020578/BEGINNER_GUIDE.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** SAINTCON 2026 BadgeHack
**Difficulty:** 

## Description

1. CTF Flags Captured: Flag 1: {At0m1c_Ut0p1a_1955} *(XOR 0xCC @ 0x10028088, printed via CLI)* Flag 2: {R4ygun_G0th13_Ph4s3} *(Deobfuscated from firmware byte table @ 0x100280bc, EEPROM gated)* Flag 3: {Fly1ng_C4r_Pr0m1s3} *(Decrypted via GOST 28147-89 / Magma @ 0x100280a0; special credit to r3tr0hck342)* Decoy: {Rusty_C0d3_1s_4w3s0m3} *(Unused plaintext strings bait @ 0x10028070)* 2. Achievements Unlocked: 32 / 32 (30 via serial script + Konami Code + First Departure). 3. In-Game Reward: Starting *Wayfarer* with ₡5,800 credits (scaled by achievement count). [!NOTE] In standard game mode, you start the game with only 1 crew member (the Captain) and recruit specialists later at stations or during random encounters. Hardware Easter Egg (5 Starting Crew): To start *Wayfarer* with all 5 specialist crew members (Captain, Pilot, Engineer, Scientist, Medic) immediately loaded, you must bridge s

## Concept

1. CTF Flags Captured: Flag 1: {At0m1c_Ut0p1a_1955} *(XOR 0xCC @ 0x10028088, printed via CLI)* Flag 2: {R4ygun_G0th13_Ph4s3} *(Deobfuscated from firmware byte table @ 0x100280bc, EEPROM gated)* Flag 3: {Fly1ng_C4r_Pr0m1s3} *(Decrypted via GOST 28147-89 / Magma @ 0x100280a0; special credit to r3tr0hck342)* Decoy: {Rusty_C0d3_1s_4w3s0m3} *(Unused plaintext strings bait @ 0x10028070)* 2. Achievements Unlocked: 32 / 32 (30 via serial script + Konami Code + First Departure). 3. In-Game Reward: Starting *Wayfarer* with ₡5,800 credits (scaled by achievement count). [!NOTE] In standard game mode, you start the game with only 1 crew member (the Captain) and recruit specialists later at stations or during random encounters. Hardware Easter Egg (5 Starting Crew): To start *Wayfarer* with all 5 specialist crew members (Captain, Pilot, Engineer, Scientist, Medic) immediately loaded, you must bridge s

## Objective

Reproduce the documented solution for Beginner's Guide to Hacking the SAINTCON 2026 Badge and recover the flag.

## Prerequisites

- Instead of manually typing 30 codes and setting your handle by hand into the terminal, we can automate the entire setup over the USB serial interface. We included scripts/setup_badge.py (and wrapper scripts/setup_badge.sh). Run it directly from your terminal with whatever username or hacker alias you want on your badge: [!IMPORTANT] You do not need to type BrainVirus! Replace with your own preferr

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Identify the USB Device
- 1. Identify the USB Device (command 2)
- 2. Connect to the Badge Terminal
- Phase 2: Shell Reconnaissance & Built-In Commands

## Tools

python, strings, file, radare2

## Phases

### analysis: 1. Identify the USB Device

Connect the badge to your Linux laptop using a USB-C data cable. Check dmesg: You will see the Raspberry Pi Pico CDC serial device appear and bind to a virtual COM port: In Linux, serial devices live in /dev/ttyACM* or /dev/ttyUSB*. Check permissions:

```bash
dmesg | tail -n 20
```

**Expected:** cdc_acm 1-2:1.0: ttyACM0: USB ACM device

### analysis: 1. Identify the USB Device (command 2)

Connect the badge to your Linux laptop using a USB-C data cable. Check dmesg: You will see the Raspberry Pi Pico CDC serial device appear and bind to a virtual COM port: In Linux, serial devices live in /dev/ttyACM* or /dev/ttyUSB*. Check permissions:

```bash
ls -l /dev/ttyACM0
```

**Expected:** cdc_acm 1-2:1.0: ttyACM0: USB ACM device

### analysis: 2. Connect to the Badge Terminal

You don't need proprietary software to talk to microcontrollers. Use any standard terminal emulator at 115,200 baud (or 9600): Press Enter. The badge will respond with its interactive shell prompt:

```bash
# Option A: using picocom (lightweight, Ctrl+A then Ctrl+X to exit)
picocom -b 115200 /dev/ttyACM0

# Option B: using screen (Ctrl+A then \ to exit)
screen /dev/ttyACM0 115200
```

**Expected:** >

### exploitation: Phase 2: Shell Reconnaissance & Built-In Commands

Just like exploring an unknown shell, test basic reconnaissance commands:

**Expected:** > HELP
Commands:
  HELP               - Display this help message
  IDENT              - Identify badge
  HANDLE       - Set player handle
  UNLOCK       - Unlock achievement (e.g. SC_DUST_FLUX)
  CLEAR              - Clear screen
>

### analysis: 2. Renaming Your Handle

You can change your handle at any time. The name is permanently stored into the badge's EEPROM:

**Expected:** > HANDLE BrainVirus
Your new handle is "BrainVirus"

### analysis: 3. Testing Your First Unlock Code

Notice that HELP leaked a sample unlock code: SC_DUST_FLUX. Let's enter it:

**Expected:** > UNLOCK SC_DUST_FLUX
UNLOCK: OK
...
> UNLOCK SC_DUST_FLUX
UNLOCK: ALREADY UNLOCKED

### analysis: Phase 3: The Starfield Cipher (`SC_GRAV_SHIFT`)

Type CLEAR in the terminal: This looks like random ASCII art, but in security CTFs, nothing is an accident.

**Expected:** > CLEAR
============================== terminal connected ==============================

                +                           D                       Y           

     D                   T                          J                           

                             S                               G                  

           V                            +                                       

                    H             B                     O                       

================================================================================
>

### flag_recovery: 1. Capturing Flag 3: The Decoy Bait & The Real GOST Cipher (`0x280a0`)

Recall that running FLAG 3 in Phase 2 printed:

**Expected:** > FLAG 3
Flag: ***********************

### analysis: The Decoy Trap (`{Rusty_C0d3_1s_4w3s0m3}`)

If you run strings badge_backup.bin | grep "{", the first string that immediately appears in the flash image is: [!IMPORTANT] Credit: Massive thanks to r3tr0hck342 for pointing out that {Rusty_C0d3_1s_4w3s0m3} is actually a decoy trap and discovering the real GOST/Magma cipher implementation! This string is an intentional decoy! Every single command path (FLAG 1, FLAG 2, FLAG 3, or syntax error) immediately overwrites the buffer before printing. The decoy string is *never* printed under any cond

**Expected:** {Rusty_C0d3_1s_4w3s0m3}

### flag_recovery: The Real Flag 3: GOST 28147-89 (Magma) Decryption

When FLAG 3 is entered (0x100102fe): 1. The firmware loads 24 encrypted bytes from flash address 0x100280a0 (file offset 0x280a0). 2. It initializes the GOST 28147-89 (Magma) block cipher—a 64-bit Feistel cipher—using the 256-bit key from flash offset 0x1763ac (mapped to 0x20001810 in SRAM) and S-boxes at 0x1016ddc0 (0x16ddc0). 3. It runs three 8-byte blocks through 32 rounds of Feistel decryption, recovering the real plaintext: {Fly1ng_C4r_Pr0m1s3} (padded with 4 bytes of PKCS#7 \x04). 4. *Only

Documented artifact:
10010326:  mov.w r3, #0x2a2a2a2a      ; 0x2A is ASCII for '*' ('****')!
1001032a:  str   r3, [sp, #48]
1001032c:  strd  r3, r3, [sp, #32]    ; deliberately overwrites the buffer with asterisks!
10010330:  strd  r3, r3, [sp, #40]
10010338:  b.n   0x1001008a           ; jumps to print "Flag: ***********************"

### flag_recovery: How to Decrypt the Real Flag 3:

Because the ciphertext, round keys, and S-boxes are all in badge_backup.bin, we can decrypt the true flag statically in Python: Output: (You can also run scripts/decrypt_flags.py to automatically extract and decrypt all 3 flags and print the honeypot analysis).*

```bash
python3 -c "
import struct
with open('badge_backup.bin', 'rb') as f:
    data = f.read()

sbox = data[0x16ddc0 : 0x16ddc0 + 128]
K = struct.unpack('> (4 * i)) & 0xF)] > 21)) & 0xFFFFFFFF

pt = bytearray()
for b in range(0, 24, 8):
    L, R = struct.unpack('<2I', ct[b:b+8])
    for rnd in range(32):
        L, R = R ^ f_step(L, K[idx[rnd]]), L
    pt.extend(struct.pack('<2I', R, L))

pad = pt[-1]
flag3 = pt[:-pad].decode('ascii')
print(f'Real Flag 3: {flag3}')
"
```

**Expected:** Real Flag 3: {Fly1ng_C4r_Pr0m1s3}

### flag_recovery: 2. Capturing Flag 2: The "PLUM" EEPROM Bypass (`0x280bc`)

When we entered FLAG 2 on the CLI in Phase 2, the badge replied: Looking at the disassembly of the FLAG 2 branch at 0x1001033a: 1. The badge performs an I2C read of the first 8 bytes of an external memory chip (0x1000e33c). 2. At 0x10010348, it compares the first 4 bytes against 0x4d554c50—which is ASCII for "PLUM"! 3. If the chip does not return "PLUM", it prints Flag: INVALID. 4. If "PLUM" is detected, it loads a 21-byte scrambled array from flash address 0x100280bc (offset 0x280bc) and decryp

Documented artifact:
10010344:  ldr   r3, [pc, #136]       ; loads 0x4d554c50 ("PLUM" in ASCII) from 0x100103d0
10010346:  ldr   r2, [sp, #0]         ; loads first 4 bytes returned from I2C EEPROM
10010348:  cmp   r2, r3               ; Does the external chip say "PLUM"?
1001034a:  beq.n 0x10010358           ; Match -> jump to decryption routine!
1001034e:  ldr   r1, [pc, #132]       ; No match -> loads pointer to string "INVALID"
...
1001035a:  ldr   r6, [pc, #124]       ; loads address 0x100280bc (flash offset 0x280bc)

**Expected:** > FLAG 2
Flag: INVALID
...
[202, 227, 39, 128, 65, 63, 24, 116, 125, 71, 223, 66, 171, 151, 106, 119, 104, 231, 143, 155, 194]
...
{R4ygun_G0th13_Ph4s3}

## Source

- Repository: `BrainVirus/SAINTCON2026-BadgeHack`
- Path: `BEGINNER_GUIDE.md`
- Commit: `49373526e00e386a447698b4debd95974f020578`
- URL: https://github.com/BrainVirus/SAINTCON2026-BadgeHack/blob/49373526e00e386a447698b4debd95974f020578/BEGINNER_GUIDE.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

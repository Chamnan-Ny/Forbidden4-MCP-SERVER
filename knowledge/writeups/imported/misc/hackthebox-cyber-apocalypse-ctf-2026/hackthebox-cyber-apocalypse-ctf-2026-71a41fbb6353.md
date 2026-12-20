# pret

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-88F529F14D233498`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: hardware/Thermal Receipt/htb/pret/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/hardware/Thermal%20Receipt/htb/pret/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Is your printer secure? Check before someone else does... PRET is a new tool for printer security testing developed in the scope of a Master's Thesis at Ruhr University Bochum. It connects to a device via network or USB and exploits the features of a given printer language. Currently PostScript, PJL and PCL are supported which are spoken by most laser printers. This allows cool stuff like capturing or manipulating print jobs, accessing the printer's file system and memory or even causing physical damage to the device. All attacks are documented in detail in the Hacking Printers Wiki. The main idea of PRET is to facilitate the communication between the end-user and the printer. Thus, after en

## Concept

Is your printer secure? Check before someone else does... PRET is a new tool for printer security testing developed in the scope of a Master's Thesis at Ruhr University Bochum. It connects to a device via network or USB and exploits the features of a given printer language. Currently PostScript, PJL and PCL are supported which are spoken by most laser printers. This allows cool stuff like capturing or manipulating print jobs, accessing the printer's file system and memory or even causing physical damage to the device. All attacks are documented in detail in the Hacking Printers Wiki. The main idea of PRET is to facilitate the communication between the end-user and the printer. Thus, after en

## Objective

Reproduce the documented solution for pret and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Usage
- Generic Commands
- Generic Commands (command 2)
- Generic Commands (command 3)

## Tools

file, wireshark

## Phases

### analysis: Usage

Example usage: $ ./pret.py laserjet.lan ps $ ./pret.py /dev/usb/lp0 pjl Positional Arguments: PRET requires a valid target and a printer language as arguments. The target can either be the IP address/hostname of a network printer (with port 9100/tcp open) or a device like /dev/usb/lp0 for a local USB printer. To quickly discover all network printers in your subnet using SNMP broadcast, simply run PRET without arguments: The printer language to be abused must be one of ps, pjl or pcl. Not all lan

```bash
./pret.py
No target given, discovering local printers

address          device                       uptime    status
───────────────────────────────────────────────────────────────────────────────
{target_ip}      hp LaserJet 4250             10:21:49   Ready
{target_ip}     HP LaserJet M3027 MFP        13 days    Paper jam
{target_ip}     Lexmark X792                 153 days   Ready
{target_ip}     Brother MFC-7860DW           16:31:17   Sleep mode
```

**Expected:** usage: pret.py [-h] [-s] [-q] [-d] [-i file] [-o file] target {ps,pjl,pcl}

positional arguments:
  target                printer device or hostname
  {ps,pjl,pcl}          printing language to abuse

optional arguments:
  -h, --help            show this help message and exit
  -s, --safe            verify if language is supported
  -q, --quiet           suppress warnings and chit-chat
  -d, --debug           enter debug mode (show traffic)
  -i file, --load file  load and run commands from file
  -o file, --log file   log raw data sent to the target

### analysis: Generic Commands

After connecting to a printer device, you will see the PRET shell and can execute various commands: A list of generic PRET commands is given below: Generic file system operations with a PS/PJL/PCL specific implementation are:

```bash
./pret.py laserjet.lan pjl
      ________________
    _/_______________/|
   /___________/___//||   PRET | Printer Exploitation Toolkit v0.25
  |===        |----| ||    by Jens Mueller 
  |           |   ô| ||
  |___________|   ô| ||
  | ||/.´---.||    | ||        「 cause your device can be
  |-||/_____\||-.  | |´           more fun than paper jams 」
  |_||=L==H==||_|__|/

     (ASCII art by
     Jan Foerster)

Connection to laserjet.lan established
Device:   hp LaserJet 4250

Welcome to the pret shell. Type help or ? to list commands.
laserjet.lan:/> help

Available commands (type help ):
=======================================
append  debug    edit    free  id    ls       open      restart   timeout
cat     delete   env     fuzz  info  mirror   printenv  selftest  touch
cd      df       exit    get   load  mkdir    put       set       traversal
chvol   disable  find    help  lock  nvram    pwd       site      unlock
close   display  format  hold  loop  offline  reset     status    version

laserjet.lan:/> ls ../../
-      834   .profile
d        -   bin
d        -   dev
d        -   etc
d        -   hp
d        -   hpmnt
-     1276   init
d        -   lib
d        -   pipe
d        -   tmp
laserjet.lan:/> exit
```

### analysis: Generic Commands (command 2)

After connecting to a printer device, you will see the PRET shell and can execute various commands: A list of generic PRET commands is given below: Generic file system operations with a PS/PJL/PCL specific implementation are:

Documented artifact:
help      List available commands or get detailed help with 'help cmd'.
debug     Enter debug mode. Use 'hex' for hexdump:  debug [hex]
load      Run commands from file:  load cmd.txt
loop      Run command for multiple arguments:  loop    …
open      Connect to remote device:  open 
close     Disconnect from device.
timeout   Set connection timeout:  timeout 
discover  Discover local printer devices via SNMP.
print     Print image file or raw text:  print |"text"
site      Execute custom command on printer:  site 
exit      Exit the interpreter.

### analysis: Generic Commands (command 3)

After connecting to a printer device, you will see the PRET shell and can execute various commands: A list of generic PRET commands is given below: Generic file system operations with a PS/PJL/PCL specific implementation are:

Documented artifact:
┌───────────┬─────┬─────┬─────┬────────────────────────────────────────┐
│ Command   │ PS  │ PJL │ PCL │ Description                            │
├───────────┼─────┼─────┼─────┼────────────────────────────────────────┤
│ ls        │  ✓  │  ✓  │  ✓  │ List contents of remote directory.     │
│ get       │  ✓  │  ✓  │  ✓  │ Receive file: get                │
│ put       │  ✓  │  ✓  │  ✓  │ Send file: put             │
│ append    │  ✓  │  ✓  │     │ Append to file: append      │
│ delete    │  ✓  │  ✓  │  ✓  │ Delete remote file: delete       │
│ rename    │  ✓  │     │     │ Rename remote file: rename   │
│ find      │  ✓  │  ✓  │     │ Recursively list directory contents.   │
│ mirror    │  ✓  │  ✓  │     │ Mirror remote filesystem to local dir. │
│ cat       │  ✓  │  ✓  │  ✓  │ Output remote file to stdout.          │
│ edit      │  ✓  │  ✓  │  ✓  │ Edit remote files with vim.            │
│ touch     │  ✓  │  ✓  │     │ Update file timestamps: touch    │
│ mkdir     │  ✓  │  ✓  │     │ Create remote directory: mkdir   │
├───────────┼─────┼─────┼─────┼────────────────────────────────────────┤
│ cd        │  ✓  │  ✓  │     │

### analysis: Commands in PS mode

Not all commands are supported by every printer. Especially Brother and Kyocera devices use their own PostScript clones – Br-Script and KPDL – instead of licensing original ‘Adobe PostScript’. Such flavours of the PostScript language may not be 100% compatible, especially concerning security sensitive features like capturing print jobs. Access to the file system is supported by most printers, however usually limited to a certain, sandboxed directory.

Documented artifact:
id         Show device information.
version    Show PostScript interpreter version.
devices    Show available I/O devices.
uptime     Show system uptime (might be random).
date       Show printer's system date and time.
pagecount  Show printer's page counter.

lock       Set startjob and system parameters password.
unlock     Unset startjob and system parameters password.
restart    Restart PostScript interpreter.
reset      Reset PostScript settings to factory defaults.
disable    Disable printing functionality.
destroy    Cause physical damage to printer's NVRAM.
hang       Execute PostScript infinite loop.

overlay    Put overlay eps file on all hardcopies:  overlay 
cross      Put printer graffiti on all hardcopies:  cross  
replace    Replace string in documents to be printed:  replace  
capture    Capture further jobs to be printed on this device.
hold       Enable job retention.

set        Set key to value in topmost dictionary:  set 
known      List supported PostScript operators:  known 
search

### analysis: Commands in PJL mode

Some commands are supported exclusively by HP printers, because other vendors have only implemented a subset of the PJL standard. This is especially true for PML based commands like restartor reset. Enabling long-term job retention via the hold command seems to be possible for some Epson devices only. NVRAM access via the nvram command is a proprietary feature of Brother printers. Limited access to the file system is supported by various HP, OKI, Konica, Xerox, Epson and Ricoh devices.

Documented artifact:
id         Show device information.
status     Enable status messages.
version    Show firmware version or serial number (from 'info config').
pagecount  Manipulate printer's page counter:  pagecount 
printenv   Show printer environment variable:  printenv 
env        Show environment variables (alias for 'info variables').
set        Set printer environment variable:  set 

display    Set printer's display message:  display 
offline    Take printer offline and display message:  offline 
restart    Restart printer.
reset      Reset to factory defaults.
selftest   Perform various printer self-tests.
disable    Disable printing functionality.
destroy    Cause physical damage to printer's NVRAM.
flood      Flood user input, may reveal buffer overflows.

lock       Lock control panel settings and disk write access.
unlock     Unlock control panel settings and disk write access.
hold       Enable job retention.

nvram      NVRAM operations:  nvram 
  nvram dump [all]

### analysis: Commands in PCL mode

PCL is a very limited page description language without access to the file system. The get/put/ls commands therefore use a virtual file system based on PCL macros, implemented mostly for the hack value. This proof-of-concept shows that even a device which supports only minimalist languages like PCL can be used to store arbitrary files like copyright infringing material. Although such a file sharing service is not a security vulnerability per se, it might apply as ‘misuse of service’ depending on

Documented artifact:
selftest   Perform printer self-test.
info       Show information:  info 
  info fonts      - Show installed fonts.
  info macros     - Show installed macros.
  info patterns   - Show user-defined patterns.
  info symbols    - Show symbol sets.
  info extended   - Show extended fonts.

**Expected:** shows that even a device which supports only minimalist languages like PCL can be used to store arbitrary files like copyright infringing material.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `hardware/Thermal Receipt/htb/pret/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/hardware/Thermal%20Receipt/htb/pret/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

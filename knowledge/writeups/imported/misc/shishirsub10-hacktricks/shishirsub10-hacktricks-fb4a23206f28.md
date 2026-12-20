# macOS Universal binaries & Mach-O Format

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EAEA35C0A3C52B56`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-files-folders-and-binaries/universal-binaries-and-mach-o-format.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-files-folders-and-binaries/universal-binaries-and-mach-o-format.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Mac OS binaries usually are compiled as universal binaries. A universal binary can support multiple architectures in the same file. These binaries follows the Mach-O structure which is basically compased of: Header Load Commands Data

## Concept

Mac OS binaries usually are compiled as universal binaries. A universal binary can support multiple architectures in the same file. These binaries follows the Mach-O structure which is basically compased of: Header Load Commands Data

## Objective

Reproduce the documented solution for macOS Universal binaries & Mach-O Format and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Mach-O Header
- Mach-O File Types
- Mach-O Load commands
- LC\_SEGMENT/LC\_SEGMENT\_64

## Tools

strings, file

## Phases

### analysis: **Mach-O Header**

The header contains basic information about the file, such as magic bytes to identify it as a Mach-O file and information about the target architecture. You can find it in: mdfind loader.h | grep -i mach-o | grep -E "loader.h$"

```c
#define	MH_MAGIC	0xfeedface	/* the mach magic number */
#define MH_CIGAM	0xcefaedfe	/* NXSwapInt(MH_MAGIC) */
struct mach_header {
	uint32_t	magic;		/* mach magic number identifier */
	cpu_type_t	cputype;	/* cpu specifier (e.g. I386) */
	cpu_subtype_t	cpusubtype;	/* machine specifier */
	uint32_t	filetype;	/* type of file (usage and alignment for the file) */
	uint32_t	ncmds;		/* number of load commands */
	uint32_t	sizeofcmds;	/* the size of all the load commands */
	uint32_t	flags;		/* flags */
};

#define MH_MAGIC_64 0xfeedfacf /* the 64-bit mach magic number */
#define MH_CIGAM_64 0xcffaedfe /* NXSwapInt(MH_MAGIC_64) */
struct mach_header_64 {
	uint32_t	magic;		/* mach magic number identifier */
	int32_t		cputype;	/* cpu specifier */
	int32_t		cpusubtype;	/* machine specifier */
	uint32_t	filetype;	/* type of file */
	uint32_t	ncmds;		/* number of load commands */
	uint32_t	sizeofcmds;	/* the size of all the load commands */
	uint32_t	flags;		/* flags */
	uint32_t	reserved;	/* reserved */
};
```

### analysis: Mach-O File Types

There are different file types, you can find them defined in the source code for example here. The most important ones are: MH_OBJECT: Relocatable object file (intermediate products of compilation, not executables yet). MH_EXECUTE: Executable files. MH_FVMLIB: Fixed VM library file. MH_CORE: Code Dumps MH_PRELOAD: Preloaded executable file (no longer supported in XNU) MH_DYLIB: Dynamic Libraries MH_DYLINKER: Dynamic Linker MH_BUNDLE: "Plugin files". Generated using -bundle in gcc and explicitly

```bash
# Checking the mac header of a binary
otool -arch arm64e -hv /bin/ls
Mach header
      magic  cputype cpusubtype  caps    filetype ncmds sizeofcmds      flags
MH_MAGIC_64    ARM64          E USR00     EXECUTE    19       1728   NOUNDEFS DYLDLINK TWOLEVEL PIE
```

### analysis: **Mach-O Load commands**

The file's layout in memory is specified here, detailing the symbol table's location, the context of the main thread at execution start, and the required shared libraries. Instructions are provided to the dynamic loader (dyld) on the binary's loading process into memory. The uses the load\_command structure, defined in the mentioned loader.h: There are about 50 different types of load commands that the system handles differently. The most common ones are: LC_SEGMENT_64, LC_LOAD_DYLINKER, LC_MAIN

Documented artifact:
struct load_command {
        uint32_t cmd;           /* type of load command */
        uint32_t cmdsize;       /* total size of command in bytes */
};

### analysis: **LC\_SEGMENT/LC\_SEGMENT\_64**

{% hint style="success" %} Basically, this type of Load Command define how to load the \_\_TEXT (executable code) and \_\_DATA (data for the process) segments according to the offsets indicated in the Data section when the binary is executed. {% endhint %} These commands define segments that are mapped into the virtual memory space of a process when it is executed. There are different types of segments, such as the \_\_TEXT segment, which holds the executable code of a program, and the \_\_DATA

```c
struct section_64 { /* for 64-bit architectures */
	char		sectname[16];	/* name of this section */
	char		segname[16];	/* segment this section goes in */
	uint64_t	addr;		/* memory address of this section */
	uint64_t	size;		/* size in bytes of this section */
	uint32_t	offset;		/* file offset of this section */
	uint32_t	align;		/* section alignment (power of 2) */
	uint32_t	reloff;		/* file offset of relocation entries */
	uint32_t	nreloc;		/* number of relocation entries */
	uint32_t	flags;		/* flags (section type and attributes)*/
	uint32_t	reserved1;	/* reserved (for offset or index) */
	uint32_t	reserved2;	/* reserved (for count or sizeof) */
	uint32_t	reserved3;	/* reserved */
};
```

### analysis: **LC\_SEGMENT/LC\_SEGMENT\_64** (command 2)

{% hint style="success" %} Basically, this type of Load Command define how to load the \_\_TEXT (executable code) and \_\_DATA (data for the process) segments according to the offsets indicated in the Data section when the binary is executed. {% endhint %} These commands define segments that are mapped into the virtual memory space of a process when it is executed. There are different types of segments, such as the \_\_TEXT segment, which holds the executable code of a program, and the \_\_DATA

```bash
otool -lv /bin/ls
```

### analysis: **`LC_UNIXTHREAD/LC_MAIN`**

LC_MAIN contains the entrypoint in the entryoff attribute. At load time, dyld simply adds this value to the (in-memory) base of the binary, then jumps to this instruction to start execution of the binary’s code. LC_UNIXTHREAD contains the values the register must have when starting the main thread. This was already deprecated but dyld still uses it. It's possible to see the vlaues of the registers set by this with:

**Expected:** otool -l /usr/lib/dyld
[...]
Load command 13
        cmd LC_UNIXTHREAD
    cmdsize 288
     flavor ARM_THREAD_STATE64
      count ARM_THREAD_STATE64_COUNT
	    x0  0x0000000000000000 x1  0x0000000000000000 x2  0x0000000000000000
	    x3  0x0000000000000000 x4  0x0000000000000000 x5  0x0000000000000000
	    x6  0x0000000000000000 x7  0x0000000000000000 x8  0x0000000000000000
	    x9  0x0000000000000000 x10 0x0000000000000000 x11 0x0000000000000000
	    x12 0x0000000000000000 x13 0x0000000000000000 x14 0x0000000000000000
	    x15 0x0000000000000000 x16 0x0000000000000000 x17 0x0000000000000000
	    x18 0x0000000000000000 x19 0x0000000000000000 x20 0x0000000000000000
	    x21 0x0000000000000000 x22 0x0000000000000000 x23 0x0000000000000000
	    x24 0x0000000000000000 x25 0x0000000000000000 x26 0x0000000000000000
	    x27 0x0000000000000000 x28 0x0000000000000000  fp 0x0000000000000000
	     lr 0x0000000000000000 sp  0x0000000000000000  pc 0x0000000000004b70
	   cpsr 0x00000000

[...]

### analysis: **`LC_LOAD_DYLIB`**

This load command describes a dynamic library dependency which instructs the loader (dyld) to load and link said library. There is a LC_LOAD_DYLIB load command for each library that the Mach-O binary requires. This load command is a structure of type dylib_command (which contains a struct dylib, describing the actual dependent dynamic library): You could also get this info from the cli with: Some potential malware related libraries are: DiskArbitration: Monitoring USB drives AVFoundation: Captur

Documented artifact:
struct dylib_command {
        uint32_t        cmd;            /* LC_LOAD_{,WEAK_}DYLIB */
        uint32_t        cmdsize;        /* includes pathname string */
        struct dylib    dylib;          /* the library identification */ 
};

struct dylib {
    union lc_str  name;                 /* library's path name */
    uint32_t timestamp;                 /* library's build time stamp */
    uint32_t current_version;           /* library's current version number */
    uint32_t compatibility_version;     /* library's compatibility vers number*/
};

### analysis: **`LC_LOAD_DYLIB`** (command 2)

This load command describes a dynamic library dependency which instructs the loader (dyld) to load and link said library. There is a LC_LOAD_DYLIB load command for each library that the Mach-O binary requires. This load command is a structure of type dylib_command (which contains a struct dylib, describing the actual dependent dynamic library): You could also get this info from the cli with: Some potential malware related libraries are: DiskArbitration: Monitoring USB drives AVFoundation: Captur

```bash
otool -L /bin/ls
/bin/ls:
	/usr/lib/libutil.dylib (compatibility version 1.0.0, current version 1.0.0)
	/usr/lib/libncurses.5.4.dylib (compatibility version 5.4.0, current version 5.4.0)
	/usr/lib/libSystem.B.dylib (compatibility version 1.0.0, current version 1319.0.0)
```

### analysis: **Mach-O Data**

At the core of the file lies the data region, which is composed of several segments as defined in the load-commands region. A variety of data sections can be housed within each segment, with each section holding code or data specific to a type. {% hint style="success" %} The data is basically the part containing all the information that is loaded by the load commands LC\_SEGMENTS\_64 {% endhint %} This includes: Function table: Which holds information about the program functions. Symbol table: W

```bash
size -m /bin/ls
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-files-folders-and-binaries/universal-binaries-and-mach-o-format.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-files-folders-and-binaries/universal-binaries-and-mach-o-format.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Synopsis (!)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E743D7E5499BC32A`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: rev/CorpSyncAudit/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/rev/CorpSyncAudit/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

CorpSyncAudit 24th April 2026 Prepared By: connar Challenge Author(s): connar Difficulty: Hard

## Concept

CorpSyncAudit 24th April 2026 Prepared By: connar Challenge Author(s): connar Difficulty: Hard

## Objective

Reproduce the documented solution for Synopsis (!) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Familiarity with C/C++ code
- Basic reverse engineering with Ghidra or IDA
- Understanding of Windows internals (PE format, PEB, API resolution)
- Basic Python scripting
- Debugging with x64dbg

## Tools

python, strings, file, ghidra, x64dbg, frida

## Phases

### exploitation: Finding the String Decryptor

Our first useful clue comes from cross-reference counts. Sorting non-imported functions by xref count, one stands at the top of the list: FUN_1400016c0 with 83 cross-references. It is called almost everywhere. Let's decompile it: This is a simple XOR cipher. The function takes a destination string object, a pointer to an encrypted byte array in the binary's data section, and a length. It then XORs each byte with a 4-byte rolling key { 0x9F, 0x50, 0x66, 0x20 } and appends the result character by

```c
undefined8 * FUN_1400016c0(undefined8 *param_1, longlong param_2, longlong param_3)
{
  byte local_24[4];
  ulonglong local_20;

  local_24[0] = 0x9f;
  local_24[1] = 0x50;
  local_24[2] = 0x66;
  local_24[3] = 0x20;

  FUN_14001ad10(param_1);
  for (local_20 = 0; local_20 < param_3 - 1U; local_20 = local_20 + 1) {
    FUN_14001b1c0(param_1,
        local_24[(uint)local_20 & 3] ^ *(byte *)(local_20 + param_2));
  }
  return param_1;
}
```

### exploitation: Decrypting Strings via scripting

We can recover all strings by writing a quick Python script that finds every call to FUN_1400016c0, reads the data pointer and length argument, and decrypts the bytes at that address: Alternatively, in x64dbg, place a breakpoint on FUN_1400016c0 and log param_2 (the data pointer) and the resulting string object at return. Either way, once we decrypt the strings, the binary opens up like a book. Some notable recovered strings include: "explorer.exe" - a process name "logs\sync_%d_%02d%02d_%02d%02

```python
KEY = [0x9f, 0x50, 0x66, 0x20]

def decrypt(data: bytes) -> str:
    return ''.join(
        chr(b ^ KEY[i % 4]) for i, b in enumerate(data[:-1])
    )
```

**Expected:** return.

### exploitation: Phase 4 - Understanding the API Resolution Trick

With strings under control, we turn to the missing imports. There is a second heavily cross-referenced function: FUN_14000185f (40 xrefs), always called with two arguments that look like large 64-bit constants. Let's look at it: This is the classic PEB walking API resolution technique used by shellcode and evasive malware. The binary avoids putting sensitive function names in its import table. Instead, it hashes every export name from every loaded DLL and compares against pre-computed target has

```c
longlong FUN_14000185f(ulonglong param_1, uint param_2)
{
  // Walk PEB InMemoryOrderModuleList
  puVar6 = (undefined8 *)(*(longlong *)(*(longlong *)(GS_OFFSET + 0x60) + 0x18) + 0x20);
  local_10 = (undefined8 *)*puVar6;

  do {
    if (local_10 == puVar6) return 0;   // end of list

    // For each loaded DLL, walk its export table
    for (local_14 = 0; local_14 < NumberOfNames; local_14++) {
      char *name = DllBase + names[local_14];
      uVar10 = FUN_140001775(name, strlen(name));  // hash it

      if ((param_2 ^ param_1) == uVar10)           // compare to target
        return DllBase + funcs[ordinals[local_14]]; // return pointer
    }
    local_10 = (undefined8 *)*local_10;
  } while(true);
}
```

### exploitation: Phase 4 - Understanding the API Resolution Trick (command 2)

With strings under control, we turn to the missing imports. There is a second heavily cross-referenced function: FUN_14000185f (40 xrefs), always called with two arguments that look like large 64-bit constants. Let's look at it: This is the classic PEB walking API resolution technique used by shellcode and evasive malware. The binary avoids putting sensitive function names in its import table. Instead, it hashes every export name from every loaded DLL and compares against pre-computed target has

```c
// Ghidra: FUN_140001775 - rxm64_hash
local_10 = 0xcbf29ce484222325ULL;  // FNV offset basis
for each byte c in input:
    if 'a' > 33)) * 0xff51afd7ed558ccd) ...
```

### analysis: The Environmental Master Key

So where does masterKey come from? Tracing callers of FUN_14000185f leads us to FUN_140001a5a, which is always called first to produce a key structure. Let's decompile it: This is a multi-component environmental key - a fingerprint of the execution environment used directly into the generation of the decryption key. Each component is an anti-analysis measure in its own way: K_PROLOGUE - Software Breakpoint Detection The function reads its own first byte. On a clean system this is 0x55 (the stand

```c
// Ghidra: FUN_140001a5a - GenerateMultiKey()

// Component 1: read the first byte of ProcessAudit() itself
K_PROLOGUE = (uint)(*ProcessAudit_ptr);

// Component 2: try to open a file that doesn't exist, capture LastError
CreateFileA(fake_nonexistent_path, GENERIC_READ, 0, NULL, OPEN_EXISTING, 0, NULL);
ErrorKey = GetLastError();   // expects 0x2 (ERROR_FILE_NOT_FOUND)

// Component 3: read the IDT limit register
__asm__("sidt %0" : "=m"(idtr));
K_IDT = (uint)idtr.limit;

// Component 4: stall loops that accumulate a timing-dependent value
for (i = 0; i > 10;

// Final: XOR everything together
FinalMaster = K_IDT ^ K_T ^ stall_key ^ ErrorKey ^ K_PROLOGUE;
```

**Expected:** returns null pointers, and nothing works.

### analysis: Suspicious Log File

Now we look at what the app does with the log files we were given. There is a folder of .log files corresponding to past sync sessions. Most of them look like sync_20260412_192334.log. Let's compare two: A normal log file: Seven entries, all dated Monday, 01/01/2026, all 12:00:00 PM UTC. The regions are company-internal names: HEADQUARTERS, BRANCH_OFFICE_A, BRANCH_OFFICE_B, OFFSITE_BACKUP, LOCAL_TEST_NODE, DEV_SANDBOX. The suspicious log (sync_20260412_192364.log): This is over 100 entries with

**Expected:** --- START REPLICATION SESSION: LIVE_SYNC ---
[LIVE] NODE=AD-SRV-01 STATUS=ONLINE LATENCY=0.41ms USN=238960
Monday, 01/01/2026 12:00:00 PM UTC | Region=HEADQUARTERS
[LIVE] NODE=AD-SRV-02 STATUS=ONLINE LATENCY=0.47ms USN=623114
Monday, 01/01/2026 12:00:00 PM UTC | Region=BRANCH_OFFICE_A
...
--- END REPLICATION SESSION ---
...
--- START REPLICATION SESSION: 2026-04-14T13:03:18.887662 ---
[LIVE] NODE=AD-SRV-02 STATUS=ONLINE LATENCY=6.93ms USN=369902
Saturday, 16/11/1996 18:49:33 PM GMT | Region=NORTH_AMERICA
[LIVE] NODE=AD-SRV-03 STATUS=ONLINE LATENCY=1.4ms USN=527583
Tuesday, 01/02/2028 00:20:40 AM UTC  | Region=WORLD
[LIVE] NODE=AD-BK-01 STATUS=ONLINE LATENCY=13.13ms USN=168436
Monday, 01/11/2042 18:11:33 PM UTC   | Region=AFRICA_SOUTH
...

### analysis: Tracing the `ProcessAudit` Function

When the user clicks Browse and selects a log file, the handler calls ProcessAudit (Ghidra: the cluster around FUN_140003215). Let's trace its logic after decrypting the strings it uses: The 32 region_hashes[] are 64-bit constants hardcoded in the binary, but the region name strings that produce those hashes are not stored anywhere - only their fingerprints are. This matters because the region_bits XOR flags, which control how each timestamp field is decoded, are derived directly from the matche

```c
void ProcessAudit(const char* szPath) {
    ifstream file(szPath);
    string line;
    g_ExtractedPayload.clear();

    // Generate the environmental key first
    EnvironmentalKeys keys = GenerateMultiKey();

    // Split FinalMaster into 4 bytes for later XOR
    k[0] = (keys.FinalMaster >> 24) & 0xFF;
    k[1] = (keys.FinalMaster >> 16) & 0xFF;
    k[2] = (keys.FinalMaster >> 8)  & 0xFF;
    k[3] =  keys.FinalMaster        & 0xFF;

    while (getline(file, line)) {
        // Look for "Region=" in each line
        size_t regPos = line.find("Region=");
        if (regPos != string::npos) {
            string region = line.substr(regPos + 7);

            // Hash the region string
            uint64_t currentHash = rxm64_hash(region.c_str(), region.length());

            // Check against 32 hardcoded hashes
            int matchedIndex = -1;
            for (int i = 0; i  decode this line into 4 shellcode bytes
                TimeFields tf = {0};
                // parse the timestamp from the line...
                // map matchedIndex (0-31) to 5 region_bits
                for (int j = 0; j < 5; j++)
                    tf.region_bits[4 - j] = (matchedIndex & (1 << j)) ? '1' : '0';

                uint8_t chunk[4];
                decode_time_to_bytes(&tf, chunk);

                for (int i = 0; i < 4; i++)
                    g_ExtractedPayload.push_back(chunk[i] ^ k[i]);

                continue;  // skip the normal node-count path
            }
        }

        // Normal path: count [LIVE] entries
        if (line.find("[LIVE]") != string::npos) totalNodes++;
    }

    // If payload was built, execute it
    if (!g_ExtractedPayload.empty()) {
        EnableMemoryProtection();
        InjectToRemoteProcess("explorer.exe", g_ExtractedPayload, keys.FinalMaster);
    }
}
```

### analysis: Tracing the `ProcessAudit` Function (command 2)

When the user clicks Browse and selects a log file, the handler calls ProcessAudit (Ghidra: the cluster around FUN_140003215). Let's trace its logic after decrypting the strings it uses: The 32 region_hashes[] are 64-bit constants hardcoded in the binary, but the region name strings that produce those hashes are not stored anywhere - only their fingerprints are. This matters because the region_bits XOR flags, which control how each timestamp field is decoded, are derived directly from the matche

```python
def rxm64_hash(data: bytes) -> int:
    h = 0xcbf29ce484222325
    prime = 0x100000001b3
    MOD = 2**64
    for b in data:
        c = b - 32 if ord('a') > 13) | (h > 33
    h = h * 0xff51afd7ed558ccd % MOD
    h ^= h >> 33
    h = h * 0xc4ceb9fe1a85ec53 % MOD
    h ^= h >> 33
    return h

candidates = [
    "WORLD", "NORTH_AMERICA", "SOUTH_AMERICA", "LATIN_AMERICA",
    "EUROPE", "EU_EASTERN", "EU_WESTERN", "AFRICA", "AFRICA_SOUTH",
    "AFRICA_EAST", "AFRICA_NORTH", "SUB_SAHARAN_AFRICA",
    "ASIA", "ASIA_PACIFIC", "MIDDLE_EAST", "OCEANIA",
    "RUSSIA", "HEADQUARTERS", "BRANCH_OFFICE_A", "BRANCH_OFFICE_B",
    "DEV_SANDBOX", "OFFSITE_BACKUP", "LOCAL_TEST_NODE",
    # ... etc.
]

for name in candidates:
    h = rxm64_hash(name.encode())
    if h in known_region_hashes:
        print(f"  index {known_region_hashes.index(h)}: {name}")
```

### exploitation: How a Timestamp Becomes Shellcode

Every matching log line produces exactly 4 bytes of shellcode. The encoding is that each timestamp field (year, month, day, hour, minute, second, weekday) contributes bits to a 32-bit packed integer, and the region index (0-31) controls which fields are XOR-obfuscated. Let's trace through an example. Take this line from the suspicious log: 1. Identify the region index. We look up NORTH_AMERICA in our hash table. Suppose it maps to index 0 (binary 00000). The 5 region_bits are all '0', meaning no

Documented artifact:
Saturday, 16/11/1996 18:49:33 PM GMT | Region=NORTH_AMERICA

**Expected:** output bytes is XOR'd with 6: 6.

### exploitation: How a Timestamp Becomes Shellcode (command 2)

Every matching log line produces exactly 4 bytes of shellcode. The encoding is that each timestamp field (year, month, day, hour, minute, second, weekday) contributes bits to a 32-bit packed integer, and the region index (0-31) controls which fields are XOR-obfuscated. Let's trace through an example. Take this line from the suspicious log: 1. Identify the region index. We look up NORTH_AMERICA in our hash table. Suppose it maps to index 0 (binary 00000). The 5 region_bits are all '0', meaning no

Documented artifact:
H=18, M=49, S=33
b = (H + M - S) / 2 = (18 + 49 - 33) / 2 = 17
a = H - b = 18 - 17 = 1
c = M - b = 49 - 17 = 32
-> raw_h=1, raw_m=17, raw_s=32

**Expected:** output bytes is XOR'd with 6: 6.

### exploitation: How a Timestamp Becomes Shellcode (command 3)

Every matching log line produces exactly 4 bytes of shellcode. The encoding is that each timestamp field (year, month, day, hour, minute, second, weekday) contributes bits to a 32-bit packed integer, and the region index (0-31) controls which fields are XOR-obfuscated. Let's trace through an example. Take this line from the suspicious log: 1. Identify the region index. We look up NORTH_AMERICA in our hash table. Suppose it maps to index 0 (binary 00000). The 5 region_bits are all '0', meaning no

```c
uint32_t n = (raw_h   hour
           | (raw_m   minute
           | (raw_s   second
           | (raw_d   day
           | (raw_mo  month
           | (raw_y  -  0);   // 6 bits -> year - 1990
```

**Expected:** output bytes is XOR'd with 6: 6.

### exploitation: Anti-Debug Wall Before Injection

Once the payload buffer is assembled, before any injection happens, ProcessAudit calls EnableMemoryProtection - FUN_140001f3e: This creates a Job Object and assigns the current process to it with a very tight memory limit - just enough for native execution, but not enough to accommodate the extra memory a debugger allocates in the target process. If a debugger is present, the memory limit is exceeded and the OS terminates the process before CreateRemoteThread can fire. This technique was shown @

```c
// Ghidra: FUN_140001f3e - EnableMemoryProtection()
hJob = CreateJobObjectA(NULL, NULL);
AssignProcessToJobObject(hJob, GetCurrentProcess());

// Set process memory limit to current working set + 8 KB
limits.ProcessMemoryLimit = WorkingSetSize + 0x2000;
limits.LimitFlags = JOB_OBJECT_LIMIT_PROCESS_MEMORY;
SetInformationJobObject(hJob, JobObjectExtendedLimitInformation, &limits, sizeof(limits));
```

**Expected:** shown @secret.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `rev/CorpSyncAudit/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/rev/CorpSyncAudit/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

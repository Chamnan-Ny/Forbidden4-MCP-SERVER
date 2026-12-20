---
id: challenge-windows-internals-7080aa
name: Windows Internals
description: Operating systems have a lot more technology and architecture behind them than we may see at first. In this room, we will be observing the Windows operating systems and common internal components. Learning Objectives Understand and interact with Windows processes and their underlying technologies. Learn about core file formats and how they are used. Interact with Windows internals and understand how the Windows kernel operates. With Windows machines making up a majority of corporate infrastructure, red teams need to understand Windows internals and how they can be (ab)used. The red team can (a
category: misc
triggers: [windows internals, ai_prompt_injection, unknown, windows, internals]
tools: [strings, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-2509d601b982
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Windows Internals

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-2509d601b982.json` (`TECH-426668368F0F286B`)
**Source validation:** `imported`

## When to use

- Windows Internals
- ai_prompt_injection
- Unknown

## Steps

### 1. Dynamic Link Libraries

The Microsoft docs describe a DLL as "a library that contains code and data that can be used by more than one program at the same time." DLLs are used as one of the core functionalities behind application execution in Windows. From the Windows documentation, "The use of DLLs helps promote modularization of code, code reuse, efficient memory usage, and reduced disk space. So, the operating system and the programs load faster, run faster, and take less disk space on the computer." When a DLL is lo

```bash
#include "stdafx.h"
#define EXPORTING_DLL
#include "sampleDLL.h"
BOOL APIENTRY DllMain( HANDLE hModule, DWORD ul_reason_for_call, LPVOID lpReserved
)
{
    return TRUE;
}

void HelloWorld()
{
    MessageBox( NULL, TEXT("Hello World"), TEXT("In a DLL"), MB_OK);
}
```

### 2. Dynamic Link Libraries (command 2)

The Microsoft docs describe a DLL as "a library that contains code and data that can be used by more than one program at the same time." DLLs are used as one of the core functionalities behind application execution in Windows. From the Windows documentation, "The use of DLLs helps promote modularization of code, code reuse, efficient memory usage, and reduced disk space. So, the operating system and the programs load faster, run faster, and take less disk space on the computer." When a DLL is lo Documented artifact: #ifndef INDLL_H #define INDLL_H #ifdef EXPORTING_DLL extern __declspec(dllexport) void HelloWorld(); #else extern __declspec(dllimport) void HelloWorld(); #endif #endif

### 3. Dynamic Link Libraries (command 3)

The Microsoft docs describe a DLL as "a library that contains code and data that can be used by more than one program at the same time." DLLs are used as one of the core functionalities behind application execution in Windows. From the Windows documentation, "The use of DLLs helps promote modularization of code, code reuse, efficient memory usage, and reduced disk space. So, the operating system and the programs load faster, run faster, and take less disk space on the computer." When a DLL is lo

```bash
#include "stdafx.h"
#include "sampleDLL.h"
int APIENTRY WinMain(HINSTANCE hInstance, HINSTANCE hPrevInstance, LPSTR lpCmdLine, int nCmdShow)
{
    HelloWorld();
    return 0;
}
```

### 4. Interacting with Windows Internals

Interacting with Windows internals may seem daunting, but it has been dramatically simplified. The most accessible and researched option to interact with Windows Internals is to interface through Windows API calls. The Windows API provides native functionality to interact with the Windows operating system. The API contains the Win32 API and, less commonly, the Win64 API. We will only provide a brief overview of using a few specific API calls relevant to Windows internals in this room. Check out Documented artifact: HANDLE hProcess = OpenProcess( PROCESS_ALL_ACCESS, // Defines access rights FALSE, // Target handle will not be inhereted DWORD(atoi(argv[1])) // Local process supplied by command-line arguments );

### 5. Interacting with Windows Internals (command 2)

Interacting with Windows internals may seem daunting, but it has been dramatically simplified. The most accessible and researched option to interact with Windows Internals is to interface through Windows API calls. The Windows API provides native functionality to interact with the Windows operating system. The API contains the Win32 API and, less commonly, the Win64 API. We will only provide a brief overview of using a few specific API calls relevant to Windows internals in this room. Check out Documented artifact: remoteBuffer = VirtualAllocEx( hProcess, // Opened target process NULL, sizeof payload, // Region size of memory allocation (MEM_RESERVE | MEM_COMMIT), // Reserves and commits pages PAGE_EXECUTE_READWRITE // Enables execution and read/write access to the commited pages );

### 6. Interacting with Windows Internals (command 3)

Interacting with Windows internals may seem daunting, but it has been dramatically simplified. The most accessible and researched option to interact with Windows Internals is to interface through Windows API calls. The Windows API provides native functionality to interact with the Windows operating system. The API contains the Win32 API and, less commonly, the Win64 API. We will only provide a brief overview of using a few specific API calls relevant to Windows internals in this room. Check out Documented artifact: WriteProcessMemory( hProcess, // Opened target process remoteBuffer, // Allocated memory region payload, // Data to write sizeof payload, // byte size of data NULL );

## Placeholders to review

`EXPORTING_DLL`, `BOOL`, `APIENTRY`, `HANDLE`, `DWORD`, `LPVOID`, `TRUE`, `NULL`, `TEXT`, `DLL`, `MB_OK`, `HINSTANCE`, `LPSTR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

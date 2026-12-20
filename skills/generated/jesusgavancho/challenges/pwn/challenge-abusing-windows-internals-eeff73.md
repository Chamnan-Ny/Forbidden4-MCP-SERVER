---
id: challenge-abusing-windows-internals-eeff73
name: Abusing Windows Internals
description: Windows internals are core to how the Windows operating system functions; this provides adversaries with a lucrative target for nefarious use. Windows internals can be used to hide and execute code, evade detections, and chain with other techniques or exploits. The term Windows internals can encapsulate any component found on the back-end of the Windows operating system. This can include processes, file formats, COM (Component Object Model), task scheduling, I/O System, etc. This room will focus on abusing and exploiting processes and their components, DLLs (Dynamic Link Libraries), and the PE
category: pwn
triggers: [abusing windows internals, shellcode, unknown, abusing, windows, internals]
tools: [strings, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-1363579105ad
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Abusing Windows Internals

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-1363579105ad.json` (`TECH-7090D28E2005028D`)
**Source validation:** `imported`

## When to use

- Abusing Windows Internals
- shellcode
- Unknown

## Steps

### 1. Abusing Processes

Applications running on your operating system can contain one or more processes. Processes maintain and represent a program that’s being executed. Processes have a lot of other sub-components and directly interact with memory or virtual memory, making them a perfect candidate to target. The table below describes each critical component of processes and their purpose. Process Component Purpose Private Virtual Address Space Virtual memory addresses the process is allocated. Executable Program Defi Documented artifact: processHandle = OpenProcess( PROCESS_ALL_ACCESS, // Defines access rights FALSE, // Target handle will not be inhereted DWORD(atoi(argv[1])) // Local process supplied by command-line arguments );

### 2. Abusing Processes (command 2)

Applications running on your operating system can contain one or more processes. Processes maintain and represent a program that’s being executed. Processes have a lot of other sub-components and directly interact with memory or virtual memory, making them a perfect candidate to target. The table below describes each critical component of processes and their purpose. Process Component Purpose Private Virtual Address Space Virtual memory addresses the process is allocated. Executable Program Defi Documented artifact: remoteBuffer = VirtualAllocEx( processHandle, // Opened target process NULL, sizeof shellcode, // Region size of memory allocation (MEM_RESERVE | MEM_COMMIT), // Reserves and commits pages PAGE_EXECUTE_READWRITE // Enables execution and read/write access to the commited pages );

### 3. Abusing Processes (command 3)

Applications running on your operating system can contain one or more processes. Processes maintain and represent a program that’s being executed. Processes have a lot of other sub-components and directly interact with memory or virtual memory, making them a perfect candidate to target. The table below describes each critical component of processes and their purpose. Process Component Purpose Private Virtual Address Space Virtual memory addresses the process is allocated. Executable Program Defi Documented artifact: WriteProcessMemory( processHandle, // Opened target process remoteBuffer, // Allocated memory region shellcode, // Data to write sizeof shellcode, // byte size of data NULL );

### 4. Expanding Process Abuse

In the previous task, we discussed how we can use shellcode injection to inject malicious code into a legitimate process. In this task we will cover process hollowing. Similar to shellcode injection, this technique offers the ability to inject an entire malicious file into a process. This is accomplished by “hollowing” or un-mapping the process and injecting specific PE (Portable Executable) data and sections into the process. At a high-level process hollowing can be broken up into six steps: Cr Documented artifact: LPSTARTUPINFOA target_si = new STARTUPINFOA(); // Defines station, desktop, handles, and appearance of a process LPPROCESS_INFORMATION target_pi = new PROCESS_INFORMATION(); // Information about the process and primary thread CONTEXT c; // Context structure pointer if (CreateProcessA( (LPSTR)"C:\\\\Windows\\\\System32\\\\svchost.exe", // Name of module to execute NULL, NULL, NULL, TRUE, // Handles are inherited from the calling process CREATE_SUSPENDED, // New process is su

### 5. Expanding Process Abuse (command 2)

In the previous task, we discussed how we can use shellcode injection to inject malicious code into a legitimate process. In this task we will cover process hollowing. Similar to shellcode injection, this technique offers the ability to inject an entire malicious file into a process. This is accomplished by “hollowing” or un-mapping the process and injecting specific PE (Portable Executable) data and sections into the process. At a high-level process hollowing can be broken up into six steps: Cr Documented artifact: HANDLE hMaliciousCode = CreateFileA( (LPCSTR)"C:\\\\Users\\\\tryhackme\\\\malware.exe", // Name of image to obtain GENERIC_READ, // Read-only access FILE_SHARE_READ, // Read-only share mode NULL, OPEN_EXISTING, // Instructed to open a file or device if it exists NULL, NULL );

### 6. Expanding Process Abuse (command 3)

In the previous task, we discussed how we can use shellcode injection to inject malicious code into a legitimate process. In this task we will cover process hollowing. Similar to shellcode injection, this technique offers the ability to inject an entire malicious file into a process. This is accomplished by “hollowing” or un-mapping the process and injecting specific PE (Portable Executable) data and sections into the process. At a high-level process hollowing can be broken up into six steps: Cr Documented artifact: DWORD maliciousFileSize = GetFileSize( hMaliciousCode, // Handle of malicious image 0 // Returns no error ); PVOID pMaliciousImage = VirtualAlloc( NULL, maliciousFileSize, // File size of malicious image 0x3000, // Reserves and commits pages (MEM_RESERVE | MEM_COMMIT) 0x04 // Enables read/write access (PAGE_READWRITE) );

### 7. Abusing Process Components

At a high-level thread (execution) hijacking can be broken up into eleven steps: Locate and open a target process to control. Allocate memory region for malicious code. Write malicious code to allocated memory. Identify the thread ID of the target thread to hijack. Open the target thread. Suspend the target thread. Obtain the thread context. Update the instruction pointer to the malicious code. Rewrite the target thread context. Resume the hijacked thread. We will break down a basic thread hijac Documented artifact: HANDLE hProcess = OpenProcess( PROCESS_ALL_ACCESS, // Requests all possible access rights FALSE, // Child processes do not inheret parent process handle processId // Stored process ID ); PVOIF remoteBuffer = VirtualAllocEx( hProcess, // Opened target process NULL, sizeof shellcode, // Region size of memory allocation (MEM_RESERVE | MEM_COMMIT), // Reserves and commits pages PAGE_EXECUTE_READWRITE // Enables execution and read/write access to the commited pages ); WriteProce

**Expected:** SuspendThread(hThread); ... ResumeThread( hThread // Handle for the thread );

### 8. Abusing Process Components (command 2)

At a high-level thread (execution) hijacking can be broken up into eleven steps: Locate and open a target process to control. Allocate memory region for malicious code. Write malicious code to allocated memory. Identify the thread ID of the target thread to hijack. Open the target thread. Suspend the target thread. Obtain the thread context. Update the instruction pointer to the malicious code. Rewrite the target thread context. Resume the hijacked thread. We will break down a basic thread hijac Documented artifact: THREADENTRY32 threadEntry; HANDLE hSnapshot = CreateToolhelp32Snapshot( // Snapshot the specificed process TH32CS_SNAPTHREAD, // Include all processes residing on the system 0 // Indicates the current process ); Thread32First( // Obtains the first thread in the snapshot hSnapshot, // Handle of the snapshot &threadEntry // Pointer to the THREADENTRY32 structure ); while (Thread32Next( // Obtains the next thread in the snapshot snapshot, // Handle of the snapshot &threadEntry

**Expected:** SuspendThread(hThread); ... ResumeThread( hThread // Handle for the thread );

### 9. Abusing Process Components (command 3)

At a high-level thread (execution) hijacking can be broken up into eleven steps: Locate and open a target process to control. Allocate memory region for malicious code. Write malicious code to allocated memory. Identify the thread ID of the target thread to hijack. Open the target thread. Suspend the target thread. Obtain the thread context. Update the instruction pointer to the malicious code. Rewrite the target thread context. Resume the hijacked thread. We will break down a basic thread hijac Documented artifact: if (threadEntry.th32OwnerProcessID == processID) // Verifies both parent process ID's match { HANDLE hThread = OpenThread( THREAD_ALL_ACCESS, // Requests all possible access rights FALSE, // Child threads do not inheret parent thread handle threadEntry.th32ThreadID // Reads the thread ID from the THREADENTRY32 structure pointer ); break; }

**Expected:** SuspendThread(hThread); ... ResumeThread( hThread // Handle for the thread );

### 10. Abusing DLLs

At a high-level DLL injection can be broken up into six steps: Locate a target process to inject. Open the target process. Allocate memory region for malicious DLL. Write the malicious DLL to allocated memory. Load and execute the malicious DLL. We will break down a basic DLL injector to identify each of the steps and explain in more depth below. At step one of DLL injection, we must locate a target thread. A thread can be located from a process using a trio of Windows API calls: CreateToolhelp3 Documented artifact: DWORD getProcessId(const char *processName) { HANDLE hSnapshot = CreateToolhelp32Snapshot( // Snapshot the specificed process TH32CS_SNAPPROCESS, // Include all processes residing on the system 0 // Indicates the current process ); if (hSnapshot) { PROCESSENTRY32 entry; // Adds a pointer to the PROCESSENTRY32 structure entry.dwSize = sizeof(PROCESSENTRY32); // Obtains the byte size of the structure if (Process32First( // Obtains the first process in the snapshot hSnapshot, 

### 11. Abusing DLLs (command 2)

At a high-level DLL injection can be broken up into six steps: Locate a target process to inject. Open the target process. Allocate memory region for malicious DLL. Write the malicious DLL to allocated memory. Load and execute the malicious DLL. We will break down a basic DLL injector to identify each of the steps and explain in more depth below. At step one of DLL injection, we must locate a target thread. A thread can be located from a process using a trio of Windows API calls: CreateToolhelp3 Documented artifact: HANDLE hProcess = OpenProcess( PROCESS_ALL_ACCESS, // Requests all possible access rights FALSE, // Child processes do not inheret parent process handle processId // Stored process ID );

### 12. Abusing DLLs (command 3)

At a high-level DLL injection can be broken up into six steps: Locate a target process to inject. Open the target process. Allocate memory region for malicious DLL. Write the malicious DLL to allocated memory. Load and execute the malicious DLL. We will break down a basic DLL injector to identify each of the steps and explain in more depth below. At step one of DLL injection, we must locate a target thread. A thread can be located from a process using a trio of Windows API calls: CreateToolhelp3 Documented artifact: LPVOID dllAllocatedMemory = VirtualAllocEx( hProcess, // Handle for the target process NULL, strlen(dllLibFullPath), // Size of the DLL path MEM_RESERVE | MEM_COMMIT, // Reserves and commits pages PAGE_EXECUTE_READWRITE // Enables execution and read/write access to the commited pages );

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

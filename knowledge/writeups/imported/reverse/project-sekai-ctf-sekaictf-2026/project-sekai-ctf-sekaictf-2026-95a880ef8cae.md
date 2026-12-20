# eac cheat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-20204595B487362F`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: reverse/Chibile/solution/cheat/eac_cheat.c
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/Chibile/solution/cheat/eac_cheat.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

eac_cheat.c - Kernel driver for Chibile GUI-solve.
 *
 * Provides cross-process memory access via MmCopyVirtualMemory, bypassing the
 * AC driver's Ob callback (which strips VM_READ/WRITE from user-mode handles).
 *
 * IOCTLs:
 *   SET_PID    - target a game process (lookup PEPROCESS)
 *   TEST_READ  - read MZ header from game base (smoke test)
 *   READ_MEM   - read arbitrary bytes from target
 *   WRITE_MEM  - write arbitrary bytes to target
 *   SCAN_MAT   - kernel-side heap scan for phase-1 material JSON
 *
 * Build: see build_cheat.bat (requires WDK on the VM).

## Concept

eac_cheat.c - Kernel driver for Chibile GUI-solve.
 *
 * Provides cross-process memory access via MmCopyVirtualMemory, bypassing the
 * AC driver's Ob callback (which strips VM_READ/WRITE from user-mode handles).
 *
 * IOCTLs:
 *   SET_PID    - target a game process (lookup PEPROCESS)
 *   TEST_READ  - read MZ header from game base (smoke test)
 *   READ_MEM   - read arbitrary bytes from target
 *   WRITE_MEM  - write arbitrary bytes to target
 *   SCAN_MAT   - kernel-side heap scan for phase-1 material JSON
 *
 * Build: see build_cheat.bat (requires WDK on the VM).

## Objective

Use the documented eac cheat script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- eac cheat
- reverse_engineering

## Phases

### analysis: Review the documented script

eac_cheat.c - Kernel driver for Chibile GUI-solve.
 *
 * Provides cross-process memory access via MmCopyVirtualMemory, bypassing the
 * AC driver's Ob callback (which strips VM_READ/WRITE from user-mode handles).
 *
 * IOCTLs:
 *   SET_PID    - target a game process (lookup PEPROCESS)
 *   TEST_READ  - read MZ header from game base (smoke test)
 *   READ_MEM   - read arbitrary bytes from target
 *   WRITE_MEM  - write arbitrary bytes to target
 *   SCAN_MAT   - kernel-side heap scan for phase-1 material JSON
 *
 * Build: see build_cheat.bat (requires WDK on the VM).

**Expected:** The script's inputs and assumptions match the target.

### exploitation: eac cheat

Run the documented eac cheat script with challenge-specific values.

```c
/* eac_cheat.c - Kernel driver for Chibile GUI-solve.
 *
 * Provides cross-process memory access via MmCopyVirtualMemory, bypassing the
 * AC driver's Ob callback (which strips VM_READ/WRITE from user-mode handles).
 *
 * IOCTLs:
 *   SET_PID    - target a game process (lookup PEPROCESS)
 *   TEST_READ  - read MZ header from game base (smoke test)
 *   READ_MEM   - read arbitrary bytes from target
 *   WRITE_MEM  - write arbitrary bytes to target
 *   SCAN_MAT   - kernel-side heap scan for phase-1 material JSON
 *
 * Build: see build_cheat.bat (requires WDK on the VM).
 */
#include 
#include 

/* Kernel float support (no CRT in /kernel mode). */
int _fltused = 0;

/* Undocumented/semi-documented exports from ntoskrnl.exe. */
NTKERNELAPI NTSTATUS MmCopyVirtualMemory(
    PEPROCESS  SourceProcess,
    PVOID      SourceAddress,
    PEPROCESS  TargetProcess,
    PVOID      TargetAddress,
    SIZE_T     BufferSize,
    KPROCESSOR_MODE PreviousMode,
    PSIZE_T    ReturnSize);
NTKERNELAPI PVOID PsGetProcessSectionBaseAddress(PEPROCESS Process);
NTKERNELAPI VOID KeStackAttachProcess(PEPROCESS Process, PRKAPC_STATE ApcState);
NTKERNELAPI VOID KeUnstackDetachProcess(PRKAPC_STATE ApcState);

/* IOCTL codes (must match cheat_ioctl.h). */
#define CHEAT_IOCTL_BASE       0xC00
#define CHEAT_IOCTL_SET_PID    CTL_CODE(FILE_DEVICE_UNKNOWN, CHEAT_IOCTL_BASE,   METHOD_BUFFERED, FILE_ANY_ACCESS)
#define CHEAT_IOCTL_TEST_READ  CTL_CODE(FILE_DEVICE_UNKNOWN, CHEAT_IOCTL_BASE+1, METHOD_BUFFERED, FILE_ANY_ACCESS)
#define CHEAT_IOCTL_READ_MEM   CTL_CODE(FILE_DEVICE_UNKNOWN, CHEAT_IOCTL_BASE+2, METHOD_BUFFERED, FILE_ANY_ACCESS)
#define CHEAT_IOCTL_WRITE_MEM  CTL_CODE(FILE_DEVICE_UNKNOWN, CHEAT_IOCTL_BASE+3, METHOD_BUFFERED, FILE_ANY_ACCESS)
#define CHEAT_IOCTL_SCAN_MAT   CTL_CODE(FILE_DEVICE_UNKNOWN, CHEAT_IOCTL_BASE+4, METHOD_BUFFERED, FILE_ANY_ACCESS)
#define CHEAT_IOCTL_SCAN_TIMER CTL_CODE(FILE_DEVICE_UNKNOWN, CHEAT_IOCTL_BASE+5, METHOD_BUFFERED, FILE_ANY_ACCESS)

#define CHEAT_MAX_RW (64 * 1024)

#pragma pack(push, 1)
typedef struct { ULONG Pid; }      CPID_IN;
typedef struct { ULONG64 Base; }   CPID_OUT;
typedef struct { USHORT Magic;
                 ULONG64 Base; }   CTEST_OUT;
typedef struct { ULONG64 Address;
                 ULONG   Size; }   CRW_IN;
typedef struct { char c_um[25]; char lh_um[65];
                 char c_km[25]; char lh_km[65];
                 ULONG Found; }    CMAT_OUT;
typedef struct { ULONG64 DeadlineAddr;
                 double  Deadline;
                 float   Timer;
                 float   MaxTime;
                 ULONG   Found; }  CTIMER_OUT;
#pragma pack(pop)

static PDEVICE_OBJECT g_dev;
static UNICODE_STRING g_devname = RTL_CONSTANT_STRING(L"\\Device\\EacCheat");
static UNICODE_STRING g_symlink = RTL_CONSTANT_STRING(L"\\DosDevices\\EacCheat");
static PEPROCESS g_target;
static ULONG     g_pid;
static PVOID     g_base;

/* ------------------------------------------------------------------ */
static NTSTATUS KReadMem(PVOID src, PVOID dst, SIZE_T size) {
    SIZE_T out = 0;
    if (!g_target) return STATUS_INVALID_PARAMETER;
    return MmCopyVirtualMemory(g_target, src, PsGetCurrentProcess(),
                               dst, size, KernelMode, &out);
}

static NTSTATUS KWriteMem(PVOID dst, PVOID src, SIZE_T size) {
    SIZE_T out = 0;
    if (!g_target) return STATUS_INVALID_PARAMETER;
    return MmCopyVirtualMemory(PsGetCurrentProcess(), src, g_target,
                               dst, size, KernelMode, &out);
}

/* ------------------------------------------------------------------ */
/* SCAN_MAT: walk committed RW pages looking for "c_um":"            */
/* ------------------------------------------------------------------ */
static const char MAT_SIG[] = "\"c_um\":\"";
#define MAT_SIG_LEN 8

static int HexVal(char c) {
    if (c >= '0' && c = 'a' && c = 'A' && c ".
 * pos points to the opening quote of the key.  Returns the number of
 * hex chars written to out (max out_max), or 0 on parse failure. */
static int ExtractHexField(const char *buf, SIZE_T buflen, const char *key,
                           char *out, int out_max) {
    SIZE_T kl = 0, i;
    const char *p;
    int n;
    while (key[kl]) kl++;
    for (i = 0; i + kl + 4  64) ? i - 64 : 0;
                        SIZE_T end   = i + 512;
                        const char *blk;
                        SIZE_T blen;
                        if (end > len) end = len;
                        blk = p + start;
                        blen = end - start;
                        if (ExtractHexField(blk, blen, "c_um",  mat->c_um,  24) == 24 &&
                            ExtractHexField(blk, blen, "lh_um", mat->lh_um, 64) == 64 &&
                            ExtractHexField(blk, blen, "c_km",  mat->c_km,  24) == 24 &&
                            ExtractHexField(blk, blen, "lh_km", mat->lh_km, 64) == 64) {
                            mat->Found = 1;
                            goto done;
                        }
                    }
                }
            } __except(EXCEPTION_EXECUTE_HANDLER) {
                /* page became invalid mid-scan, skip */
            }
        }
        addr = (PVOID)((ULONG_PTR)mbi.BaseAddress + mbi.RegionSize);
    }
done:
    KeUnstackDetachProcess(&apc);
    return STATUS_SUCCESS;
}

/* ------------------------------------------------------------------ */
/* SCAN_TIMER: find level_deadline on the stack.                      */
/* Pattern: [float level_timer][float level_max_time][double deadline] */
/* level_max_time is one of the LEVEL_TIMES constants.                */
/* ------------------------------------------------------------------ */
static const float LEVEL_TIMES[] = {
    10.0f, 5.0f, 3.0f, 2.0f, 1.0f, 0.7f, 0.5f, 0.3f, 0.2f, 0.1f
};
#define N_LEVEL_TIMES (sizeof(LEVEL_TIMES)/sizeof(LEVEL_TIMES[0]))

static int IsLevelTime(float v) {
    ULONG i;
    for (i = 0; i  len) continue;
                    dl = *(const double *)(p + off);
                    if (dl  1.0e8) continue;
                    tmr = *(const float *)(p + off - 8);
                    if (tmr  200.0f) continue;
                    tout->DeadlineAddr = (ULONG64)(p + off);
                    tout->Deadline     = dl;
                    tout->Timer        = tmr;
                    tout->MaxTime      = max_t;
                    tout->Found        = 1;
                    goto timer_done;
                }
            } __except(EXCEPTION_EXECUTE_HANDLER) {
                /* skip */
            }
        }
        addr = (PVOID)((ULONG_PTR)mbi.BaseAddress + mbi.RegionSize);
    }
timer_done:
    KeUnstackDetachProcess(&apc);
    return STATUS_SUCCESS;
}

/* ------------------------------------------------------------------ */
static NTSTATUS CheatDispatch(PDEVICE_OBJECT DevObj, PIRP Irp) {
    PIO_STACK_LOCATION sl = IoGetCurrentIrpStackLocation(Irp);
    PVOID buf   = Irp->AssociatedIrp.SystemBuffer;
    ULONG inLen  = sl->Parameters.DeviceIoControl.InputBufferLength;
    ULONG outLen = sl->Parameters.DeviceIoControl.OutputBufferLength;
    NTSTATUS status = STATUS_INVALID_DEVICE_REQUEST;
    ULONG info = 0;

    UNREFERENCED_PARAMETER(DevObj);

    switch (sl->Parameters.DeviceIoControl.IoControlCode) {

    case CHEAT_IOCTL_SET_PID: {
        CPID_IN *in;
        CPID_OUT *out;
        if (inLen Pid;
        status = PsLookupProcessByProcessId((HANDLE)(ULONG_PTR)g_pid, &g_target);
        if (!NT_SUCCESS(status)) { g_target = NULL; g_pid = 0; break; }
        g_base = PsGetProcessSectionBaseAddress(g_target);
        out = (CPID_OUT *)buf;
        out->Base = (ULONG64)g_base;
        info = sizeof(CPID_OUT);
        break;
    }

    case CHEAT_IOCTL_TEST_READ: {
        CTEST_OUT *out;
        USHORT mz = 0;
        if (outLen Magic = mz;
        out->Base  = (ULONG64)g_base;
        info = sizeof(CTEST_OUT);
        break;
    }

    case CHEAT_IOCTL_READ_MEM: {
        CRW_IN *in;
        if (inLen Size == 0 || in->Size > CHEAT_MAX_RW || outLen Size)
            { status = STATUS_BUFFER_TOO_SMALL; break; }
        status = KReadMem((PVOID)in->Address, buf, in->Size);
        if (NT_SUCCESS(status)) info = in->Size;
        break;
    }

    case CHEAT_IOCTL_WRITE_MEM: {
        CRW_IN hdr;
        PUCHAR data;
        if (inLen  CHEAT_MAX_RW ||
            inLen IoStatus.Status = status;
    Irp->IoStatus.Information = info;
    IoCompleteRequest(Irp, IO_NO_INCREMENT);
    return status;
}

static NTSTATUS CheatCreateClose(PDEVICE_OBJECT Dev, PIRP Irp) {
    UNREFERENCED_PARAMETER(Dev);
    Irp->IoStatus.Status = STATUS_SUCCESS;
    Irp->IoStatus.Information = 0;
    IoCompleteRequest(Irp, IO_NO_INCREMENT);
    return STATUS_SUCCESS;
}

VOID DriverUnload(PDRIVER_OBJECT Drv) {
    if (g_target) { ObDereferenceObject(g_target); g_target = NULL; }
    IoDeleteSymbolicLink(&g_symlink);
    if (g_dev) IoDeleteDevice(g_dev);
    UNREFERENCED_PARAMETER(Drv);
}

NTSTATUS DriverEntry(PDRIVER_OBJECT Drv, PUNICODE_STRING Reg) {
    NTSTATUS st;
    UNREFERENCED_PARAMETER(Reg);

    st = IoCreateDevice(Drv, 0, &g_devname, FILE_DEVICE_UNKNOWN,
                        FILE_DEVICE_SECURE_OPEN, FALSE, &g_dev);
    if (!NT_SUCCESS(st)) return st;

    st = IoCreateSymbolicLink(&g_symlink, &g_devname);
    if (!NT_SUCCESS(st)) { IoDeleteDevice(g_dev); return st; }

    Drv->MajorFunction[IRP_MJ_CREATE]         = CheatCreateClose;
    Drv->MajorFunction[IRP_MJ_CLOSE]          = CheatCreateClose;
    Drv->MajorFunction[IRP_MJ_DEVICE_CONTROL] = CheatDispatch;
    Drv->DriverUnload = DriverUnload;

    g_target = NULL; g_pid = 0; g_base = NULL;
    return STATUS_SUCCESS;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `reverse/Chibile/solution/cheat/eac_cheat.c`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/Chibile/solution/cheat/eac_cheat.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

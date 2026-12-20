# cheat ctl

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA8C4ED07E6615F9`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: reverse/Chibile/solution/cheat/cheat_ctl.c
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/Chibile/solution/cheat/cheat_ctl.c
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

cheat_ctl.c - Chibile GUI-solve controller.
 *
 * Two modes:
 *   cheat_ctl.exe    
 *       Manual mode: compute secrets from hex material (for testing).
 *
 *   cheat_ctl.exe --driver 
 *       Driver mode: freeze timers + scan heap for phase-1 material + print
 *       the two secrets to type into the game.
 *       Requires eac_cheat.sys loaded.
 *
 * Build (dev host, mingw):
 *   gcc -O2 -static -I src/shared solve/cheat/cheat_ctl.c -o solve/cheat/cheat_ctl.exe
 * Build (VM, MSVC):
 *   cl /O2 /I src\shared solve\cheat\cheat_ctl.c /Fe:solve\cheat\cheat_ctl.exe

## Concept

cheat_ctl.c - Chibile GUI-solve controller.
 *
 * Two modes:
 *   cheat_ctl.exe    
 *       Manual mode: compute secrets from hex material (for testing).
 *
 *   cheat_ctl.exe --driver 
 *       Driver mode: freeze timers + scan heap for phase-1 material + print
 *       the two secrets to type into the game.
 *       Requires eac_cheat.sys loaded.
 *
 * Build (dev host, mingw):
 *   gcc -O2 -static -I src/shared solve/cheat/cheat_ctl.c -o solve/cheat/cheat_ctl.exe
 * Build (VM, MSVC):
 *   cl /O2 /I src\shared solve\cheat\cheat_ctl.c /Fe:solve\cheat\cheat_ctl.exe

## Objective

Use the documented cheat ctl script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- cheat ctl
- reverse_engineering

## Phases

### analysis: Review the documented script

cheat_ctl.c - Chibile GUI-solve controller.
 *
 * Two modes:
 *   cheat_ctl.exe    
 *       Manual mode: compute secrets from hex material (for testing).
 *
 *   cheat_ctl.exe --driver 
 *       Driver mode: freeze timers + scan heap for phase-1 material + print
 *       the two secrets to type into the game.
 *       Requires eac_cheat.sys loaded.
 *
 * Build (dev host, mingw):
 *   gcc -O2 -static -I src/shared solve/cheat/cheat_ctl.c -o solve/cheat/cheat_ctl.exe
 * Build (VM, MSVC):
 *   cl /O2 /I src\shared solve\cheat\cheat_ctl.c /Fe:solve\cheat\cheat_ctl.exe

**Expected:** The script's inputs and assumptions match the target.

### exploitation: cheat ctl

Run the documented cheat ctl script with challenge-specific values.

```c
/* cheat_ctl.c - Chibile GUI-solve controller.
 *
 * Two modes:
 *   cheat_ctl.exe    
 *       Manual mode: compute secrets from hex material (for testing).
 *
 *   cheat_ctl.exe --driver 
 *       Driver mode: freeze timers + scan heap for phase-1 material + print
 *       the two secrets to type into the game.
 *       Requires eac_cheat.sys loaded.
 *
 * Build (dev host, mingw):
 *   gcc -O2 -static -I src/shared solve/cheat/cheat_ctl.c -o solve/cheat/cheat_ctl.exe
 * Build (VM, MSVC):
 *   cl /O2 /I src\shared solve\cheat\cheat_ctl.c /Fe:solve\cheat\cheat_ctl.exe
 */
#include 
#include 
#include 
#include "gate_crypto.h"

/* ---- Crypto (same BK values as solve.py) ---- */
static const uint8_t BK_UM[32] = {
    0x9a,0x47,0xd3,0x1e,0xb8,0x05,0x6c,0xf2,0x83,0x21,0x7e,0xca,0x4d,0x90,0x1b,0x66,
    0x5f,0xe8,0x0a,0xb3,0x77,0xc4,0x29,0xd1,0x3c,0xa6,0x52,0x8b,0x14,0xff,0x9d,0x70
};
static const uint8_t BK_KM[32] = {
    0x4e,0x91,0x2c,0xd7,0x63,0xba,0x18,0xef,0x05,0x7a,0xc3,0x39,0x86,0x51,0xfd,0x20,
    0xa8,0x14,0x6d,0xbf,0x42,0x9e,0xd0,0x37,0xcb,0x60,0x85,0x1c,0xf3,0x29,0x74,0xae
};
#define SECRET_LEN 12

static int hex_to_bytes(const char *hex, uint8_t *out, int max) {
    int n = (int)strlen(hex), i;
    if (n & 1) return -1;
    n >>= 1;
    if (n > max) return -1;
    for (i = 0; i ='0'&&c='a'&&c='A'&&c='0'&&d='a'&&d='A'&&d
#include 
#include 
#include "cheat_ioctl.h"

static HANDLE open_driver(void) {
    HANDLE h = CreateFileW(CHEAT_DEVICE_PATH, GENERIC_READ | GENERIC_WRITE,
                           0, NULL, OPEN_EXISTING, 0, NULL);
    if (h == INVALID_HANDLE_VALUE) {
        fprintf(stderr, "[-] Cannot open EacCheat device (err %lu).\n"
                "    Is eac_cheat.sys loaded?  sc start EacCheat\n", GetLastError());
    }
    return h;
}

static int ioctl_set_pid(HANDLE dev, unsigned long pid, unsigned long long *base) {
    CHEAT_PID_IN in; CHEAT_PID_OUT out; DWORD ret;
    in.Pid = pid;
    if (!DeviceIoControl(dev, CHEAT_IOCTL_SET_PID,
            &in, sizeof(in), &out, sizeof(out), &ret, NULL)) return 0;
    *base = out.Base;
    return 1;
}

static int ioctl_scan_timer(HANDLE dev, CHEAT_TIMER_OUT *t) {
    DWORD ret;
    return DeviceIoControl(dev, CHEAT_IOCTL_SCAN_TIMER,
            NULL, 0, t, sizeof(*t), &ret, NULL) && t->Found;
}

static int ioctl_scan_material(HANDLE dev, CHEAT_MATERIAL_OUT *m) {
    DWORD ret;
    return DeviceIoControl(dev, CHEAT_IOCTL_SCAN_MAT,
            NULL, 0, m, sizeof(*m), &ret, NULL) && m->Found;
}

static int ioctl_write_mem(HANDLE dev, unsigned long long addr,
                           const void *data, unsigned long size) {
    DWORD ret;
    unsigned char buf[sizeof(CHEAT_RW_IN) + 8];
    CHEAT_RW_IN *hdr = (CHEAT_RW_IN *)buf;
    if (size > 8) return 0;
    hdr->Address = addr;
    hdr->Size = size;
    memcpy(buf + sizeof(CHEAT_RW_IN), data, size);
    return DeviceIoControl(dev, CHEAT_IOCTL_WRITE_MEM,
            buf, (DWORD)(sizeof(CHEAT_RW_IN) + size), NULL, 0, &ret, NULL);
}

static int driver_mode(unsigned long pid) {
    HANDLE dev;
    unsigned long long base;
    CHEAT_TIMER_OUT tmr;
    CHEAT_MATERIAL_OUT mat;
    int timer_found = 0, secrets_done = 0;
    double freeze_val;

    dev = open_driver();
    if (dev == INVALID_HANDLE_VALUE) return 1;

    if (!ioctl_set_pid(dev, pid, &base)) {
        fprintf(stderr, "[-] SET_PID failed for pid %lu (err %lu)\n", pid, GetLastError());
        CloseHandle(dev); return 1;
    }
    printf("[+] Attached to pid %lu  base=0x%llx\n", pid, base);
    printf("[*] Controls:  T = scan timer  |  M = scan material  |  Q = quit\n");
    printf("[*] Timer freeze is automatic once found.\n\n");

    for (;;) {
        /* Check for keypress */
        if (_kbhit()) {
            int ch = _getch();
            if (ch == 'q' || ch == 'Q') break;

            if (ch == 't' || ch == 'T') {
                if (ioctl_scan_timer(dev, &tmr)) {
                    timer_found = 1;
                    printf("[+] Timer found at 0x%llx  deadline=%.2f  max=%.1f  timer=%.2f\n",
                           (unsigned long long)tmr.DeadlineAddr, tmr.Deadline, tmr.MaxTime, tmr.Timer);
                } else {
                    printf("[-] Timer not found (not in a quiz level?)\n");
                }
            }

            if (ch == 'm' || ch == 'M') {
                if (ioctl_scan_material(dev, &mat)) {
                    uint8_t c_um[12], lh_um[32], c_km[12], lh_km[32];
                    char um[SECRET_LEN+1], km[SECRET_LEN+1];
                    printf("[+] Material found in heap!\n");
                    printf("    c_um  = %s\n", mat.c_um);
                    printf("    lh_um = %s\n", mat.lh_um);
                    printf("    c_km  = %s\n", mat.c_km);
                    printf("    lh_km = %s\n", mat.lh_km);
                    if (hex_to_bytes(mat.c_um, c_um, 12) == 12 &&
                        hex_to_bytes(mat.lh_um, lh_um, 32) == 32 &&
                        hex_to_bytes(mat.c_km, c_km, 12) == 12 &&
                        hex_to_bytes(mat.lh_km, lh_km, 32) == 32) {
                        recover(c_um, lh_um, c_km, lh_km, um, km);
                        printf("\n");
                        printf("    ========================================\n");
                        printf("    USER   SECRET:  %s\n", um);
                        printf("    KERNEL SECRET:  %s\n", km);
                        printf("    ========================================\n\n");
                        secrets_done = 1;
                    } else {
                        printf("[-] Material hex decode failed\n");
                    }
                } else {
                    printf("[-] Material not found (phase 1 not completed yet?)\n");
                }
            }
        }

        /* Auto-scan for timer on first iteration */
        if (!timer_found) {
            if (ioctl_scan_timer(dev, &tmr)) {
                timer_found = 1;
                printf("[+] Timer found at 0x%llx  deadline=%.2f  max=%.1f\n",
                       (unsigned long long)tmr.DeadlineAddr, tmr.Deadline, tmr.MaxTime);
                printf("[+] Timer freeze ACTIVE\n");
            }
        }

        /* Freeze: push deadline forward */
        if (timer_found) {
            freeze_val = tmr.Deadline + 999.0;
            ioctl_write_mem(dev, tmr.DeadlineAddr, &freeze_val, sizeof(freeze_val));
        }

        Sleep(200);
    }

    printf("[*] Done.\n");
    CloseHandle(dev);
    return secrets_done ? 0 : 1;
}
#endif /* _WIN32 */

/* ---- Main ---- */
int main(int argc, char **argv) {
    if (argc == 5 && argv[1][0] != '-')
        return manual_mode(argc, argv);

#ifdef _WIN32
    if (argc == 3 && strcmp(argv[1], "--driver") == 0) {
        unsigned long pid = (unsigned long)atoi(argv[2]);
        if (pid == 0) {
            fprintf(stderr, "bad pid: %s\n", argv[2]);
            return 2;
        }
        return driver_mode(pid);
    }
#endif

    fprintf(stderr,
        "Chibile GUI-solve controller\n\n"
        "Manual mode:\n"
        "  %s    \n\n"
#ifdef _WIN32
        "Driver mode (requires eac_cheat.sys loaded):\n"
        "  %s --driver \n"
        "  Freezes timers and scans heap for phase-1 material.\n"
        "  Keys: T=scan timer, M=scan material, Q=quit\n\n"
#endif
        , argv[0]
#ifdef _WIN32
        , argv[0]
#endif
    );
    return 2;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `reverse/Chibile/solution/cheat/cheat_ctl.c`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/Chibile/solution/cheat/cheat_ctl.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

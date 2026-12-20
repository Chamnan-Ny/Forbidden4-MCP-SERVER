# loader

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-106C0F672B48B0CF`
> Repository: Nautilus-Institute/quals-2025
> Original path: callmerust/src/loader.c
> Source: https://github.com/Nautilus-Institute/quals-2025/blob/94ef8d5614c0b7dd49135e2bbc15e0a947e6ee2d/callmerust/src/loader.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2025
**Difficulty:** 

## Description

char selfpath[255];
        ssize_t len = readlink("/proc/self/exe", selfpath, sizeof(selfpath) - 1);
        if (len == -1) {
            kill_all_and_exit(fd, child, status);
        }
        selfpath[len] = '\0';
        if (unlink(selfpath) == -1) {
            kill_all_and_exit(fd, child, status);
        }

## Concept

char selfpath[255];
        ssize_t len = readlink("/proc/self/exe", selfpath, sizeof(selfpath) - 1);
        if (len == -1) {
            kill_all_and_exit(fd, child, status);
        }
        selfpath[len] = '\0';
        if (unlink(selfpath) == -1) {
            kill_all_and_exit(fd, child, status);
        }

## Objective

Use the documented loader script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- loader
- miscellaneous
- Python

## Tools

python, strings, file

## Phases

### analysis: Review the documented script

char selfpath[255];
        ssize_t len = readlink("/proc/self/exe", selfpath, sizeof(selfpath) - 1);
        if (len == -1) {
            kill_all_and_exit(fd, child, status);
        }
        selfpath[len] = '\0';
        if (unlink(selfpath) == -1) {
            kill_all_and_exit(fd, child, status);
        }

**Expected:** The script's inputs and assumptions match the target.

### exploitation: loader

Run the documented loader script with challenge-specific values.

```c
#define _GNU_SOURCE
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

//#define DEBUGP

unsigned char FLAG[200];
int gchild = 0;
FILE* gfd;

unsigned long find_flag_in_main_binary(pid_t pid){
    // We'll store the start/end of the main binary's mapped segment
    unsigned long start_addr = 0, end_addr = 0;
    char path[64], line[512];
    snprintf(path, sizeof(path), "/proc/%d/maps", pid);

    // 1) Open /proc/PID/maps
    FILE *maps_file = fopen(path, "r");
    if (!maps_file){return 0;}

    char* tline;

    tline = fgets(line, sizeof(line)-1, maps_file);
    if(tline==NULL){ return 0;}
    tline = fgets(line, sizeof(line)-1, maps_file);
    if(tline==NULL){ return 0;}
    tline = fgets(line, sizeof(line)-1, maps_file);
    if(tline==NULL){ return 0;}
    int res;
    res = sscanf(line, "%lx-%lx", &start_addr, &end_addr);
    if(res!=2){
        _exit(51);
    }
#ifdef DEBUG
    fprintf(gfd, "---> %lx %lx\n", start_addr, end_addr); fflush(gfd);
#endif
    fclose(maps_file);
    if (start_addr == 0 || end_addr == 0){ return 0;}

    // 2) Open /proc/PID/mem
    snprintf(path, sizeof(path), "/proc/%d/mem", pid);
    int mem_fd = open(path, O_RDONLY);
    if (mem_fd 0x20000){
        _exit(52);
    }
    char *buf = malloc(region_size);
    if (!buf) {
        close(mem_fd);
        return 0;
    }
    if (lseek(mem_fd, (off_t)start_addr, SEEK_SET) == (off_t)-1) {
        free(buf);
        close(mem_fd);
        return 0;
    }
    ssize_t bytes_read = read(mem_fd, buf, region_size);
    close(mem_fd);
    if (bytes_read  %lx\n", result_addr); fflush(gfd);
#endif
        if (memcmp(buf + i, needle, needle_len) == 0) {
            found += 1;
            result_addr = start_addr + i;
        }
    }
    if(found!=1){
        result_addr = 0;
    }

    free(buf);
    return result_addr;
}

static void print_process_cmdline(FILE *fd, pid_t pid){
    char path[64];
    snprintf(path, sizeof(path), "/proc/%d/cmdline", pid);

    FILE *f = fopen(path, "rb");
    if (!f) {
#ifdef DEBUGP
        fprintf(fd, "    * Could not open %s: %s\n", path, strerror(errno));
#endif
        return;
    }

    // The cmdline file is a series of '\0'-separated strings (argv[0]..argv[n]).
    char buf[4096];
    size_t n = fread(buf, 1, sizeof(buf) - 1, f);
    fclose(f);

    if (n == 0) {
#ifdef DEBUGP
        fprintf(fd, "    * cmdline: (empty or unreadable)\n");
#endif
        return;
    }
    buf[n] = '\0';

    // Replace embedded '\0' with spaces so it's readable as one line
    for (size_t i = 0; i > 16) & 0xffff);
            if (ptrace_event != 0) {
                // It's one of the PTRACE_EVENT_* codes
                fprintf(fd, "    * ptrace event code: %u\n", ptrace_event);

                // We can get more details with PTRACE_GETEVENTMSG
                unsigned long eventmsg = 0;
                if (ptrace(PTRACE_GETEVENTMSG, child_pid, NULL, &eventmsg) == 0) {
                    // eventmsg typically holds the new child's PID on FORK, VFORK, CLONE,
                    // or zero on EXEC, etc.
                    fprintf(fd, "    * PTRACE_GETEVENTMSG = %lu\n", eventmsg);
                } else {
                    fprintf(fd, "    * PTRACE_GETEVENTMSG failed: %s\n", strerror(errno));
                }

                // Optionally interpret the event code:
                switch (ptrace_event) {
                case PTRACE_EVENT_FORK:
                    fprintf(fd, "    -> PTRACE_EVENT_FORK\n");
                    break;
                case PTRACE_EVENT_VFORK:
                    fprintf(fd, "    -> PTRACE_EVENT_VFORK\n");
                    break;
                case PTRACE_EVENT_CLONE:
                    fprintf(fd, "    -> PTRACE_EVENT_CLONE\n");
                    break;
                case PTRACE_EVENT_EXEC:
                    fprintf(fd, "    -> PTRACE_EVENT_EXEC\n");
                    print_process_cmdline(fd, child_pid);
                    break;
                case PTRACE_EVENT_VFORK_DONE:
                    fprintf(fd, "    -> PTRACE_EVENT_VFORK_DONE\n");
                    break;
                case PTRACE_EVENT_EXIT:
                    fprintf(fd, "    -> PTRACE_EVENT_EXIT\n");
                    print_process_cmdline(fd, child_pid);
                    break;
                default:
                    fprintf(fd, "    -> Unknown ptrace event\n");
                    break;
                }
            }
        }

    } else {
        fprintf(fd, "  - WIFSTOPPED: false\n");
    }

    // 4) Continued (after a stop)?
    if (WIFCONTINUED(status)) {
        fprintf(fd, "  - WIFCONTINUED: true\n");
    } else {
        fprintf(fd, "  - WIFCONTINUED: false\n");
    }

    //fprintf(fd, "FC=%d EC=%d\n", FC, EC);  // blank line for readability
    fflush(fd);
#endif
}

size_t read_five_newlines_or_10k(unsigned char *buffer){
    size_t total = 0;                // number of bytes stored in 'buffer'
    int consecutive_newlines = 0;    // how many newlines in a row so far

    while (total  {\ncompile_error!(\"`panic!` is forbidden by this crate\");\n};\n($($t:tt)*) => {\ncompile_error!(\"`panic!(...)` is forbidden by this crate\");\n};\n}\n\n\n";
    res = fwrite(header1, 1, sizeof(header1)-1, fp1);
    if(res /dev/null 2>&1");
    res = system("/usr/bin/timeout -k 1 5 /usr/bin/cargo build --release > /dev/null 2>&1");
    if(res!=0){
        printf("Compilation error!\n");
        _exit(6);
    }

    child = fork();
    if (child  setoptions setup and alarm set\n"); fflush(fd);
#endif
            }

            if (WIFSTOPPED(status)) {
                int sig = WSTOPSIG(status);
                if (sig == SIGTRAP) {
                    unsigned ptrace_event = (unsigned)((status >> 16) & 0xffff);
                    if (ptrace_event != 0) {
                        switch (ptrace_event) {
                            case PTRACE_EVENT_FORK:
                            case PTRACE_EVENT_VFORK:
                            case PTRACE_EVENT_CLONE:
                            case PTRACE_EVENT_EXEC:
                                if(state == 1){
                                    state = 2;
#ifdef DEBUGF
                                    fprintf(fd, "= STATE IS 2\n"); fflush(fd);
#endif
                                }else{
                                    kill_all_and_exit(fd, cpid, status);
                                }
                        }
                    }else{
                        struct user_regs_struct regs;
                        unsigned long data;
                        int rest;
#ifdef DEBUGF
                        fprintf(fd, "= BREAKPOINT HIT\n"); fflush(fd);
#endif

                        res = ptrace(PTRACE_GETREGS, child, NULL, &regs);
                        if(res==-1){
                            kill_all_and_exit(fd, cpid, status);
                        }
                        data = ptrace(PTRACE_PEEKDATA, child, (void*)(regs.rip-8), NULL);
#ifdef DEBUGF
                        fprintf(fd, "--------> %lx\n", data); fflush(fd);
#endif
                        if(data!=0xcc0000000000841f){
                            kill_all_and_exit(fd, cpid, status);
                        }
                        data = ptrace(PTRACE_PEEKDATA, child, (void*)(regs.rip-8-1), NULL);
#ifdef DEBUGF
                        fprintf(fd, "--------> %lx\n", data); fflush(fd);
#endif
                        if(data!=0x0000000000841f0f){
                            kill_all_and_exit(fd, cpid, status);
                        }

                        unsigned long caddr = find_flag_in_main_binary(cpid);
#ifdef DEBUGF
                        fprintf(fd, "--------> %lx\n", caddr); fflush(fd);
#endif
                        if(caddr == 0){
                            kill_all_and_exit(fd, cpid, status);
                        }
                        char path[64];
                        snprintf(path, sizeof(path), "/proc/%d/mem", cpid);
                        int mem_fd = open(path, O_WRONLY);
                        if (mem_fd  %s %d\n", FLAG, strlen(FLAG)); fflush(fd);
#endif
                        close(mem_fd);

                    }
                }else if(sig == SIGSEGV){
                    kill(cpid, 9);
                }
            }

            usleep(1);
            ptrace(PTRACE_CONT, cpid, NULL, NULL);
        }
    }

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/quals-2025`
- Path: `callmerust/src/loader.c`
- Commit: `94ef8d5614c0b7dd49135e2bbc15e0a947e6ee2d`
- URL: https://github.com/Nautilus-Institute/quals-2025/blob/94ef8d5614c0b7dd49135e2bbc15e0a947e6ee2d/callmerust/src/loader.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

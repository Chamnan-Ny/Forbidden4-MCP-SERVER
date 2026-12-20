# run

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C879DAA47C74498`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: rev/omega/build/run.c
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/omega/build/run.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

run.c - per-connection jail entrypoint for the PRX job executor.

## Concept

run.c - per-connection jail entrypoint for the PRX job executor.

## Objective

Use the documented run script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- run
- reverse_engineering

## Tools

file

## Phases

### analysis: Review the documented script

run.c - per-connection jail entrypoint for the PRX job executor.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: run

Run the documented run script with challenge-specific values.

```c
/* run.c - per-connection jail entrypoint for the PRX job executor. */
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define APP_DIR "/app"
#define EXECUTOR_DEFAULT APP_DIR "/executor"
#define TMPL "/tmp/jobXXXXXX.prx"

#define MAX_B64 (8 * 1024) /* cap the submission line at 8 KiB of base64 */
#define PRX_HDR_SIZE 0x30u

static void put(const char *msg) {
    size_t n = strlen(msg);
    while (n) {
        ssize_t w = write(STDOUT_FILENO, msg, n);
        if (w = 'A' && ch = 'a' && ch = '0' && ch = 8) {
            bits -= 8;
            out[n++] = (uint8_t)(acc >> bits);
        }
    }
    return n;
}

static int write_all(int fd, const uint8_t *buf, size_t n) {
    while (n) {
        ssize_t w = write(fd, buf, n);
        if (w < 0 && errno == EINTR)
            continue;
        if (w <= 0)
            return -1;
        buf += w;
        n -= (size_t)w;
    }
    return 0;
}

int main(void) {
    /* The peer can vanish mid-write; report it through errno */
    signal(SIGPIPE, SIG_IGN);

    put("== PRX job executor ==\n");
    put("submit your PRX job as one line of base64:\n");

    static char line[MAX_B64];
    size_t len = read_line(line, sizeof line);

    static uint8_t blob[MAX_B64 / 4 * 3];
    long blen = b64decode(line, len, blob);
    if (blen < 0) {
        put("[-] invalid base64\n");
        return 1;
    }
    if (blen < (long)PRX_HDR_SIZE) {
        put("[-] too small to be a PRX\n");
        return 1;
    }

    char path[] = TMPL;
    int fd = mkstemps(path, 4); /* keep the ".prx" suffix */
    if (fd < 0) {
        put("[-] could not stage the job\n");
        return 1;
    }
    if (write_all(fd, blob, (size_t)blen) != 0) {
        close(fd);
        unlink(path);
        put("[-] could not stage the job\n");
        return 1;
    }
    close(fd);

    const char *executor = getenv("EXECUTOR");
    if (!executor || !*executor)
        executor = EXECUTOR_DEFAULT;

    /* The executor resolves "./.env" and the job resolves "./flag.txt". */
    if (chdir(APP_DIR) != 0) {
        unlink(path);
        put("[-] could not enter the app directory\n");
        return 1;
    }

    /* Fork rather than exec so the temp file still gets unlinked: /tmp is a
     * per-connection tmpfs sized by JAIL_TMP_SIZE, and leaking into a shared
     * one would let repeat submissions fill it. */
    pid_t pid = fork();
    if (pid < 0) {
        unlink(path);
        put("[-] could not spawn the executor\n");
        return 1;
    }
    if (pid == 0) {
        /* The job inherits this connection's stdin/stdout. */
        execl(executor, executor, path, (char *)NULL);
        _exit(127);
    }

    int status;
    while (waitpid(pid, &status, 0) < 0) {
        if (errno != EINTR)
            break;
    }
    unlink(path);

    if (WIFEXITED(status))
        return WEXITSTATUS(status);
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `rev/omega/build/run.c`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/omega/build/run.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

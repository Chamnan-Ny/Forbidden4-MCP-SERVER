# safegreet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F3B1766F79E9C6D9`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: pwn/safegreet/src/safegreet.c
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/pwn/safegreet/src/safegreet.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Unknown
**Difficulty:** 

## Description

* safegreet.c — CTF challenge source (ORGANIZER ONLY — do not distribute)
 *
 * Fork-based TCP greeting server with stack canary.
 * The canary stays the same across all connections (fork, not exec).
 * Intended exploit: brute-force canary byte-by-byte, then ret2win.
 *
 * Compile:
 *   gcc -fstack-protector-all -no-pie -o safegreet safegreet.c
 *
 * Key vulnerability: read(0, buf, BUFSIZE * 2) reads 128 bytes into 64-byte buf.

## Concept

* safegreet.c — CTF challenge source (ORGANIZER ONLY — do not distribute)
 *
 * Fork-based TCP greeting server with stack canary.
 * The canary stays the same across all connections (fork, not exec).
 * Intended exploit: brute-force canary byte-by-byte, then ret2win.
 *
 * Compile:
 *   gcc -fstack-protector-all -no-pie -o safegreet safegreet.c
 *
 * Key vulnerability: read(0, buf, BUFSIZE * 2) reads 128 bytes into 64-byte buf.

## Objective

Use the documented safegreet script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- safegreet
- binary_exploitation

## Phases

### analysis: Review the documented script

* safegreet.c — CTF challenge source (ORGANIZER ONLY — do not distribute)
 *
 * Fork-based TCP greeting server with stack canary.
 * The canary stays the same across all connections (fork, not exec).
 * Intended exploit: brute-force canary byte-by-byte, then ret2win.
 *
 * Compile:
 *   gcc -fstack-protector-all -no-pie -o safegreet safegreet.c
 *
 * Key vulnerability: read(0, buf, BUFSIZE * 2) reads 128 bytes into 64-byte buf.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: safegreet

Run the documented safegreet script with challenge-specific values.

```c
/*
 * safegreet.c — CTF challenge source (ORGANIZER ONLY — do not distribute)
 *
 * Fork-based TCP greeting server with stack canary.
 * The canary stays the same across all connections (fork, not exec).
 * Intended exploit: brute-force canary byte-by-byte, then ret2win.
 *
 * Compile:
 *   gcc -fstack-protector-all -no-pie -o safegreet safegreet.c
 *
 * Key vulnerability: read(0, buf, BUFSIZE * 2) reads 128 bytes into 64-byte buf.
 */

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

#define PORT    4445
#define BUFSIZE 64

/* ---------- hidden win function ---------- */
void win() {
    char fbuf[64];
    int fd = open("flag.txt", O_RDONLY);
    if (fd  0) fbuf[n] = '\0';
    write(1, "Canary cracked! Flag: ", 22);
    write(1, fbuf, n > 0 ? (size_t)n : 0);
    write(1, "\n", 1);
    exit(0);
}

/* ---------- vulnerable function ---------- */
void vuln() {
    char buf[BUFSIZE];                  /* 64-byte buffer on the stack    */
    write(1, "Name: ", 6);
    read(0, buf, BUFSIZE * 2);          /* BUG: reads 128 into 64-byte buf */
    write(1, "Hello!\n", 7);
}

/* ---------- per-connection handler ---------- */
void handle_client(int sock) {
    dup2(sock, 0);   /* redirect stdin  → socket */
    dup2(sock, 1);   /* redirect stdout → socket */
    close(sock);

    write(1, "=== SafeGreet v2 ===\n", 21);
    write(1, "Stack canary protection: ENABLED\n", 33);
    vuln();
    write(1, "Goodbye!\n", 9);
    exit(0);
}

/* ---------- fork-based TCP server ---------- */
int main() {
    signal(SIGCHLD, SIG_IGN);   /* auto-reap children */

    int srv = socket(AF_INET, SOCK_STREAM, 0);
    if (srv < 0) { perror("socket"); return 1; }

    int opt = 1;
    setsockopt(srv, SOL_SOCKET, SO_REUSEADDR, &opt, sizeof(opt));

    struct sockaddr_in addr;
    memset(&addr, 0, sizeof(addr));
    addr.sin_family      = AF_INET;
    addr.sin_port        = htons(PORT);
    addr.sin_addr.s_addr = INADDR_ANY;

    if (bind(srv, (struct sockaddr *)&addr, sizeof(addr)) < 0) {
        perror("bind"); return 1;
    }
    listen(srv, 32);

    while (1) {
        int client = accept(srv, NULL, NULL);
        if (client < 0) continue;

        pid_t pid = fork();      /* fork — child inherits parent's canary */
        if (pid < 0) { close(client); continue; }
        if (pid == 0) {          /* child */
            close(srv);
            handle_client(client);
        }
        close(client);           /* parent */
    }
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `pwn/safegreet/src/safegreet.c`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/pwn/safegreet/src/safegreet.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

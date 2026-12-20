# compiler sandbox

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3989A6F0CD611B25`
> Repository: TechDudie/uiuctf2026
> Original path: Proof/handout/server/compiler_sandbox.c
> Source: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/Proof/handout/server/compiler_sandbox.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Uiuctf 2026
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  include  include  include  include  include  include  define ROOT "/opt/compiler-root" define LEAN "/opt/lean/bin/lean"

## Concept

define _GNU_SOURCE include  include  include  include  include  include  include  include  include  define ROOT "/opt/compiler-root" define LEAN "/opt/lean/bin/lean"

## Objective

Use the documented compiler sandbox script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- compiler sandbox
- miscellaneous

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  include  include  include  include  include  include  define ROOT "/opt/compiler-root" define LEAN "/opt/lean/bin/lean"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: compiler sandbox

Run the documented compiler sandbox script with challenge-specific values.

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

#define ROOT "/opt/compiler-root"
#define LEAN "/opt/lean/bin/lean"

static void fail(const char *message) {
  perror(message);
  _exit(127);
}

static void set_limit(int resource, rlim_t value) {
  struct rlimit limit = {value, value};
  if (setrlimit(resource, &limit) != 0)
    fail("setrlimit");
}

int main(int argc, char **argv) {
  if (argc  UINT_MAX) {
    fputs("invalid sandbox user id\n", stderr);
    return 127;
  }

  char proc_dir[PATH_MAX];
  char proc_exe[PATH_MAX];
  int length = snprintf(proc_dir, sizeof(proc_dir), ROOT "/proc/%ld",
                        (long)getpid());
  if (length = sizeof(proc_dir)) {
    errno = ENAMETOOLONG;
    fail("sandbox proc path");
  }
  if (mkdir(proc_dir, 0555) != 0 && errno != EEXIST)
    fail("mkdir sandbox proc entry");
  length = snprintf(proc_exe, sizeof(proc_exe), "%s/exe", proc_dir);
  if (length = sizeof(proc_exe)) {
    errno = ENAMETOOLONG;
    fail("sandbox proc executable path");
  }
  if (symlink(LEAN, proc_exe) != 0 && errno != EEXIST)
    fail("symlink sandbox executable");

  set_limit(RLIMIT_AS, 4ULL * 1024 * 1024 * 1024);
  set_limit(RLIMIT_CPU, 305);
  set_limit(RLIMIT_FSIZE, 64ULL * 1024 * 1024);
  set_limit(RLIMIT_NOFILE, 512);
  set_limit(RLIMIT_NPROC, 128);
  set_limit(RLIMIT_CORE, 0);

  if (prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0) != 0)
    fail("prctl");
  if (setenv("LD_LIBRARY_PATH", "/opt/lean/lib:/opt/lean/lib/lean", 1) != 0 ||
      setenv("LEAN_SYSROOT", "/opt/lean", 1) != 0)
    fail("setenv");
  if (chroot(ROOT) != 0 || chdir("/") != 0)
    fail("chroot");
  if (setgroups(0, NULL) != 0 || setresgid(id, id, id) != 0 ||
      setresuid(id, id, id) != 0)
    fail("drop privileges");

  argv[1] = LEAN;
  execv(LEAN, &argv[1]);
  fail("execv");
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TechDudie/uiuctf2026`
- Path: `Proof/handout/server/compiler_sandbox.c`
- Commit: `af34dbc732bb0be0c27423b05f05b39b716808c6`
- URL: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/Proof/handout/server/compiler_sandbox.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

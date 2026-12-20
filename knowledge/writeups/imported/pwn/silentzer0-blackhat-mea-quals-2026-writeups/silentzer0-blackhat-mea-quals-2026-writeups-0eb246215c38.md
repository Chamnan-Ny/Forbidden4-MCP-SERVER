# launcher

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B72A60AE49B34BB`
> Repository: silentzer0/BlackHat-MEA-Quals-2026-Writeups
> Original path: pwn/baiby-pwn/challenge-files/launcher.c
> Source: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/pwn/baiby-pwn/challenge-files/launcher.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  include  include  include

## Concept

define _GNU_SOURCE include  include  include  include  include  include

## Objective

Use the documented launcher script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- launcher
- binary_exploitation

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: launcher

Run the documented launcher script with challenge-specific values.

```c
#define _GNU_SOURCE

#include 
#include 
#include 
#include 
#include 
#include 

extern char **environ;

static const char chal_path[] = "/app/baiby-pwn";
static const char loader_path[] = "/lib64/ld-linux-x86-64.so.2";

static void die(const char *msg) {
  perror(msg);
  _exit(1);
}

static void allow_exec(int ruleset_fd, const char *path) {
  int fd = open(path, O_PATH | O_CLOEXEC);
  if (fd < 0) {
    die(path);
  }

  struct landlock_path_beneath_attr rule = {
      .allowed_access = LANDLOCK_ACCESS_FS_EXECUTE,
      .parent_fd = fd,
  };

  if (syscall(SYS_landlock_add_rule, ruleset_fd, LANDLOCK_RULE_PATH_BENEATH,
              &rule, 0) < 0) {
    die("landlock_add_rule");
  }

  close(fd);
}

int main(int argc, char **argv) {
  (void)argc;

  struct landlock_ruleset_attr ruleset = {
      .handled_access_fs = LANDLOCK_ACCESS_FS_EXECUTE,
  };

  int ruleset_fd =
      syscall(SYS_landlock_create_ruleset, &ruleset, sizeof(ruleset), 0);
  if (ruleset_fd < 0) {
    die("landlock_create_ruleset");
  }

  allow_exec(ruleset_fd, chal_path);
  allow_exec(ruleset_fd, loader_path);

  if (prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0) < 0) {
    die("prctl(PR_SET_NO_NEW_PRIVS)");
  }

  if (syscall(SYS_landlock_restrict_self, ruleset_fd, 0) < 0) {
    die("landlock_restrict_self");
  }

  close(ruleset_fd);

  argv[0] = (char *)chal_path;
  execve(chal_path, argv, environ);
  die("execve");
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `silentzer0/BlackHat-MEA-Quals-2026-Writeups`
- Path: `pwn/baiby-pwn/challenge-files/launcher.c`
- Commit: `5d4a24c41fa92d292ebdf54de5c030b1b0e54f78`
- URL: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/pwn/baiby-pwn/challenge-files/launcher.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# tenement

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-188371D7721A9E69`
> Repository: pwning/plaidctf2014
> Original path: pwnables/tenement/tenement.c
> Source: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/pwnables/tenement/tenement.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** PlaidCTF 2014
**Difficulty:** 

## Description

include  include  include  include  include  include  define BUF_SIZE 128

## Concept

include  include  include  include  include  include  define BUF_SIZE 128

## Objective

Use the documented tenement script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- tenement
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  define BUF_SIZE 128

**Expected:** The script's inputs and assumptions match the target.

### exploitation: tenement

Run the documented tenement script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

#define BUF_SIZE 128

const char *msg = "Welcome to another quality problem. PPP is a big fan of being fair and reasonable.\n"
  "We've therefore constructed this problem to exemplify those two qualities. The flag to\n"
  "this problem has been fairly placed, but we have implemented reasonable protections\n"
  "to overcome and hoops for you to jump through in order to retrieve said flag. If you\n"
  "find this acceptable, please type \"YES\" and we can continue.\n";

int init_seccomp() {
  int rc;

  scmp_filter_ctx ctx = seccomp_init(SCMP_ACT_KILL);
  if (ctx == NULL)
    goto out;

  rc = seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(read), 0);
  if (rc  0x4000 || ((st.addr - st.mapped_addr) > 0x4000)) {
      munmap(st.mapped_addr, st.key_len);
      continue;
    }

    for (st.i = 0; st.i < st.key_len; st.i++) 
      ((char *) st.mapped_addr)[st.i] = ((char *) st.stmp)[st.i];

    if (mprotect(st.mapped_addr, st.key_len, PROT_READ) != 0) {
      munmap(st.mapped_addr, st.key_len);
      continue;
    }

    break;
  }

    json_decref(st.addrs);
    json_decref(st.tmp);
    json_decref(st.json);
    memset(st.stmp, 42, st.key_len);
    free(st.stmp);
    memset(&st, 42, sizeof(st));
    return 0;
}

void run_vuln(void) {
  char buf[BUF_SIZE];
  write(STDOUT_FILENO, msg, strlen(msg));
  read(STDIN_FILENO, buf, BUF_SIZE);
  (* (void(*)()) buf)();
}

int main(int argc, char **argv) {
  srand(time(NULL));

  if (argc != 2) {
    fprintf(stderr, "Usage: ./tenement CONFIG\n");
    return -1;
  }

  if (load_key(argv[1]) < 0)
    return -1;

  if (init_seccomp() < 0)
    return -1;

  run_vuln();
  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `pwning/plaidctf2014`
- Path: `pwnables/tenement/tenement.c`
- Commit: `1bf225f52a6501dac74044b176df39538de34c43`
- URL: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/pwnables/tenement/tenement.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

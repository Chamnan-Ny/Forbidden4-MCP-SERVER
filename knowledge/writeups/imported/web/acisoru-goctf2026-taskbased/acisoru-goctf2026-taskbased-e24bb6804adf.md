# attested runner

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7EF0BED522EABDAE`
> Repository: acisoru/GoCTF2026-TaskBased
> Original path: web/spectral_archive/deploy/app/attested-runner.c
> Source: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/web/spectral_archive/deploy/app/attested-runner.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** GoCTF 2026 TaskBased
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  include  include

## Concept

define _GNU_SOURCE include  include  include  include  include

## Objective

Use the documented attested runner script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- attested runner
- web_exploitation

## Tools

file, openssl

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: attested runner

Run the documented attested runner script with challenge-specific values.

```c
// gcc -Wall -Wextra -Werror -o attested-runner attested-runner.c -lcrypto

#define _GNU_SOURCE
#include 
#include 
#include 
#include 
#include 

extern const char *PUBLIC_KEY_PEM;

static int read_file(const char *path, unsigned char **data, size_t *len)
{
  FILE *f;
  long sz;
  unsigned char *buf;

  f = fopen(path, "rb");
  if (!f)
  {
    perror("fopen");
    return 0;
  }

  if (fseek(f, 0, SEEK_END) != 0)
  {
    perror("fseek");
    fclose(f);
    return 0;
  }

  sz = ftell(f);
  if (sz  \n", argv[0]);
    return 1;
  }

  if (!read_file(argv[1], &file_data, &file_len))
  {
    fprintf(stderr, "failed to read script\n");
    return 1;
  }

  if (!read_file(argv[2], &sig_data, &sig_len))
  {
    fprintf(stderr, "failed to read signature\n");
    free(file_data);
    return 1;
  }

  pkey = load_public_key();
  if (!pkey)
  {
    free(file_data);
    free(sig_data);
    return 1;
  }

  verified = verify_signature(pkey, file_data, file_len, sig_data, sig_len);

  EVP_PKEY_free(pkey);
  free(file_data);
  free(sig_data);

  if (!verified)
  {
    fprintf(stderr, "verification failed\n");
    return 1;
  }

  newargv[0] = argv[1];
  newargv[1] = NULL;

  uid_t euid = geteuid();
  if (setresuid(euid, euid, euid) < 0)
  {
    perror("setresuid");
    return 1;
  }

  usleep(500000);

  char *clean_envp[] = { NULL };
  execve(argv[1], newargv, clean_envp);

  perror("execve");
  return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/GoCTF2026-TaskBased`
- Path: `web/spectral_archive/deploy/app/attested-runner.c`
- Commit: `c9086f7e926761c9576436b6ec667acb38d60515`
- URL: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/web/spectral_archive/deploy/app/attested-runner.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

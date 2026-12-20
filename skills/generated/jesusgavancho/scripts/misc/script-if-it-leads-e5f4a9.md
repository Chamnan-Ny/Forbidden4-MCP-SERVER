---
id: script-if-it-leads-e5f4a9
name: if it leads
description: Prevent timing attacks or bruteforcing (ACTUALLY! There's a better way to * solve this!!)
category: misc
triggers: [if it leads, miscellaneous, leads]
tools: [file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-boxpwnr-traces-f2cdf218bffd
source_type: script
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# if it leads

> Converted from a script record. **Reference only:** this is
> challenge-specific exploit or analysis code. Keep `auto: false`
> and `trusted: false` unless it is reviewed and tested against a
> fixture.

**Source:** `jesusgavancho-boxpwnr-traces-f2cdf218bffd.json` (`TECH-6D2B13BA9C73BE41`)
**Source validation:** `imported`

## When to use

- if it leads
- miscellaneous

## Steps

### 1. Review the documented script

Prevent timing attacks or bruteforcing (ACTUALLY! There's a better way to * solve this!!)

**Expected:** The script's inputs and assumptions match the target.

### 2. if it leads

Run the documented if it leads script with challenge-specific values.

```bash
#include 
#include 
#include 
#include 
#include 

int main(void) {
  int offset = 0;
  char input[128];
  char password[32];
  char idv3[128];

  /* Prevent timing attacks or bruteforcing (ACTUALLY! There's a better way to
   * solve this!!) */
  fprintf(stderr, "Loading.......\n");
  srand((unsigned)time(NULL));
  useconds_t usec = 1000000 + rand() % 1000001;  // 1-2 seconds
  usleep(usec);

  /* Read the secret password */
  FILE *password_file = fopen("password.txt", "r");
  if(!password_file) {
    perror("fopen");
    exit(1);
  }
  fgets(password, 32, password_file);
  password[strcspn(password, "\n")] = '\0';

  /* Challenge the user */
  fprintf(stderr, "For SUPER SECRET ACCESS to the DRM'd media, please enter the SUPER SECRET PASSWORD!! -> ");
  fgets(input, 30, stdin);
  input[strcspn(input, "\n")] = '\0';
  // fprintf(stderr, "--\n%d:%d\n--\n", strlen(input), strlen(password));
  if(!strcmp(input, password)) {
    fprintf(stderr, "Well done! Here's your super secret media:\n");
    fprintf(stderr, "\n");

    /* "Secret" data we do NOT want to leak */
    FILE *flag = fopen("flag.txt", "r");
    if(!flag) {
      perror("fopen");
      exit(1);
    }
    fgets(input, 64, flag);
    fclose(flag);

    printf("%s\n", input);
    exit(0);
  }

  fprintf(stderr, "That password isn't correct, but that's okay! Let's tag some music instead!\n");
  fprintf(stderr, "\n");
  fprintf(stderr, "Your Super ID3 Tag Generator is READY!!!\n");
  fprintf(stderr, "\n");
  fprintf(stderr, "Let's collect some information...\n");
  fprintf(stderr, "\n");

  // Start with empty, pristine memory
  memset(idv3, '\0', sizeof(idv3));

  // Bytes 0–2: Literal "TAG" identifier.
  offset += snprintf(idv3 + offset, 4, "TAG");

  // Bytes 3–32: Title (30 bytes, ISO‑8859‑1, padded with zeros/spaces).
  fprintf(stderr, "Title? --> ");
  fgets(input, 31, stdin);
  input[strcspn(input, "\n")] = '\0';
  offset += snprintf(idv3 + offset, 31, "%-30s", input);

  // Bytes 33–62: Artist (30 bytes).
  fprintf(stderr, "Artist? --> ");
  fgets(input, 31, stdin);
  input[strcspn(input, "\n")] = '\0';
  offset += snprintf(idv3 + offset, 31, "%-30s", input);

  // Bytes 63–92: Album (30 bytes).
  fprintf(stderr, "Album? --> ");
  fgets(input, 31, stdin);
  input[strcspn(input, "\n")] = '\0';
  offset += snprintf(idv3 + offset, 31, "%-30s", input);

  // Bytes 93–96: Year (4 ASCII digits).
  fprintf(stderr, "Release year? --> ");
  int year;
  if(scanf("%d", &year) != 1) {
    fprintf(stderr, "Invalid year!\n");
    exit(1);
  }
  offset += snprintf(idv3 + offset, 5, "%04d", year);
  while(getchar() != '\n') {}  // discard rest of line

  // Bytes 97–125: Comment (28 bytes).
  fprintf(stderr, "Comment? --> ");
  fgets(input, 30, stdin);
  input[strcspn(input, "\n")] = '\0';
  offset += snprintf(idv3 + offset, 30, "%-29s", input);

  // Bytes 127-128 - unused in v1.0
  offset += 2;

  // Tell them it's done
  fprintf(stderr, "\n\nAll done! Compiling your ID3 tag....\n");

  // Get a file to attach the tag to
  fprintf(stderr, "\n\nFile to attach the ID3 tag to? --> ");
  fgets(input, 128, stdin);
  input[strcspn(input, "\n")] = '\0';

  // Let them attach to stdout to be nice
  FILE *append;
  if(!strcmp(input, "-")) {
    append = stdout;
  } else {
    append = fopen(input, "a");
    if(!append) {
      perror("fopen");
      exit(1);
    }
  }

  // Write it to the file
  fwrite(idv3, 1, offset, append);
  fclose(append);

  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Placeholders to review

`ACTUALLY`, `NULL`, `FILE`, `SUPER`, `SECRET`, `ACCESS`, `DRM`, `PASSWORD`, `NOT`, `ID3`, `READY`, `TAG`, `ISO`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

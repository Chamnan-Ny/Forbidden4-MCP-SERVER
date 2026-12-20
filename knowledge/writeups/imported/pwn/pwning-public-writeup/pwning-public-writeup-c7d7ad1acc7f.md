# SuperFTP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3F8C4B63956750F`
> Repository: pwning/public-writeup
> Original path: codegate2018/SuperFTP/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/SuperFTP/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Codegate 2018
**Difficulty:** 

## Description

SuperFTP implements a fake file downloading service with no real download functionality. The supported actions are: 1. Create an account 1. Login (trivial stack buffer overflow when reading username/password) 1. Download file 1. Secret admin menu, available if you login with admin/P3ssw0rd 1. Download file 1. (other irrelevant items) Unfortunately, the program has stack canaries and PIE, which need to be bypassed before exploiting the trivial buffer overflow. Looking at the difference between the admin/regular version, we see that they are similar g_url is populated as follows: The process_url function looks like this: The bug is that process_url does not terminate at the end of the string when looking for the next slash. The stack layout of the admin download function looks like: If url_buf doesn't contain any slashes, and byte 1 of the stack canary is a slash (byte 0 of a canary is alw

## Concept

SuperFTP implements a fake file downloading service with no real download functionality. The supported actions are: 1. Create an account 1. Login (trivial stack buffer overflow when reading username/password) 1. Download file 1. Secret admin menu, available if you login with admin/P3ssw0rd 1. Download file 1. (other irrelevant items) Unfortunately, the program has stack canaries and PIE, which need to be bypassed before exploiting the trivial buffer overflow. Looking at the difference between the admin/regular version, we see that they are similar g_url is populated as follows: The process_url function looks like this: The bug is that process_url does not terminate at the end of the string when looking for the next slash. The stack layout of the admin download function looks like: If url_buf doesn't contain any slashes, and byte 1 of the stack canary is a slash (byte 0 of a canary is alw

## Objective

Reproduce the documented solution for SuperFTP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SuperFTP - Pwnable Challenge
- SuperFTP - Pwnable Challenge (command 2)
- SuperFTP - Pwnable Challenge (command 3)

## Tools

file

## Phases

### analysis: SuperFTP - Pwnable Challenge

SuperFTP implements a fake file downloading service with no real download functionality. The supported actions are: 1. Create an account 1. Login (trivial stack buffer overflow when reading username/password) 1. Download file 1. Secret admin menu, available if you login with admin/P3ssw0rd 1. Download file 1. (other irrelevant items) Unfortunately, the program has stack canaries and PIE, which need to be bypassed before exploiting the trivial buffer overflow. Looking at the difference between th

Documented artifact:
// Non-admin version:
g_url = malloc(...);  // at program startup
std::reverse(input_url.begin(), input_url.end());
strcpy(g_url, input_url.c_str());
process_url();
string result(g_url);
std::reverse(result.begin(), result.end());
// print result

// Admin version:
char totally_random_stack_buf[1024];
g_url = &totally_random_stack_buf;
std::reverse(input_url.begin(), input_url.end());
strcpy(g_url, input_url.c_str());
process_url();
string result(g_url);
std::reverse(result.begin(), result.end());
// print result

**Expected:** we see that they are similar g_url is populated as follows: The process_url function looks like this: The bug is that process_url does not terminate at the end of the string when looking for the next slash.

### analysis: SuperFTP - Pwnable Challenge (command 2)

SuperFTP implements a fake file downloading service with no real download functionality. The supported actions are: 1. Create an account 1. Login (trivial stack buffer overflow when reading username/password) 1. Download file 1. Secret admin menu, available if you login with admin/P3ssw0rd 1. Download file 1. (other irrelevant items) Unfortunately, the program has stack canaries and PIE, which need to be bypassed before exploiting the trivial buffer overflow. Looking at the difference between th

Documented artifact:
void process_url() {
  some_list indices;
  for (int i = 0; i < g_url.size(); ++i) {
    if (memcmp(g_url + i, "/../", 4) == 0) {
      indices.insert(i);
    }
  }
  if (!indices.empty()) {
    int index = indices.first();
    int next_slash = index + 4;
    while (g_url[next_slash] != '/') {  // no null check
      ++next_slash;
    }
    for (int i = 1; i <= index; ++i) {
      g_url[next_slash - i] = g_url[index - i];
    }
    g_url += next_slash - index;
    process_url();
  }
}

**Expected:** we see that they are similar g_url is populated as follows: The process_url function looks like this: The bug is that process_url does not terminate at the end of the string when looking for the next slash.

### analysis: SuperFTP - Pwnable Challenge (command 3)

SuperFTP implements a fake file downloading service with no real download functionality. The supported actions are: 1. Create an account 1. Login (trivial stack buffer overflow when reading username/password) 1. Download file 1. Secret admin menu, available if you login with admin/P3ssw0rd 1. Download file 1. (other irrelevant items) Unfortunately, the program has stack canaries and PIE, which need to be bypassed before exploiting the trivial buffer overflow. Looking at the difference between th

```c
char url_buf[1024];
uint32_t stack_canary;
uint32_t saved_ebx;  // contains address of GOT (binary is PIE)
```

**Expected:** we see that they are similar g_url is populated as follows: The process_url function looks like this: The bug is that process_url does not terminate at the end of the string when looking for the next slash.

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2018/SuperFTP/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/SuperFTP/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

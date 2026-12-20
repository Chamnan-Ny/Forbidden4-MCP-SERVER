# nanana (pwn, web 200)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-187159CD3ECAAE30`
> Repository: pwning/public-writeup
> Original path: hitcon2015/web200-nanana/writeup.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/web200-nanana/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Hitcon 2015
**Difficulty:** 

## Description

Reversing the binary, we see that it is using a CGI libary (which we could not find the binary for). A library function is called to initialize a password in a global buffer. The get parameters username, password, job, and action are then copied into buffers on the stack. The copies are performed via: This is both a stack buffer overflow and format string vulnerability. Back in the main function, the password is compared against the global buffer, and if it matches, a do_job function from the CGI library is called.

## Concept

Reversing the binary, we see that it is using a CGI libary (which we could not find the binary for). A library function is called to initialize a password in a global buffer. The get parameters username, password, job, and action are then copied into buffers on the stack. The copies are performed via: This is both a stack buffer overflow and format string vulnerability. Back in the main function, the password is compared against the global buffer, and if it matches, a do_job function from the CGI library is called.

## Objective

Reproduce the documented solution for nanana (pwn, web 200) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The bugs
- The bugs (command 2)

## Tools

file

## Phases

### analysis: The bugs

Reversing the binary, we see that it is using a CGI libary (which we could not find the binary for). A library function is called to initialize a password in a global buffer. The get parameters username, password, job, and action are then copied into buffers on the stack. The copies are performed via: This is both a stack buffer overflow and format string vulnerability. Back in the main function, the password is compared against the global buffer, and if it matches, a do_job function from the CG

```c
void get_params(char *username_buf, char *password_buf, char *job_buf, char *action_buf) {
  char *username = CGI_GET("username");
  if (username) {
    sprintf(username_buf, username);
    char *password = <REDACTED_SECRET>"password");
    if (password) {
      // same for job, action
    }
  }
}
```

**Expected:** we see that it is using a CGI libary (which we could not find the binary for).

### analysis: The bugs (command 2)

Reversing the binary, we see that it is using a CGI libary (which we could not find the binary for). A library function is called to initialize a password in a global buffer. The get parameters username, password, job, and action are then copied into buffers on the stack. The copies are performed via: This is both a stack buffer overflow and format string vulnerability. Back in the main function, the password is compared against the global buffer, and if it matches, a do_job function from the CG

```c
if (strcmp(password_buf, g_password) == 0) {
  do_job(username_buf, action_buf, job_buf);
  system("cat fake-flag");
  return 0;
} else {
  puts("Auth Failed");
  return -1
}
```

**Expected:** we see that it is using a CGI libary (which we could not find the binary for).

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2015/web200-nanana/writeup.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/web200-nanana/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

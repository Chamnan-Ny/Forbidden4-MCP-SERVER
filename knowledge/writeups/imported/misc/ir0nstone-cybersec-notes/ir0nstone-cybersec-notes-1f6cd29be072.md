# A Basic Kernel Interaction Challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-89692F33E88ED73C`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/kernel/a-basic-kernel-interaction-challenge.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/kernel/a-basic-kernel-interaction-challenge.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

We're going to create a really basic authentication module that allows you to read the flag if you input the correct password. Here is the relevant code: If we attempt to read() from the device, it checks the authenticated flag to see if it can return us the flag. If not, it sends back FAIL: Not Authenticated!. In order to update authenticated, we have to write() to the kernel module. What we attempt to write it compared to p4ssw0rd. If it's not equal, nothing happens. If it is, authenticated is updated and the next time we read() it'll return the flag!

## Concept

We're going to create a really basic authentication module that allows you to read the flag if you input the correct password. Here is the relevant code: If we attempt to read() from the device, it checks the authenticated flag to see if it can return us the flag. If not, it sends back FAIL: Not Authenticated!. In order to update authenticated, we have to write() to the kernel module. What we attempt to write it compared to p4ssw0rd. If it's not equal, nothing happens. If it is, authenticated is updated and the next time we read() it'll return the flag!

## Objective

Reproduce the documented solution for A Basic Kernel Interaction Challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Module
- Interacting
- Interacting (command 2)
- Interacting (command 3)

## Tools

file

## Phases

### analysis: The Module

We're going to create a really basic authentication module that allows you to read the flag if you input the correct password. Here is the relevant code: If we attempt to read() from the device, it checks the authenticated flag to see if it can return us the flag. If not, it sends back FAIL: Not Authenticated!. In order to update authenticated, we have to write() to the kernel module. What we attempt to write it compared to p4ssw0rd. If it's not equal, nothing happens. If it is, authenticated is

```c
#define PASSWORD    "p4ssw0rd"
#define FLAG        "<REDACTED_FLAG>"
#define FAIL        "FAIL: Not Authenticated!"

static int authenticated = 0;

static ssize_t auth_read(struct file *filp, char __user *buf, size_t len, loff_t *off) {
    printk(KERN_ALERT "[Auth] Attempting to read flag...");

    if (authenticated) {
        copy_to_user(buf, FLAG, sizeof(FLAG));      // ignoring `len` here
        return 1;
    }

    copy_to_user(buf, FAIL, sizeof(FAIL));
    return 0;
}

static ssize_t auth_write(struct file *filp, const char __user *buf, size_t count, loff_t *f_pos) {
    char password_attempt[20];

    printk(KERN_ALERT "[Auth] Reading password from user...");

    copy_from_user(password_attempt, buf, count);

    if (!strcmp(password_attempt, PASSWORD)) {
        printk(KERN_ALERT "[Auth] Password correct!");
        authenticated = 1;
        return 1;
    }

    printk(KERN_ALERT "[Auth] Password incorrect!");

    return 0;
}
```

**Expected:** return us the flag.

**Fallback:** If not, it sends back FAIL: Not Authenticated!.

### analysis: Interacting

Let's first try and interact with the kernel by reading from it. {% hint style="info" %} Make sure you sudo chmod 666 /dev/authentication! {% endhint %} We'll start by opening the device and reading from it. {% hint style="info" %} Note that in the module source code, the length of read() is completely disregarded, so we could make it any number at all! Try switching it to 1 and you'll see. {% endhint %} After compiling, we get that we are not authenticated: $ ./exploit FAIL: Not Authenticated!

```c
int fd = open("/dev/authentication", O_RDWR);

char buffer[20];
read(fd, buffer, 20);
printf("%s\n", buffer);
```

### analysis: Interacting (command 2)

Let's first try and interact with the kernel by reading from it. {% hint style="info" %} Make sure you sudo chmod 666 /dev/authentication! {% endhint %} We'll start by opening the device and reading from it. {% hint style="info" %} Note that in the module source code, the length of read() is completely disregarded, so we could make it any number at all! Try switching it to 1 and you'll see. {% endhint %} After compiling, we get that we are not authenticated: $ ./exploit FAIL: Not Authenticated!

```c
write(fd, "p4ssw0rd\0", 9);

read(fd, buffer, 20);
printf("%s\n", buffer);
```

### analysis: Interacting (command 3)

Let's first try and interact with the kernel by reading from it. {% hint style="info" %} Make sure you sudo chmod 666 /dev/authentication! {% endhint %} We'll start by opening the device and reading from it. {% hint style="info" %} Note that in the module source code, the length of read() is completely disregarded, so we could make it any number at all! Try switching it to 1 and you'll see. {% endhint %} After compiling, we get that we are not authenticated: $ ./exploit FAIL: Not Authenticated!

```bash
./exploit
FAIL: Not Authenticated!
<REDACTED_FLAG>
```

### analysis: Final Code

{% file src="../../.gitbook/assets/basic_interaction (1).zip" %} The Source Code {% endfile %}

```c
#include 
#include 
#include 
#include 
#include 

int main() {
    int fd = open("/dev/authentication", O_RDWR);

    char buffer[20];
    read(fd, buffer, 1);
    printf("%s\n", buffer);

    write(fd, "p4ssw0rd", 8);

    read(fd, buffer, 20);
    printf("%s\n", buffer);
}
```

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/kernel/a-basic-kernel-interaction-challenge.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/kernel/a-basic-kernel-interaction-challenge.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

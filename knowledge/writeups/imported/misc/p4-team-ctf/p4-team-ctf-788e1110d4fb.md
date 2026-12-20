# babyshell [242 points] (38 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-670349D3BFD5CA54`
> Repository: p4-team/ctf
> Original path: 2020-11-20-dragonctf/babyshell/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-11-20-dragonctf/babyshell/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2020 11 20 Dragonctf
**Difficulty:** 

## Description

We found ourselves with a qemu image, which after quick google, can be unpacked with a simple lz4 initramfs.release.img.lz4 | cpio -i. There we can inspect /init Interesting parts being /bin/server. /bin/cttyhack turned out to be regular cttyhack. Also, entire file system is read-only mount -o remount,ro /

## Concept

We found ourselves with a qemu image, which after quick google, can be unpacked with a simple lz4 initramfs.release.img.lz4 | cpio -i. There we can inspect /init Interesting parts being /bin/server. /bin/cttyhack turned out to be regular cttyhack. Also, entire file system is read-only mount -o remount,ro /

## Objective

Reproduce the documented solution for babyshell [242 points] (38 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 0: research
- Part 1: inspecting the binary
- Part 1: inspecting the binary (command 2)

## Tools

netcat, pwntools, file, openssl, ghidra, git

## Phases

### analysis: Part 0: research

We found ourselves with a qemu image, which after quick google, can be unpacked with a simple lz4 initramfs.release.img.lz4 | cpio -i. There we can inspect /init Interesting parts being /bin/server. /bin/cttyhack turned out to be regular cttyhack. Also, entire file system is read-only mount -o remount,ro /

```bash
#! /bin/sh
mount -t devtmpfs dev /dev
mount -t proc proc /proc
mount -t sysfs sysfs /sys

sysctl -w user.max_user_namespaces=0
ip link set up dev lo
adduser -D -s /bin/sh -u 1000 user

mount -o remount,ro /

/bin/server
setsid /bin/cttyhack login -f user

poweroff -d 1 -n -f
```

### analysis: Part 1: inspecting the binary

A quick glance in ghidra showed that binary starts SSL server and binds on 127.0.0.1:4433: The handler functions looks something like this: So, we just need to open SSL connection to the server and we get the flag? Should be easy...

```c
init_openssl();
  ssl_ctx = create_context();
  configure_context(ssl_ctx);
  socket = create_socket();
  while( true ) {
    addr = 0x10;

    // stack string '\ntset'
    local_16 = 0x74736574;
    local_12 = 10;

    status = accept(socket, &sockaddr, &addr);
    if (status < 0)
        break;

    ssl_con = SSL_new(ssl_ctx);
    SSL_set_fd(ssl_con,status);
    status = SSL_accept(ssl_con);
    if (status < 1) {
      ERR_print_errors_fp(stderr);
    }
    else {
      handler(ssl_con);
    }
    SSL_shutdown(ssl_con);
    SSL_free(ssl_con);
    close(status);
  }
```

**Expected:** showed that binary starts SSL server and binds on 127.

### analysis: Part 1: inspecting the binary (command 2)

A quick glance in ghidra showed that binary starts SSL server and binds on 127.0.0.1:4433: The handler functions looks something like this: So, we just need to open SSL connection to the server and we get the flag? Should be easy...

```c
// this value is NOT seeded!
  int not_rand_val = rand();
  snprintf(buf,0x7f,"%d\n", not_rand_val);
  int buf_len = strlen(buf);
  SSL_write(ssl,buf, buf_len);
  SSL_read(ssl,buf,0x80);
  buf_to_int = atoi(buf);
  if (not_rand_val == buf_to_int) {
    char* flag = get_flag();
    int flag_len = strlen(flag);
    SSL_write(ssl, flag, flag_len);
  }
```

**Expected:** showed that binary starts SSL server and binds on 127.

## Source

- Repository: `p4-team/ctf`
- Path: `2020-11-20-dragonctf/babyshell/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-11-20-dragonctf/babyshell/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

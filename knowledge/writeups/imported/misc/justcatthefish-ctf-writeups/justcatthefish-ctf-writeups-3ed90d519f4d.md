# babyfile

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-688CAE9F59265367`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-11-12-SECCONQuals/babyfile/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/babyfile/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2022 11 12 SECCONQuals
**Difficulty:** 

## Description

In this challenge we received both the binary and its source code: We can see here that we can do one of three things: execute a fflush(fp) or overwrite some offsets in the allocated FILE* structure or exit the program. So this challenge is about exploitin the glibc's file structure vtable pointer. Since the glibc used (2.31 from ubuntu 20.04, which we received in the task zip) has checks for the vtable field, whether it lies in a special glibc section that contains the file vtable entries, we can't set vtable to arbitrary address. Actually, an additional difficulty for that would be the fact that the binary has full PIE and we do not have any information leak, so we do not know the pointers

## Concept

In this challenge we received both the binary and its source code: We can see here that we can do one of three things: execute a fflush(fp) or overwrite some offsets in the allocated FILE* structure or exit the program. So this challenge is about exploitin the glibc's file structure vtable pointer. Since the glibc used (2.31 from ubuntu 20.04, which we received in the task zip) has checks for the vtable field, whether it lies in a special glibc section that contains the file vtable entries, we can't set vtable to arbitrary address. Actually, an additional difficulty for that would be the fact that the binary has full PIE and we do not have any information leak, so we do not know the pointers

## Objective

Reproduce the documented solution for babyfile and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Babyfile task
- Writeup
- Writeup (command 2)
- Writeup (command 3)

## Tools

netcat, python, pwntools, gdb, checksec, file

## Phases

### analysis: Babyfile task

Description:

Documented artifact:
Play with FILE structure!!

nc babyfile.seccon.games 3157

babyfile.tar.gz 5b87765ce146086ac72f873bd2f3104db64a57d1

### analysis: Writeup

In this challenge we received both the binary and its source code: We can see here that we can do one of three things: execute a fflush(fp) or overwrite some offsets in the allocated FILE* structure or exit the program. So this challenge is about exploitin the glibc's file structure vtable pointer. Since the glibc used (2.31 from ubuntu 20.04, which we received in the task zip) has checks for the vtable field, whether it lies in a special glibc section that contains the file vtable entries, we c

```c
#include 
#include 
#include 

static int menu(void);
static int getnline(char *buf, int size);
static int getint(void);

#define write_str(s) write(STDOUT_FILENO, s, sizeof(s)-1)

int main(void){
	FILE *fp;

	alarm(30);

	write_str("Play with FILE structure\n");

	if(!(fp = fopen("/dev/null", "r"))){
		write_str("Open error");
		return -1;
	}
	fp->_wide_data = NULL;

	for(;;){
		switch(menu()){
			case 0:
				goto END;
			case 1:
				fflush(fp);
				break;
			case 2:
				{
					unsigned char ofs;
					write_str("offset: ");
					if((ofs = getint()) & 0x80)
						ofs |= 0x40;
					write_str("value: ");
					((char*)fp)[ofs] = getint();
				}
				break;
		}
		write_str("Done.\n");
	}

END:
	write_str("Bye!");
	_exit(0);
}

static int menu(void){
	write_str("\nMENU\n"
			"1. Flush\n"
			"2. Trick\n"
			"0. Exit\n"
			"> ");

	return getint();
}

static int getnline(char *buf, int size){
	int len;

	if(size <= 0 || (len = read(STDIN_FILENO, buf, size-1)) <= 0)
		return -1;

	if(buf[len-1]=='\n')
		len--;
	buf[len] = '\0';

	return len;
}

static int getint(void){
	char buf[0x10] = {};

	getnline(buf, sizeof(buf));
	return atoi(buf);
}
```

**Expected:** dc@ubuntu:~/seccon2022quals/pwn_babyfile/babyfile$ pwn checksec chall
[*] '/home/dc/seccon2022quals/pwn_babyfile/babyfile/chall'
    Arch:     amd64-64-little
    RELRO:    Full RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      PIE enabled
...
root@CTF-ubuntu-s-1vcpu-1gb-intel-sgp1-01:~# python3 solv.py REMOTE I=1
[+] Opening connection to babyfile.seccon.games on port 3157: Done
Overwriting last vtable byte with = 0x88 to set fp.file->_IO_buf_base/end
Overwriting last vtable byte with = 0x60, to set all _IO_{read,write,buf,*} ptrs
Fixing vtable to its correct value
VTABLE PTR: 0x7f7b9041ef60
LIBC BASE : 0x7f7b90236000
HEAP BASE: 0x563ac6ddd000
FILE ADDR: 0x563ac6ddd2a0
GADGET EA: 0x7f7b90319b01
WRITE TO: 0x7f7b90424e48
[*] Switching to interactive mode
<REDACTED_FLAG>
[*] Got EOF while reading in interactive

### analysis: Writeup (command 2)

In this challenge we received both the binary and its source code: We can see here that we can do one of three things: execute a fflush(fp) or overwrite some offsets in the allocated FILE* structure or exit the program. So this challenge is about exploitin the glibc's file structure vtable pointer. Since the glibc used (2.31 from ubuntu 20.04, which we received in the task zip) has checks for the vtable field, whether it lies in a special glibc section that contains the file vtable entries, we c

Documented artifact:
# Break after fopen
breakrva 0x1268
continue
# set useful variables
set $ff=(struct _IO_FILE_plus*)$rax
set $f=(FILE*)$rax
set $vt=((struct _IO_FILE_plus*)$rax)->vtable
# And aliases to dereference them
alias ff=p *$f
alias fff=p *$ff
alias vt=p *$vt

**Expected:** dc@ubuntu:~/seccon2022quals/pwn_babyfile/babyfile$ pwn checksec chall
[*] '/home/dc/seccon2022quals/pwn_babyfile/babyfile/chall'
    Arch:     amd64-64-little
    RELRO:    Full RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      PIE enabled
...
root@CTF-ubuntu-s-1vcpu-1gb-intel-sgp1-01:~# python3 solv.py REMOTE I=1
[+] Opening connection to babyfile.seccon.games on port 3157: Done
Overwriting last vtable byte with = 0x88 to set fp.file->_IO_buf_base/end
Overwriting last vtable byte with = 0x60, to set all _IO_{read,write,buf,*} ptrs
Fixing vtable to its correct value
VTABLE PTR: 0x7f7b9041ef60
LIBC BASE : 0x7f7b90236000
HEAP BASE: 0x563ac6ddd000
FILE ADDR: 0x563ac6ddd2a0
GADGET EA: 0x7f7b90319b01
WRITE TO: 0x7f7b90424e48
[*] Switching to interactive mode
<REDACTED_FLAG>
[*] Got EOF while reading in interactive

### analysis: Writeup (command 3)

In this challenge we received both the binary and its source code: We can see here that we can do one of three things: execute a fflush(fp) or overwrite some offsets in the allocated FILE* structure or exit the program. So this challenge is about exploitin the glibc's file structure vtable pointer. Since the glibc used (2.31 from ubuntu 20.04, which we received in the task zip) has checks for the vtable field, whether it lies in a special glibc section that contains the file vtable entries, we c

```bash
pwndbg> fff
$1 = {
  file = {
    _flags = -72539000,
    _IO_read_ptr = 0x0,
    _IO_read_end = 0x0,
    _IO_read_base = 0x0,
    _IO_write_base = 0x0,
    _IO_write_ptr = 0x0,
    _IO_write_end = 0x0,
    _IO_buf_base = 0x0,
    _IO_buf_end = 0x0,
    _IO_save_base = 0x0,
    _IO_backup_base = 0x0,
    _IO_save_end = 0x0,
    _markers = 0x0,
    _chain = 0x7fa6d0dbd5c0 ,
    _fileno = 3,
    _flags2 = 0,
    _old_offset = 0,
    _cur_column = 0,
    _vtable_offset = 0 '\000',
    _shortbuf = "",
    _lock = 0x5579be07c380,
    _offset = -1,
    _codecvt = 0x0,
    _wide_data = 0x5579be07c390,
    _freeres_list = 0x0,
    _freeres_buf = 0x0,
    __pad5 = 0,
    _mode = 0,
    _unused2 = '\000' 
  },
  vtable = 0x7fa6d0db94a0 
}
```

**Expected:** dc@ubuntu:~/seccon2022quals/pwn_babyfile/babyfile$ pwn checksec chall
[*] '/home/dc/seccon2022quals/pwn_babyfile/babyfile/chall'
    Arch:     amd64-64-little
    RELRO:    Full RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      PIE enabled
...
root@CTF-ubuntu-s-1vcpu-1gb-intel-sgp1-01:~# python3 solv.py REMOTE I=1
[+] Opening connection to babyfile.seccon.games on port 3157: Done
Overwriting last vtable byte with = 0x88 to set fp.file->_IO_buf_base/end
Overwriting last vtable byte with = 0x60, to set all _IO_{read,write,buf,*} ptrs
Fixing vtable to its correct value
VTABLE PTR: 0x7f7b9041ef60
LIBC BASE : 0x7f7b90236000
HEAP BASE: 0x563ac6ddd000
FILE ADDR: 0x563ac6ddd2a0
GADGET EA: 0x7f7b90319b01
WRITE TO: 0x7f7b90424e48
[*] Switching to interactive mode
<REDACTED_FLAG>
[*] Got EOF while reading in interactive

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-11-12-SECCONQuals/babyfile/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/babyfile/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

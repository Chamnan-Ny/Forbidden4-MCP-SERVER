# template

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B0179002375BDC1F`
> Repository: SECCON/SECCON_Beginners_CTF_2025
> Original path: pwnable/TimeOfControl/files_GoogleDrive/files/template/exploit.c
> Source: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/pwnable/TimeOfControl/files_GoogleDrive/files/template/exploit.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SECCON Beginners CTF 2025
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  include  include  include  include  define CTF4b_IOCTL_SEEK 0x4B001 define CTF4b_IOCTL_READ 0x4B010 define CTF4b_IOCTL_WRITE 0x4B100 define CTF4b_MSG_MAX_SIZE 0x100 define CTF4b_DEV_NAME "ctf4b" define uint8_t unsigned char

## Concept

include  include  include  include  include  include  include  include  include  include  include  include  define CTF4b_IOCTL_SEEK 0x4B001 define CTF4b_IOCTL_READ 0x4B010 define CTF4b_IOCTL_WRITE 0x4B100 define CTF4b_MSG_MAX_SIZE 0x100 define CTF4b_DEV_NAME "ctf4b" define uint8_t unsigned char

## Objective

Use the documented template script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- template
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  include  include  include  include  define CTF4b_IOCTL_SEEK 0x4B001 define CTF4b_IOCTL_READ 0x4B010 define CTF4b_IOCTL_WRITE 0x4B100 define CTF4b_MSG_MAX_SIZE 0x100 define CTF4b_DEV_NAME "ctf4b" define uint8_t unsigned char

**Expected:** The script's inputs and assumptions match the target.

### exploitation: template

Run the documented template script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define CTF4b_IOCTL_SEEK 0x4B001
#define CTF4b_IOCTL_READ 0x4B010
#define CTF4b_IOCTL_WRITE 0x4B100
#define CTF4b_MSG_MAX_SIZE 0x100
#define CTF4b_DEV_NAME "ctf4b"
#define uint8_t unsigned char

struct ctf4b_request {
	char* buf;
	uint8_t size;
};

int fd;

void panic(const char *msg) {
    perror(msg);
    _exit(1);
}

int main() {
    fd = open("/dev/ctf4b", O_RDWR);
    if (fd < 0) {
        panic("Failed to open device");
    }

	struct ctf4b_request req = {
		.buf = NULL,
		.size = 0x10,
	};

	char buf[16] = {0};
	req.buf = buf;
    ioctl(fd, CTF4b_IOCTL_READ, &req);
	printf("[+] Module said: %s", buf);

	memset(buf, 0, sizeof(buf));
	ioctl(fd, CTF4b_IOCTL_READ, &req);
	printf("%s\n", buf);

	printf("[+] Writing to the module...\n");
	strcpy(buf, "Hello, CTF4b!!\x00");
	ioctl(fd, CTF4b_IOCTL_SEEK, 0);
	ioctl(fd, CTF4b_IOCTL_WRITE, &req);

	char recv_buf[16] = {0};
	req.buf = recv_buf;
	req.size = strlen(buf) - 2;
	ioctl(fd, CTF4b_IOCTL_SEEK, 0);
	ioctl(fd, CTF4b_IOCTL_READ, &req);
	printf("[+] Module said: %s\n", recv_buf);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `SECCON/SECCON_Beginners_CTF_2025`
- Path: `pwnable/TimeOfControl/files_GoogleDrive/files/template/exploit.c`
- Commit: `4634eb65935a085def1c88abab2c67752d5fe822`
- URL: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/pwnable/TimeOfControl/files_GoogleDrive/files/template/exploit.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

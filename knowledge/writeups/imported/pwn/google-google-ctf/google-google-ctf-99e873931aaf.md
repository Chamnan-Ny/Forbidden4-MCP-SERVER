# Google CTF 2023 - pwn: kconcat writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D39B2DAC9E5A2A1`
> Repository: google/google-ctf
> Original path: 2023/quals/pwn-kconcat/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/pwn-kconcat/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** 2023
**Difficulty:** 

## Description

The challenge implements a custom kernel module, which has the following functionality: exposes /dev/kconcat device which a concatenation service: it can concatenate multiple text segments and read the concatenated text when you open the device, you can write text segments (via write syscall) into the device or use a predefined templates (via ioctl 0x1234) which are stored under the /etc/kconcat/message-templates/ directory there is an additional moderation feature (ioctl 0x1337) which deletes all segments (even from other devices) containing a specified "blocked" word, but this functionality only available with CAP_SYS_ADMIN The segments are stored in the following structure: The is_file fi

## Concept

The challenge implements a custom kernel module, which has the following functionality: exposes /dev/kconcat device which a concatenation service: it can concatenate multiple text segments and read the concatenated text when you open the device, you can write text segments (via write syscall) into the device or use a predefined templates (via ioctl 0x1234) which are stored under the /etc/kconcat/message-templates/ directory there is an additional moderation feature (ioctl 0x1337) which deletes all segments (even from other devices) containing a specified "blocked" word, but this functionality only available with CAP_SYS_ADMIN The segments are stored in the following structure: The is_file fi

## Objective

Reproduce the documented solution for Google CTF 2023 - pwn: kconcat writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The kernel module
- The kernel module (command 2)

## Tools

file

## Phases

### analysis: The kernel module

The challenge implements a custom kernel module, which has the following functionality: exposes /dev/kconcat device which a concatenation service: it can concatenate multiple text segments and read the concatenated text when you open the device, you can write text segments (via write syscall) into the device or use a predefined templates (via ioctl 0x1234) which are stored under the /etc/kconcat/message-templates/ directory there is an additional moderation feature (ioctl 0x1337) which deletes a

```c
#define MAX_MESSAGE_SIZE 512

struct concat_segment {
	int is_file;
	char message_or_filename[MAX_MESSAGE_SIZE];
};
```

### analysis: The kernel module (command 2)

The challenge implements a custom kernel module, which has the following functionality: exposes /dev/kconcat device which a concatenation service: it can concatenate multiple text segments and read the concatenated text when you open the device, you can write text segments (via write syscall) into the device or use a predefined templates (via ioctl 0x1234) which are stored under the /etc/kconcat/message-templates/ directory there is an additional moderation feature (ioctl 0x1337) which deletes a

```c
#define MAX_SEGMENT 10

static struct mutex global_mutex;
static struct list_head fds;

struct fd_info {
	struct list_head list;
	struct mutex lock;
	int is_admin;
	int segment_count;
	struct concat_segment *segments[MAX_SEGMENT];
};
```

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/pwn-kconcat/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/pwn-kconcat/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

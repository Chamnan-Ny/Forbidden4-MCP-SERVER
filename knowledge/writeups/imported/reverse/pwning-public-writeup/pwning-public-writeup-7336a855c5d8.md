# pwn400 heart attack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1DF00E87402964FA`
> Repository: pwning/public-writeup
> Original path: hitcon2016/pwn400-heart-attack/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/pwn400-heart-attack/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Hitcon 2016
**Difficulty:** 

## Description

Let's play Heart Attack together! nc {target_ip} 22222 (link to binary and libc)

## Concept

Let's play Heart Attack together! nc {target_ip} 22222 (link to binary and libc)

## Objective

Reproduce the documented solution for pwn400 heart attack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing
- Reversing (command 2)
- Reversing (command 3)
- Exploit

## Tools

netcat

## Phases

### analysis: Reversing

For the purpose of the exploit, the main point of interest is the chat functionality. The program implements multi person chat using a per-connection unix sockets and a shared memory section for IPC. The program allows a player send messages to other players that are connected. Messages are also logged in each process, and the log can be viewed, or individal logged messages deleted. Logs are stored in the following structure: The code for sending a message looks like: where terminate_newline is:

```cpp
struct message {
  struct message *next;
  char *text; // malloced buffer containing message text
  char dest_name[16];
  uint32_t dest_id;
  uint32_t received;
};
```

### analysis: Reversing (command 2)

For the purpose of the exploit, the main point of interest is the chat functionality. The program implements multi person chat using a per-connection unix sockets and a shared memory section for IPC. The program allows a player send messages to other players that are connected. Messages are also logged in each process, and the log can be viewed, or individal logged messages deleted. Logs are stored in the following structure: The code for sending a message looks like: where terminate_newline is:

```cpp
struct message *g_messages;

struct message *new_message(unsigned int len) {
  struct message *msg = calloc(1, *msg);
  ...
  msg->buf = calloc(1, len);
  ...
  msg->next = NULL;
  if (g_messages == NULL) {
    g_messages = msg;
  } else {
		struct message *iter;
		for (iter = g_messages; iter->next; iter = iter->next);
		iter->next = msg;
	}
	return msg;
}

void do_msg(int fd, int id, unsigned int len) {
  ...
  int read_len = 4096;
	if (len buf, read_len);
	terminate_newline(msg->buf);
	msg->buf[read_len - 1] = 0;
  ...
}
```

### analysis: Reversing (command 3)

For the purpose of the exploit, the main point of interest is the chat functionality. The program implements multi person chat using a per-connection unix sockets and a shared memory section for IPC. The program allows a player send messages to other players that are connected. Messages are also logged in each process, and the log can be viewed, or individal logged messages deleted. Logs are stored in the following structure: The code for sending a message looks like: where terminate_newline is:

```cpp
void terminate_newline(const char *str) {
 for (size_t i = 0; i < strlen(str); ++i) {
	 if ( str[i] == '\n' ) {
		 str[i] = '\0';
		 return;
	 }
 }
}
```

### exploitation: Exploit

We have quite a lot of flexibility, as we can make allocations of any size up to 0x1000 with controlled data (only restriction being that a newline cannot occur before a null byte). We also have the ability to free these allocations at any time. To start with, we allocate some messages of size 0x28 (which is the same size as struct message). We can free them at any time to populate the appropriate fastbins so that allocations of struct message come from the fastbin instead of interfering the all

Documented artifact:
|------- 0xaf0 -------|
+-------------------+---------------------+-----+
| overwrite (freed) | 0xaf0 target(freed) | top |
+-------------------+---------------------+-----+

**Expected:** +--------+-----------+-----------------------+
| guard1 | overwrite | target | top | guard2 |
+--------+-----------+-----------------------+

### exploitation: Exploit (command 2)

We have quite a lot of flexibility, as we can make allocations of any size up to 0x1000 with controlled data (only restriction being that a newline cannot occur before a null byte). We also have the ability to free these allocations at any time. To start with, we allocate some messages of size 0x28 (which is the same size as struct message). We can free them at any time to populate the appropriate fastbins so that allocations of struct message come from the fastbin instead of interfering the all

Documented artifact:
|------------ 0xaf0 ------------|
+-----------+-------------------+-----------+-----+
| overwrite | 0xf0 target(freed)| untracked | top |
+-----------+-------------------+-----------+-----+

**Expected:** +--------+-----------+-----------------------+
| guard1 | overwrite | target | top | guard2 |
+--------+-----------+-----------------------+

### exploitation: Exploit (command 3)

We have quite a lot of flexibility, as we can make allocations of any size up to 0x1000 with controlled data (only restriction being that a newline cannot occur before a null byte). We also have the ability to free these allocations at any time. To start with, we allocate some messages of size 0x28 (which is the same size as struct message). We can free them at any time to populate the appropriate fastbins so that allocations of struct message come from the fastbin instead of interfering the all

Documented artifact:
|------------- 0xaf0 -------------|
+-----------+----------+----------+-----------+-----+
| overwrite | partial1 | partial2 | untracked | top |
+-----------+----------+----------+-----------+-----+

**Expected:** +--------+-----------+-----------------------+
| guard1 | overwrite | target | top | guard2 |
+--------+-----------+-----------------------+

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2016/pwn400-heart-attack/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/pwn400-heart-attack/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

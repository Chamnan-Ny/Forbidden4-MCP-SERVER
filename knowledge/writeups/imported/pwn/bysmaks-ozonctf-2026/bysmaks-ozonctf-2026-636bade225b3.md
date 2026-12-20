# public

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B5D5EA9CC0E11ABE`
> Repository: bysmaks/OzonCTF-2026
> Original path: pwn/sharlapey/public/main.c
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/pwn/sharlapey/public/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  define MAX_PROCESSES 0x8 define MAX_LEN 0x100 define MAX_CONTENT 0x400 define TYPE_ADD 0x0 define TYPE_GET 0x1 define TYPE_REDUCE 0x2

## Concept

include  include  include  include  include  include  include  include  define MAX_PROCESSES 0x8 define MAX_LEN 0x100 define MAX_CONTENT 0x400 define TYPE_ADD 0x0 define TYPE_GET 0x1 define TYPE_REDUCE 0x2

## Objective

Use the documented public script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- public
- binary_exploitation
- src

## Tools

openssl

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  define MAX_PROCESSES 0x8 define MAX_LEN 0x100 define MAX_CONTENT 0x400 define TYPE_ADD 0x0 define TYPE_GET 0x1 define TYPE_REDUCE 0x2

**Expected:** The script's inputs and assumptions match the target.

### exploitation: public

Run the documented public script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define MAX_PROCESSES 0x8
#define MAX_LEN 0x100
#define MAX_CONTENT 0x400
#define TYPE_ADD 0x0
#define TYPE_GET 0x1
#define TYPE_REDUCE 0x2

typedef struct {
	uint32_t check;
	uint32_t type;

	union {
		struct {
			size_t size;
			char name[];			
		} add;
		struct {
			uint32_t index;			
			size_t size;			
		} get;
		struct {
			uint32_t from;
			uint32_t to;
		} reduce;
	};
} cmd_t;

typedef struct process_t process_t;
typedef struct process_next_t process_next_t;

struct process_next_t {
	process_next_t *next;
	char data[];
};

struct process_t {
	process_next_t *next;
	size_t size;
	char data[];
};

#define CT_LEN (sizeof(cmd_t) / 16 + 1) * 16

int ustal_jdat = 0;
uint32_t CHECK;
uint8_t KEY[32];
int urandom_fd;
char buf[0x10 + 1] = {0};
process_t *processes[MAX_PROCESSES];

void handle_errors() {
	ERR_print_errors_fp(stderr);
	abort();
}

uint64_t min(uint64_t a, uint64_t b) {
    return (a type = getlong("type: ");
	cmd->check = CHECK;
	int res_len = 0;
	switch (cmd->type) {
		case TYPE_ADD:
			int c;
			add_len = getlong("size: ");
			if (add_len >= MAX_CONTENT) {puts("err");_exit(1);}
			printf("data: ");
			if ((c = read(0, cmd->add.name, add_len)) add.name[c - 1] =='\n') cmd->add.name[c - 1] = '\0';
			cmd->add.size = add_len;
			res_len = encrypt((uint8_t *)cmd, offsetof(cmd_t, add.name) + add_len, KEY, iv, ct);
			break;
		case TYPE_GET:
			cmd->get.index = getlong("index: ");
			cmd->get.size = getlong("size: ");
			if (cmd->get.size >= MAX_CONTENT || cmd->get.index >= MAX_PROCESSES) {puts("err");_exit(1);}
			res_len = encrypt((uint8_t *)cmd, sizeof(cmd_t), KEY, iv, ct);
			break;
		case TYPE_REDUCE:
			cmd->type = TYPE_REDUCE;
			cmd->reduce.from = getlong("from: ");
			cmd->reduce.to = getlong("to: ");
			if (!(cmd->reduce.from reduce.to && cmd->reduce.from reduce.to add.size;
	size_t len = min(MAX_LEN, inp_size);
	process_t *new_process;
	new_process = malloc(sizeof(process_t) + len + 1);
	new_process->size = inp_size;
	memcpy(new_process->data, cmd->add.name, len);
	new_process->next = NULL;
	inp_size -= len;
	process_next_t **pcur = &new_process->next;
	process_next_t *cur;
	while (inp_size > 0) {
		len = min(MAX_LEN, inp_size);
		cur = malloc(sizeof(process_next_t) + len + 1);
		*pcur = cur;
		cur->next = NULL;
		memcpy(cur->data, cmd->add.name + cmd->add.size - inp_size, len);

		inp_size -= len;
		pcur = &cur->next;
	}
	processes[index] = new_process;
	return;
}

void exec_get(cmd_t *cmd) {
	uint32_t index = cmd->get.index;
	if (index >= MAX_PROCESSES || processes[index] == NULL) exit(1);

	size_t size = cmd->get.size;
	if (size >= MAX_CONTENT || size > processes[index]->size) exit(1);

	size_t len = min(MAX_LEN, size);

	write(1, processes[index]->data, len);
	size -= len;

	process_next_t *cur = processes[index]->next;
	size_t csize = MAX_LEN;
	while (cur) {
		len = min(MAX_LEN, size);
		write(1, cur->data, len);
		size -= len;

		csize += MAX_LEN;
		if (csize >= processes[index]->size) break;
		cur = cur->next;

	}

	if (cmd->get.size == processes[index]->size) {
		csize = 0;
		cur = processes[index]->next;
		free(processes[index]);
		processes[index] = NULL;
		process_next_t *nf;
		csize += MAX_LEN;
		if (cur && (cmd->get.size > MAX_LEN)) {
			while (1) {
				nf = cur->next;
				free(cur);
				cur = nf;
				csize += MAX_LEN;
				if (cur == NULL || csize >= cmd->get.size)
					break;
			}
		}

	}
}

void exec_reduce(cmd_t *cmd) {
	uint32_t i1 = cmd->reduce.from;
	uint32_t i2 = cmd->reduce.to;

	if (i1 >= MAX_PROCESSES || i2 >= MAX_PROCESSES) _exit(1);

	for (uint32_t i = i1; i next;
		if (temp != NULL) { 
			while (1) {
				nf = temp->next;
				free(temp);
				temp = nf;
				if (temp == NULL) break;
			}
		}
		if (i1 == i2 - 1) break;
		i1++;
		if (i1 == MAX_PROCESSES) break;
	}

	for (uint32_t i = cmd->reduce.from; i = sizeof(cmd_t) + MAX_CONTENT + 16 || size check != CHECK) {puts("err");return;}

	if (cmd->type == TYPE_ADD) {
		if (cmd->add.size >= MAX_CONTENT || dec_len != (offsetof(cmd_t, add.name) + cmd->add.size) ) return;
	}

	switch (cmd->type) {
		case TYPE_ADD:
			exec((void *)exec_add, cmd);
			break;
		case TYPE_GET:
			exec((void *)exec_get, cmd);
			break;
		case TYPE_REDUCE:
			exec((void *)exec_reduce, cmd);
			break;
		default:return;

	}

}

int main() {
	setvbuf(stdin , 0, _IONBF, 0);
  	setvbuf(stdout, 0, _IONBF, 0);
  	setvbuf(stderr, 0, _IONBF, 0);
	urandom_fd = open("/dev/urandom", 0);
	if (read(urandom_fd, KEY, 32) != 32) fatal("read");
	if (read(urandom_fd, &CHECK, 4) != 4) fatal("read");

	for (;;) {
		switch (getlong("1. gen cmd\n2. run cmd\n> ")) {
			case 1:
				gen_cmd();
				break;
			case 2:
				run_cmd();
				break;
			case 3:
				if (ustal_jdat == 0)
					ustal_jdat = 1;
		}
	}
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define MAX_PROCESSES 0x8
#define MAX_LEN 0x100
#define MAX_CONTENT 0x400
#define TYPE_ADD 0x0
#define TYPE_GET 0x1
#define TYPE_REDUCE 0x2

typedef struct {
	uint32_t check;
	uint32_t type;

	union {
		struct {
			size_t size;
			char name[];			
		} add;
		struct {
			uint32_t index;			
			size_t size;			
		} get;
		struct {
			uint32_t from;
			uint32_t to;
		} reduce;
	};
} cmd_t;

typedef struct process_t process_t;
typedef struct process_next_t process_next_t;

struct process_next_t {
	process_next_t *next;
	char data[];
};

struct process_t {
	process_next_t *next;
	size_t size;
	char data[];
};

#define CT_LEN (sizeof(cmd_t) / 16 + 1) * 16

int ustal_jdat = 0;
uint32_t CHECK;
uint8_t KEY[32];
int urandom_fd;
char buf[0x10 + 1] = {0};
process_t *processes[MAX_PROCESSES];

void handle_errors() {
	ERR_print_errors_fp(stderr);
	abort();
}

uint64_t min(uint64_t a, uint64_t b) {
    return (a type = getlong("type: ");
	cmd->check = CHECK;
	int res_len = 0;
	switch (cmd->type) {
		case TYPE_ADD:
			int c;
			add_len = getlong("size: ");
			if (add_len >= MAX_CONTENT) {puts("err");_exit(1);}
			printf("data: ");
			if ((c = read(0, cmd->add.name, add_len)) add.name[c - 1] =='\n') cmd->add.name[c - 1] = '\0';
			cmd->add.size = add_len;
			res_len = encrypt((uint8_t *)cmd, offsetof(cmd_t, add.name) + add_len, KEY, iv, ct);
			break;
		case TYPE_GET:
			cmd->get.index = getlong("index: ");
			cmd->get.size = getlong("size: ");
			if (cmd->get.size >= MAX_CONTENT || cmd->get.index >= MAX_PROCESSES) {puts("err");_exit(1);}
			res_len = encrypt((uint8_t *)cmd, sizeof(cmd_t), KEY, iv, ct);
			break;
		case TYPE_REDUCE:
			cmd->type = TYPE_REDUCE;
			cmd->reduce.from = getlong("from: ");
			cmd->reduce.to = getlong("to: ");
			if (!(cmd->reduce.from reduce.to && cmd->reduce.from reduce.to add.size;
	size_t len = min(MAX_LEN, inp_size);
	process_t *new_process;
	new_process = malloc(sizeof(process_t) + len + 1);
	new_process->size = inp_size;
	memcpy(new_process->data, cmd->add.name, len);
	new_process->next = NULL;
	inp_size -= len;
	process_next_t **pcur = &new_process->next;
	process_next_t *cur;
	while (inp_size > 0) {
		len = min(MAX_LEN, inp_size);
		cur = malloc(sizeof(process_next_t) + len + 1);
		*pcur = cur;
		cur->next = NULL;
		memcpy(cur->data, cmd->add.name + cmd->add.size - inp_size, len);

		inp_size -= len;
		pcur = &cur->next;
	}
	processes[index] = new_process;
	return;
}

void exec_get(cmd_t *cmd) {
	uint32_t index = cmd->get.index;
	if (index >= MAX_PROCESSES || processes[index] == NULL) exit(1);

	size_t size = cmd->get.size;
	if (size >= MAX_CONTENT || size > processes[index]->size) exit(1);

	size_t len = min(MAX_LEN, size);

	write(1, processes[index]->data, len);
	size -= len;

	process_next_t *cur = processes[index]->next;
	size_t csize = MAX_LEN;
	while (cur) {
		len = min(MAX_LEN, size);
		write(1, cur->data, len);
		size -= len;

		csize += MAX_LEN;
		if (csize >= processes[index]->size) break;
		cur = cur->next;

	}

	if (cmd->get.size == processes[index]->size) {
		csize = 0;
		cur = processes[index]->next;
		free(processes[index]);
		processes[index] = NULL;
		process_next_t *nf;
		csize += MAX_LEN;
		if (cur && (cmd->get.size > MAX_LEN)) {
			while (1) {
				nf = cur->next;
				free(cur);
				cur = nf;
				csize += MAX_LEN;
				if (cur == NULL || csize >= cmd->get.size)
					break;
			}
		}

	}
}

void exec_reduce(cmd_t *cmd) {
	uint32_t i1 = cmd->reduce.from;
	uint32_t i2 = cmd->reduce.to;

	if (i1 >= MAX_PROCESSES || i2 >= MAX_PROCESSES) _exit(1);

	for (uint32_t i = i1; i next;
		if (temp != NULL) { 
			while (1) {
				nf = temp->next;
				free(temp);
				temp = nf;
				if (temp == NULL) break;
			}
		}
		if (i1 == i2 - 1) break;
		i1++;
		if (i1 == MAX_PROCESSES) break;
	}

	for (uint32_t i = cmd->reduce.from; i = sizeof(cmd_t) + MAX_CONTENT + 16 || size check != CHECK) {puts("err");return;}

	if (cmd->type == TYPE_ADD) {
		if (cmd->add.size >= MAX_CONTENT || dec_len != (offsetof(cmd_t, add.name) + cmd->add.size) ) return;
	}

	switch (cmd->type) {
		case TYPE_ADD:
			exec((void *)exec_add, cmd);
			break;
		case TYPE_GET:
			exec((void *)exec_get, cmd);
			break;
		case TYPE_REDUCE:
			exec((void *)exec_reduce, cmd);
			break;
		default:return;

	}

}

int main() {
	setvbuf(stdin , 0, _IONBF, 0);
  	setvbuf(stdout, 0, _IONBF, 0);
  	setvbuf(stderr, 0, _IONBF, 0);
	urandom_fd = open("/dev/urandom", 0);
	if (read(urandom_fd, KEY, 32) != 32) fatal("read");
	if (read(urandom_fd, &CHECK, 4) != 4) fatal("read");

	for (;;) {
		switch (getlong("1. gen cmd\n2. run cmd\n> ")) {
			case 1:
				gen_cmd();
				break;
			case 2:
				run_cmd();
				break;
			case 3:
				if (ustal_jdat == 0)
					ustal_jdat = 1;
		}
	}
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `pwn/sharlapey/public/main.c`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/pwn/sharlapey/public/main.c
- Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/pwn/sharlapey/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

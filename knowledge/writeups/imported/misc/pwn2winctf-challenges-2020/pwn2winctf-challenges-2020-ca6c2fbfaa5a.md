# command

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F4BDD37624011A1A`
> Repository: pwn2winctf/challenges-2020
> Original path: pwn-At_Your_Command/src/command.c
> Source: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/pwn-At_Your_Command/src/command.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2020
**Difficulty:** 

## Description

include  include  include  include  include

## Concept

include  include  include  include  include

## Objective

Use the documented command script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- command
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: command

Run the documented command script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

struct command {
	long long priority;
	char command[0x180];
};

char name[16];
char filename[60];

void banner() {
	puts("Welcome to the command system");
	puts("=============================");
}

int get_integer() {
	char digits[16];
	memset(digits, 0, 16);

	fgets(digits, 16, stdin);
	return atoll(digits);
}

int get_long_long() {
	char digits[16];
	memset(digits, 0, 16);

	fgets(digits, 16, stdin);
	return atoll(digits);
}

void config() {
	setvbuf(stdin, NULL, _IONBF, 0);
	setvbuf(stderr, NULL, _IONBF, 0);
	setvbuf(stdout, NULL, _IONBF, 0);

	if (!getenv("DEBUG")) {
		alarm(60);
	}
}

void options() {
	puts("");
	puts("Choose an option:");
	puts("1. Include command");
	puts("2. Review command");
	puts("3. Delete command");
	puts("4. List commands");
	puts("5. Send commands");
	printf("> ");
}

void error() {
	puts("[ERROR] Unexpected option!!!");
	puts("The system is shutting down");
	exit(1);
}

void add(struct command *commands[]) {
	for (int idx = 0; idx priority = get_long_long();
			printf("Command: ");
			size_t len = read(0, commands[idx]->command, 0x170);

			if (len > 0 && commands[idx]->command[len-1] == '\n') commands[idx]->command[len-1] = 0;

			printf("The command has been included at index %d\n", idx);

			return;
		}
	}

	puts("[INFO] The authorized limit has been reached!");
}

void print_command(struct command *comm) {
	printf("Priority: %lld\n", comm->priority);
	printf("Command: %s\n", comm->command);
}

void review(struct command *commands[]) {
	int idx = -1;

	printf("Command index: ");
	idx = get_integer();

	if (idx >= 0 && idx = 0 && idx priority, commands[idx]->command);
		}
	}

	snprintf(current, 12, name);
	strcpy(greeting, "Mr. ");
	strcat(greeting, current);

	printf("You command %s!\n", greeting);
}

int main () {
	struct command *commands[10];

	config();
	banner();

	printf("Your name: ");
	size_t len = read(0, name, 12);

	if (len > 0 && name[len-1] == '\n') name[len-1] = 0;

	printf("Welcome %s\n", name);

	memset(commands, 0, 10*8);

	get_commands(commands);

	puts("");
	puts("Sending commands...");

	snprintf(filename, 45, "/commands/%ld", time(NULL));
	FILE *fp = fopen(filename, "w");

	if (fp == NULL) {
		printf("[ERROR] An error happened while opening the file");

	       // Program exits if the file pointer returns NULL.
	       exit(2);
	}

	send_commands(commands, &fp);
	
	fclose(fp);

	return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `pwn2winctf/challenges-2020`
- Path: `pwn-At_Your_Command/src/command.c`
- Commit: `7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c`
- URL: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/pwn-At_Your_Command/src/command.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

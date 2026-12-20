# uaf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2556EEC14A16CE2C`
> Repository: nobodyisnobody/write-ups
> Original path: RITSEC.CTF.2023/pwn/User.Application.Firewall/uaf.c
> Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/RITSEC.CTF.2023/pwn/User.Application.Firewall/uaf.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** RITSEC.CTF.2023
**Difficulty:** 

## Description

include  include  include  include  include

## Concept

include  include  include  include  include

## Objective

Use the documented uaf script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- uaf
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: uaf

Run the documented uaf script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

char * rules[32];
int freed[32];

int created = 0;

void handler() {
	puts("Your session has expired.");
	exit(-1);
}

void menu() {
	puts("---Choose your option:---");
	puts("1. Create a firewall rule");
	puts("2. View a firewall rule");
	puts("3. Edit a firewall rule");
	puts("4. Delete a firewall rule");
	puts("5. Exit");
}

void create() {
	if(created >= 32) {
		puts("You have reached the max number of firewall rules.");
		return;
	}
	int index;
	for(index = 0; index = index) {
		puts("Enter the firewall ID which you want to view:");
		fgets(val, 8, stdin);
		choice = atoi(val);
		if(choice = index) {
			puts("Unknown firewall rule ID.");
			return;
		} 
	}
	printf("Your rule: %s\n", rules[choice]);
}

void edit() {
	char val[8] = {0};
	int index;
	int choice = -1;
        for(index = 0; index = index) {
                puts("Enter the firewall ID which you want to edit:");
                fgets(val, 8, stdin);
                choice = atoi(val);
                if(choice = index) {
                        puts("Unknown firewall rule ID.");
			return;
                }
        }
	puts("Edit your new firewall rule here:");
	read(0, rules[choice], 255);
	puts("Your firewall rule has been updated");
}

void del() {
        char val[8] = {0};
        int index;
        int choice = -1;
        for(index = 0; index = index || freed[choice] != 0) {
                puts("Enter the firewall ID which you want to delete:");
                fgets(val, 8, stdin);
                choice = atoi(val);
                if(choice = index || freed[choice] != 0) {
                        puts("Unknown firewall rule ID.");
			return;
                }
        }
	free(rules[choice]);
	freed[choice] = 1;
	puts("Rule deleted");
	created--;

}
void bye() {
	puts("Thanks for using the User Application Firewall!");
	exit(0);
}

int main() {
	setbuf(stdin, NULL);
	setbuf(stdout, NULL);
	setbuf(stderr, NULL);
	signal(SIGALRM, handler);
	alarm(60);
	puts("Welcome to our User Application Firewall (UAF)!");
	unsigned int option;
	char val[8] = { 0 };
	while (1) {
		menu();
		printf("> ");
		fgets(val, 8, stdin);
		option = atoi(val);
		switch(option) {
			case 1:
				create();
				break;
			case 2:
				view();
				break;
			case 3:
				edit();
				break;
			case 4:
				del();
				break;
			case 5:
				bye();
				break;
			default:
				puts("Invalid option!");
				break;
		}
	}
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `nobodyisnobody/write-ups`
- Path: `RITSEC.CTF.2023/pwn/User.Application.Firewall/uaf.c`
- Commit: `b9cec85168dd73a9e9329b44420024c64f48b8c1`
- URL: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/RITSEC.CTF.2023/pwn/User.Application.Firewall/uaf.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

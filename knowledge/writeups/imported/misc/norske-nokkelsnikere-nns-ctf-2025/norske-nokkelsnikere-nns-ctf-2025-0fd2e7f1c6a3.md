# kachow

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67C7700D5B5290C9`
> Repository: norske-nokkelsnikere/nns-ctf-2025
> Original path: challenges/community/kachow/src/kachow.c
> Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/community/kachow/src/kachow.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Nns CTF 2025
**Difficulty:** 

## Description

include  include  include  include  include

## Concept

include  include  include  include  include

## Objective

Use the documented kachow script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- kachow
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: kachow

Run the documented kachow script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 

void ignore_buffering() {
	setbuf(stdout, NULL);
	setbuf(stdin, NULL);
}

void fill_buffer(char *addr) {
	write(1, "Content: ", 9);
	fgets(addr, 128, stdin); // Null-terminated :)
}

void load_flag(char *addr) {
	char *flagptr = getenv("FLAG");

	if (!flagptr) { // Remember to create a FLAG env var when testing locally
		printf("Failed to find FLAG environment variable.\n");
		return;
	}

	addr[0] = '\0'; // now getting the flag is impossible
	strncpy(addr+1, flagptr, 127);
	printf("Successfully placed flag in buffer.\n");
}

void *print_buffer(void *addr) {
	printf("Buffer content: %s\n", (char *)addr);
	return 0;
}

void main_menu() {
	printf("Welcome to my flag printer. I'm still working on it though, so it doesn't actually print flags yet.\n");
	printf("1. Fill buffer\n");
	printf("2. Load flag into buffer\n");
	printf("3. Print buffer contents\n");
	printf("4. Exit\n");
	printf("> ");
}

int main() {
	char buffer[128];
	char choice = ' ';
	pthread_t thread;

	ignore_buffering();
	do {
		main_menu();
		scanf("%c", &choice);
		getchar();

		switch (choice) {
			case '1':
				fill_buffer(buffer);
				break;
			case '2':
				load_flag(buffer);
				break;
			case '3':
				pthread_create(&thread, NULL, print_buffer, buffer); // Creating new thread for extra security
				break;
		}
	} while (choice != '4');

	return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `norske-nokkelsnikere/nns-ctf-2025`
- Path: `challenges/community/kachow/src/kachow.c`
- Commit: `809215777309f17e658dcace45992410ed3f9883`
- URL: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/community/kachow/src/kachow.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

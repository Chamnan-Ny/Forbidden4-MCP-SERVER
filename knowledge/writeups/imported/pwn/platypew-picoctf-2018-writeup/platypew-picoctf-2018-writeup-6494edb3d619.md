# buffer overflow 0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7CF0F5581FB50F4B`
> Repository: PlatyPew/picoctf-2018-writeup
> Original path: Binary Exploitation/buffer overflow 0/README.md
> Source: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Binary%20Exploitation/buffer%20overflow%200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

Let's start off simple, can you overflow the right buffer in this program to get the flag? You can also find it in /problems/buffer-overflow-0_2_aab3d2a22456675a9f9c29783b256a3d on the shell server. Source.

## Concept

Let's start off simple, can you overflow the right buffer in this program to get the flag? You can also find it in /problems/buffer-overflow-0_2_aab3d2a22456675a9f9c29783b256a3d on the shell server. Source.

## Objective

Reproduce the documented solution for buffer overflow 0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file

## Phases

### exploitation: Solution

We can try pwning the binary locally first. Firstly, create a file _flag.txt_ and add some contents into it. Do a sample run of the program. Ok, now we try with an argument Seems like it's redirecting the input into output. Let's take a look at the source code. It looks like the signal(SIGSEGV, sigsegv_handler) redirects execution to sigsegv_handler() and prints the flag. In vuln(), there is no boundary checking, so even though there is only space for 16 bytes, it strcpy() will keep inserting by

```bash
./vuln
This program takes 1 argument.
```

**Expected:** output.

### exploitation: Solution (command 2)

We can try pwning the binary locally first. Firstly, create a file _flag.txt_ and add some contents into it. Do a sample run of the program. Ok, now we try with an argument Seems like it's redirecting the input into output. Let's take a look at the source code. It looks like the signal(SIGSEGV, sigsegv_handler) redirects execution to sigsegv_handler() and prints the flag. In vuln(), there is no boundary checking, so even though there is only space for 16 bytes, it strcpy() will keep inserting by

```bash
./vuln AAAA
Thanks! Received: AAAA
```

**Expected:** output.

### exploitation: Solution (command 3)

We can try pwning the binary locally first. Firstly, create a file _flag.txt_ and add some contents into it. Do a sample run of the program. Ok, now we try with an argument Seems like it's redirecting the input into output. Let's take a look at the source code. It looks like the signal(SIGSEGV, sigsegv_handler) redirects execution to sigsegv_handler() and prints the flag. In vuln(), there is no boundary checking, so even though there is only space for 16 bytes, it strcpy() will keep inserting by

```c
// Imports here...
// Define flag size here...
void sigsegv_handler(int sig) {
	fprintf(stderr, "%s\n", flag);
	fflush(stderr);
	exit(1);
}

void vuln(char *input){
	char buf[16];
	strcpy(buf, input);
}

int main(int argc, char **argv){
	// Reading flag here...
	signal(SIGSEGV, sigsegv_handler);
	// gid settings here...
	if (argc > 1) {
		vuln(argv[1]);
		printf("Thanks! Received: %s", argv[1]);
	}
	else
		printf("This program takes 1 argument.\n");
	return 0;
}
```

**Expected:** output.

## Source

- Repository: `PlatyPew/picoctf-2018-writeup`
- Path: `Binary Exploitation/buffer overflow 0/README.md`
- Commit: `ad54bf8c5fc919c35f93be749184c78db6deb7ef`
- URL: https://github.com/PlatyPew/picoctf-2018-writeup/blob/ad54bf8c5fc919c35f93be749184c78db6deb7ef/Binary%20Exploitation/buffer%20overflow%200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

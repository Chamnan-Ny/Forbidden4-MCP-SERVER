# babyfile

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A989DC32A38C937`
> Repository: nobodyisnobody/write-ups
> Original path: SECCON.CTF.2022.Quals/pwn/babyfile/babyfile.c
> Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/SECCON.CTF.2022.Quals/pwn/babyfile/babyfile.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** SECCON.CTF.2022.Quals
**Difficulty:** 

## Description

include  include  include  define write_str(s) write(STDOUT_FILENO, s, sizeof(s)-1)

## Concept

include  include  include  define write_str(s) write(STDOUT_FILENO, s, sizeof(s)-1)

## Objective

Use the documented babyfile script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- babyfile
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  define write_str(s) write(STDOUT_FILENO, s, sizeof(s)-1)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: babyfile

Run the documented babyfile script with challenge-specific values.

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

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `nobodyisnobody/write-ups`
- Path: `SECCON.CTF.2022.Quals/pwn/babyfile/babyfile.c`
- Commit: `b9cec85168dd73a9e9329b44420024c64f48b8c1`
- URL: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/SECCON.CTF.2022.Quals/pwn/babyfile/babyfile.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

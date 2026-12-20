# emojinet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CE82F7B6A74FBF8D`
> Repository: pwn2winctf/challenges-2020
> Original path: pwn-Stolen Backdoor/pwn-Stolen_Backdoor/src/vuln/emojinet.c
> Source: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/pwn-Stolen%20Backdoor/pwn-Stolen_Backdoor/src/vuln/emojinet.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2020
**Difficulty:** 

## Description

include  include  include  include "emojis.h"

## Concept

include  include  include  include "emojis.h"

## Objective

Use the documented emojinet script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- emojinet
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include "emojis.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: emojinet

Run the documented emojinet script with challenge-specific values.

```c
#include 
#include 
#include 
#include "emojis.h"

int printTranslate(char text,unsigned granularity){

	wchar_t wordp;	
	unsigned translated=(unsigned)(text-'-');
	if (text '}'){
	  return -1;
	}
	if (  translated*granularity>LEN_LIB   ){
	  return -2;
	}
		
	
	wordp=emojiLib[translated * granularity];
	setlocale(LC_ALL, "en_US.utf8");
	printf("%lc",wordp);
	return 0;
}
wchar_t *getEmojis(){
	return emojiLib;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `pwn2winctf/challenges-2020`
- Path: `pwn-Stolen Backdoor/pwn-Stolen_Backdoor/src/vuln/emojinet.c`
- Commit: `7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c`
- URL: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/pwn-Stolen%20Backdoor/pwn-Stolen_Backdoor/src/vuln/emojinet.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

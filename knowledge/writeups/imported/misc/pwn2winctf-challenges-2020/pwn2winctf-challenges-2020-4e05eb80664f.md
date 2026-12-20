# encoder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55510FC34951AFDA`
> Repository: pwn2winctf/challenges-2020
> Original path: pwn-Stolen Backdoor/pwn-Stolen_Backdoor/src/vuln/encoder.c
> Source: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/pwn-Stolen%20Backdoor/pwn-Stolen_Backdoor/src/vuln/encoder.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Challenges 2020
**Difficulty:** 

## Description

include  include  include  include "emojinet.h"

## Concept

include  include  include  include "emojinet.h"

## Objective

Use the documented encoder script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- encoder
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include "emojinet.h"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: encoder

Run the documented encoder script with challenge-specific values.

```c
#include 
#include 
#include 
#include "emojinet.h"

int main(){
	int c=0;
	int j;

	char *flag="CTF-<REDACTED_FLAG>";
	while (1){
	    for (int i=0;flag[i]!='\0';i++){
	      c=printTranslate(flag[i],160);

	      usleep(10); 
	    }

	      printf("\n");
	      for(j=0;j<30;j++){
	        printf("-");
	      }
	      printf(" End of transmission ");
	      for(j=0;j<30;j++){
	        printf("-");
	      }
	      printf("\n");

	    
	  usleep(5000);
	}
	return c;
        

}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `pwn2winctf/challenges-2020`
- Path: `pwn-Stolen Backdoor/pwn-Stolen_Backdoor/src/vuln/encoder.c`
- Commit: `7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c`
- URL: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/pwn-Stolen%20Backdoor/pwn-Stolen_Backdoor/src/vuln/encoder.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

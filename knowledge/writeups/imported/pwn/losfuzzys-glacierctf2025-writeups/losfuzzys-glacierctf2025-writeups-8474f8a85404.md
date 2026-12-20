# base64

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0AA1DAD1AA92CFCB`
> Repository: LosFuzzys/GlacierCTF2025_writeups
> Original path: pwn/notally_safe/challenge/base64.c
> Source: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/pwn/notally_safe/challenge/base64.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

base64.c - by Joe DF (joedf@ahkscript.org)
	Released under the MIT License
	
	See "base64.h", for more information.
	
	Thank you for inspiration:
	http://www.codeproject.com/Tips/813146/Fast-base-functions-for-encode-decode

## Concept

base64.c - by Joe DF (joedf@ahkscript.org)
	Released under the MIT License
	
	See "base64.h", for more information.
	
	Thank you for inspiration:
	http://www.codeproject.com/Tips/813146/Fast-base-functions-for-encode-decode

## Objective

Use the documented base64 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- base64
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

base64.c - by Joe DF (joedf@ahkscript.org)
	Released under the MIT License
	
	See "base64.h", for more information.
	
	Thank you for inspiration:
	http://www.codeproject.com/Tips/813146/Fast-base-functions-for-encode-decode

**Expected:** The script's inputs and assumptions match the target.

### exploitation: base64

Run the documented base64 script with challenge-specific values.

```c
/*
	base64.c - by Joe DF (joedf@ahkscript.org)
	Released under the MIT License
	
	See "base64.h", for more information.
	
	Thank you for inspiration:
	http://www.codeproject.com/Tips/813146/Fast-base-functions-for-encode-decode
*/

#include "base64.h"
#include 

//Base64 char table - used internally for encoding
unsigned char b64_chr[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";

unsigned int b64_int(unsigned int ch) {

	// ASCII to base64_int
	// 65-90  Upper Case  >>  0-25
	// 97-122 Lower Case  >>  26-51
	// 48-57  Numbers     >>  52-61
	// 43     Plus (+)    >>  62
	// 47     Slash (/)   >>  63
	// 61     Equal (=)   >>  64~
	if (ch==43)
	return 62;
	if (ch==47)
	return 63;
	if (ch==61)
	return 64;
	if ((ch>47) && (ch64) && (ch96) && (ch>2 ];
			out[k+1] = b64_chr[ ((s[0]&0x03)>4) ];
			out[k+2] = b64_chr[ ((s[1]&0x0F)>6) ];
			out[k+3] = b64_chr[ s[2]&0x3F ];
			j=0; k+=4;
		}
	}
	
	if (j) {
		if (j==1)
			s[1] = 0;
		out[k+0] = b64_chr[ (s[0]&255)>>2 ];
		out[k+1] = b64_chr[ ((s[0]&0x03)>4) ];
		if (j==2)
			out[k+2] = b64_chr[ ((s[1]&0x0F)>4);
			if (s[2]!=64) {
				out[k+1] = ((s[1]&0x0F)>2);
				if ((s[3]!=64)) {
					out[k+2] = ((s[2]&0x03)>2 ],pOutFile);
			fputc(b64_chr[ ((s[0]&0x03)>4) ],pOutFile);
			fputc(b64_chr[ ((s[1]&0x0F)>6) ],pOutFile);
			fputc(b64_chr[ s[2]&0x3F ],pOutFile);
			j=0; i+=4;
		}
	}
	
	if (j) {
		if (j==1)
			s[1] = 0;
		fputc(b64_chr[ (s[0]&255)>>2 ],pOutFile);
		fputc(b64_chr[ ((s[0]&0x03)>4) ],pOutFile);
		if (j==2)
			fputc(b64_chr[ ((s[1]&0x0F)>4),pOutFile);
			if (s[2]!=64) {
				fputc(((s[1]&0x0F)>2),pOutFile);
				if ((s[3]!=64)) {
					fputc(((s[2]&0x03)<<6)+(s[3]),pOutFile); k+=3;
				} else {
					k+=2;
				}
			} else {
				k+=1;
			}
			j=0;
		}
	}

	fclose(pInFile);
	fclose(pOutFile);
	
	return k;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `LosFuzzys/GlacierCTF2025_writeups`
- Path: `pwn/notally_safe/challenge/base64.c`
- Commit: `ee0cb9a353191591eb6ca5af1d81dcc05e15ab94`
- URL: https://github.com/LosFuzzys/GlacierCTF2025_writeups/blob/ee0cb9a353191591eb6ca5af1d81dcc05e15ab94/pwn/notally_safe/challenge/base64.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# xorpainter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-87DEC6E928DD861C`
> Repository: p4-team/ctf
> Original path: 2016-03-12-0ctf/xorpainter/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/xorpainter/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 03 12 0 CTF
**Difficulty:** 

## Description

you need a BIG screen to solve this problem ENG PL 317MB CSV file is provided. Each row contains 4 numbers. It looks like first pair is always smaller than the second pair. This suggests the numbers represent rectangles. Name of the file suggests we should paint them in xor mode (like in AWT). The data is huge, so we do one simple optimization. Instead of painting all the pixels, we mark only first and last row of each rectangle. For example, for input: 0, 0, 3, 3 2, 2, 4, 4 following image is generated: 1 1 1 0 0 0 0 0 1 1 0 1 0 0 1 1 after XORing each row with previous one, end result is generated: 1 1 1 0 1 1 1 0 1 1 0 1 0 0 1 1 After this optimization, processing all the data takes only

## Concept

you need a BIG screen to solve this problem ENG PL 317MB CSV file is provided. Each row contains 4 numbers. It looks like first pair is always smaller than the second pair. This suggests the numbers represent rectangles. Name of the file suggests we should paint them in xor mode (like in AWT). The data is huge, so we do one simple optimization. Instead of painting all the pixels, we mark only first and last row of each rectangle. For example, for input: 0, 0, 3, 3 2, 2, 4, 4 following image is generated: 1 1 1 0 0 0 0 0 1 1 0 1 0 0 1 1 after XORing each row with previous one, end result is generated: 1 1 1 0 1 1 1 0 1 1 0 1 0 0 1 1 After this optimization, processing all the data takes only

## Objective

Reproduce the documented solution for xorpainter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Xorpainter (Misc, 4p)
- Xorpainter (Misc, 4p) (command 2)

## Tools

file

## Phases

### analysis: Xorpainter (Misc, 4p)

you need a BIG screen to solve this problem ENG PL 317MB CSV file is provided. Each row contains 4 numbers. It looks like first pair is always smaller than the second pair. This suggests the numbers represent rectangles. Name of the file suggests we should paint them in xor mode (like in AWT). The data is huge, so we do one simple optimization. Instead of painting all the pixels, we mark only first and last row of each rectangle. For example, for input: 0, 0, 3, 3 2, 2, 4, 4 following image is g

```cpp
#include 
#include 

#define size 16384

static int flip[size][size];
static int non_empty_x[size];
static int non_empty_y[size];

int main(int argc, char*argv[]) {
	int x0,y0,x1,y1;
	int row = 0;
	while(scanf("%d, %d, %d, %d", &x0, &x1, &y0, &y1) == 4) {
		for(int x=x0;x<x1;x++){
			flip[y0][x]^=1;
			flip[y1][x]^=1;
		}
		row++;
		if((row&0xfff) == 0) {
			fprintf(stderr, "row: %d\r", row);
		}
	}	

	row = 0;
	for(int y=1;y<size;y++){
		for(int x=0;x<size;x++){
			flip[y][x] ^= flip[y-1][x];
		}
		row++;
		if((row&0xfff) == 0) {
			fprintf(stderr, "flip: %d\r", row);
		}
	}

	for(int y=0;y<size;y++){
		for(int x=0;x<size;x++){
			non_empty_x[x] |= flip[y][x];
			non_empty_y[y] |= flip[y][x];
		}
	}

	int xsize = 0;
	int ysize = 0;

	for(int i=0;i<size;i++){
		xsize += non_empty_x[i];
		ysize += non_empty_y[i];
	}

	printf("P1 %d %d\n",xsize,ysize);
	for(int y=0;y<size;y++){
		for(int x=0;x<size;x++){
			if(non_empty_x[x] && non_empty_y[y]) {
				printf("%d ",flip[y][x]);
			}
		}
		printf("\n");
	}
}
```

**Expected:** The result is 16384x16384 image.

### analysis: Xorpainter (Misc, 4p) (command 2)

you need a BIG screen to solve this problem ENG PL 317MB CSV file is provided. Each row contains 4 numbers. It looks like first pair is always smaller than the second pair. This suggests the numbers represent rectangles. Name of the file suggests we should paint them in xor mode (like in AWT). The data is huge, so we do one simple optimization. Instead of painting all the pixels, we mark only first and last row of each rectangle. For example, for input: 0, 0, 3, 3 2, 2, 4, 4 following image is g

```cpp
#include 
#include 

#define size 16384

static int flip[size][size];
static int non_empty_x[size];
static int non_empty_y[size];

int main(int argc, char*argv[]) {
	int x0,y0,x1,y1;
	int row = 0;
	while(scanf("%d, %d, %d, %d", &x0, &x1, &y0, &y1) == 4) {
		for(int x=x0;x<x1;x++){
			flip[y0][x]^=1;
			flip[y1][x]^=1;
		}
		row++;
		if((row&0xfff) == 0) {
			fprintf(stderr, "row: %d\r", row);
		}
	}	

	row = 0;
	for(int y=1;y<size;y++){
		for(int x=0;x<size;x++){
			flip[y][x] ^= flip[y-1][x];
		}
		row++;
		if((row&0xfff) == 0) {
			fprintf(stderr, "flip: %d\r", row);
		}
	}

	for(int y=0;y<size;y++){
		for(int x=0;x<size;x++){
			non_empty_x[x] |= flip[y][x];
			non_empty_y[y] |= flip[y][x];
		}
	}

	int xsize = 0;
	int ysize = 0;

	for(int i=0;i<size;i++){
		xsize += non_empty_x[i];
		ysize += non_empty_y[i];
	}

	printf("P1 %d %d\n",xsize,ysize);
	for(int y=0;y<size;y++){
		for(int x=0;x<size;x++){
			if(non_empty_x[x] && non_empty_y[y]) {
				printf("%d ",flip[y][x]);
			}
		}
		printf("\n");
	}
}
```

**Expected:** The result is 16384x16384 image.

## Source

- Repository: `p4-team/ctf`
- Path: `2016-03-12-0ctf/xorpainter/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/xorpainter/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

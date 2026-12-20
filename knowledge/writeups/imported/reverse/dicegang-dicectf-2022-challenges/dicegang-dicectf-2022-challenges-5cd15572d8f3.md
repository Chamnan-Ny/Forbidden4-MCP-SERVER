# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CAC1A1F7517D3EFE`
> Repository: DiceGang/dicectf-2022-challenges
> Original path: rev/cable-management/src/chall.c
> Source: https://github.com/DiceGang/dicectf-2022-challenges/blob/bd2e6689d75a7acc3de74b206f5614573b1dd242/rev/cable-management/src/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Dicectf 2022 Challenges
**Difficulty:** 

## Description

include include include include include include define u32 uint32_t define u16 uint16_t define u8 uint8_t define BUFFERSIZE (2324) define PRINT_SIZE (84) if defined(DEBUG) || defined(DEBUGV) || defined(DEBUGVV) define BLK "\e[0;30m\e[40m" define RED "\e[0;31m\e[41m" define GRN "\e[0;32m\e[42m"

## Concept

include include include include include include define u32 uint32_t define u16 uint16_t define u8 uint8_t define BUFFERSIZE (2324) define PRINT_SIZE (84) if defined(DEBUG) || defined(DEBUGV) || defined(DEBUGVV) define BLK "\e[0;30m\e[40m" define RED "\e[0;31m\e[41m" define GRN "\e[0;32m\e[42m"

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- reverse_engineering

## Phases

### analysis: Review the documented script

include include include include include include define u32 uint32_t define u16 uint16_t define u8 uint8_t define BUFFERSIZE (2324) define PRINT_SIZE (84) if defined(DEBUG) || defined(DEBUGV) || defined(DEBUGVV) define BLK "\e[0;30m\e[40m" define RED "\e[0;31m\e[41m" define GRN "\e[0;32m\e[42m"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include
#include
#include
#include
#include
#include

#define u32 uint32_t
#define u16 uint16_t
#define u8 uint8_t
#define BUFFERSIZE (2324)
#define PRINT_SIZE (84)

extern u8 prog[];

u8 input_buffer[] = {2, 2, 2, 2, 2, 2, 2, 2};

typedef enum {
		O_ELEC = 0xec,
		O_COND = 0xcd,
		O_TAIL = 0xea,
		O_INP = 0x11,
		O_ACC = 0x01,
		O_HAL = 0x80,
} CELLS;

#if defined(DEBUG) || defined(DEBUGV) || defined(DEBUGVV)
#define BLK "\e[0;30m\e[40m"
#define RED "\e[0;31m\e[41m"
#define GRN "\e[0;32m\e[42m"
#define YEL "\e[0;33m\e[43m"
#define BLU "\e[0;34m\e[44m"
#define MAG "\e[0;35m\e[45m"
#define CYN "\e[0;36m\e[46m"
#define CRESET "\e[0m"

void pretty_print(u8* buffer, int size) {
				for (int spec = 0; spec  (%d, %d) {%d}\n", i, fix_zero(sine(i)), fix_zero(cosine(i)), x, y, electron_count);
				
#endif
				if (!(x = BUFFERSIZE || y >= BUFFERSIZE)) {
#ifdef DEBUGVV
						printf("MOORE: !! %02x\n", buf[BUFFERSIZE * y + x]);
#endif
						if (buf[BUFFERSIZE * y + x] == O_ELEC) {
								electron_count += 1;
						}
				}
		}
		if (electron_count == 1 || electron_count == 2) {
				return true;
		}
		return false;
}

typedef struct {
		bool (*const input_handler)();
} io_t;

int vm(io_t* io) {
		u8 prog_dup[BUFFERSIZE * BUFFERSIZE];
		memcpy(prog_dup, prog, BUFFERSIZE * BUFFERSIZE);
		u8* new = prog;
		u8* buffer = prog_dup;
		for (;;) {

#if defined(DEBUG) || defined(DEBUGV) || defined(DEBUGVV)
				pretty_print(buffer, PRINT_SIZE);
#endif
				for (int i = 0; i input_handler();
										if (input_char) {
												new[i] = O_ELEC;
										} else {
												new[i] = O_COND;
										}
#if defined(DEBUGV) || defined(DEBUGVV)
										printf("INPUT AFTER: [ ");
										for (int c = 0; c > (7 - i)) & 0x1);
				}

#if defined(DEBUGV) || defined(DEBUGVV)
				printf("INPUT BEFORE: [ ");
				for (int i = 0; i < 8; i++) {
						printf("%d ", input_buffer[i]);
				}
				printf("]\n");
#endif
				bool ret = (bool)input_buffer[0];
				input_buffer[0] = 2;
				return ret;
		}
		else {
				for (int i = 0; i < 8; i++) {
						if (input_buffer[i] != 2) {
								bool ret = (bool)input_buffer[i];
								input_buffer[i] = 2;
								return ret;
						}
				}
		}
		return false;
}

int main() {
		setvbuf(stdout, NULL, _IOLBF, BUFSIZ);
		io_t io = {
				.input_handler = input,
		};

		int ret = vm(&io);
		if (ret == 0x1) {
				printf(":)\n");
		} else {
				printf(":(\n");
		}
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `DiceGang/dicectf-2022-challenges`
- Path: `rev/cable-management/src/chall.c`
- Commit: `bd2e6689d75a7acc3de74b206f5614573b1dd242`
- URL: https://github.com/DiceGang/dicectf-2022-challenges/blob/bd2e6689d75a7acc3de74b206f5614573b1dd242/rev/cable-management/src/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

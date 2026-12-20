# VC1K

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C9C2CFC964EA3F0`
> Repository: WolvSec/WolvCTF-2025-Challenges-Public
> Original path: pwn/VulnerableComputer1k/challenge/VC1K.c
> Source: https://github.com/WolvSec/WolvCTF-2025-Challenges-Public/blob/3dcf56bfae15d1f8abc73174dbcade8e4ad0361b/pwn/VulnerableComputer1k/challenge/VC1K.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** WolvCTF 2025 Challenges Public
**Difficulty:** 

## Description

include  include  include  include  include  define MEMORYSIZE 32767 // max short define NUMREGS 8 // regs [0,7]

## Concept

include  include  include  include  include  define MEMORYSIZE 32767 // max short define NUMREGS 8 // regs [0,7]

## Objective

Use the documented VC1K script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- VC1K
- binary_exploitation

## Phases

### analysis: Review the documented script

include  include  include  include  include  define MEMORYSIZE 32767 // max short define NUMREGS 8 // regs [0,7]

**Expected:** The script's inputs and assumptions match the target.

### exploitation: VC1K

Run the documented VC1K script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include  

#define MEMORYSIZE 32767 // max short
#define NUMREGS 8 // regs [0,7]

//short value;
//while (fread(&value, sizeof(short), 1, stdin) == 1) {
    // Process value here
//    printf("%hd\n", value); // or whatever you want to do with it
//}
int run();

typedef struct stateStruct {
  short pc;
  short mem[MEMORYSIZE];
  int reg[NUMREGS];
  short numMem;
} stateType;

void ignore(void)
{
    setvbuf(stdin, NULL, _IONBF, 0);
    setvbuf(stdout, NULL, _IONBF, 0);
}

int main(void){
  ignore();
  return run();  
}

int run(){

  stateType state;
  state.numMem = 0;
  for(int i = 0; i > 13) & 0b111;
    regA = (instruction >> 3) & 0b111;
    regB = (instruction) & 0b111;
    offset = (instruction >> 6) & 0b1111111;

    //execute
    switch(opcode){
      //add 
      case 0:
        state.reg[regA] = state.reg[regA] + state.reg[regB];
        break;

      //nand 
      case 1:
        state.reg[regA] = ~(state.reg[regA] & state.reg[regB]);
        break;

      //beq
      case 2:
        if(state.reg[regA] == state.reg[regB]){
          state.pc += offset-1;
        }
        break;

      //halt
      case 3:
        return 0;

      //lw
      case 4:
      case 5:
        state.reg[regA] = state.mem[state.reg[regB] + offset];
        break;

      case 6:
      case 7:
        state.mem[state.reg[regB] + offset] = state.reg[regA];
        break;
    }
    state.pc++;
  }
  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `WolvSec/WolvCTF-2025-Challenges-Public`
- Path: `pwn/VulnerableComputer1k/challenge/VC1K.c`
- Commit: `3dcf56bfae15d1f8abc73174dbcade8e4ad0361b`
- URL: https://github.com/WolvSec/WolvCTF-2025-Challenges-Public/blob/3dcf56bfae15d1f8abc73174dbcade8e4ad0361b/pwn/VulnerableComputer1k/challenge/VC1K.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

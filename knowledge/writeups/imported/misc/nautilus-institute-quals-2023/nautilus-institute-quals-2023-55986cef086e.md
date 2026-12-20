# ELVM QFTASM (Conway's Game of Life) Backend

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA69C8C5A2F7249A`
> Repository: Nautilus-Institute/quals-2023
> Original path: crackme.tscript.dso/elvm/tools/qftasm/README.md
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/tools/qftasm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2023
**Difficulty:** 

## Description

To run the tests for QFTASM, the pyparsing package (pyparsing>=2.3.1) must be installed. This is since ./tools/qftasm/qftasm_pp.py depends on this package to parse the *.qftasm assembly files. The tests were verified on Python 3.6.8.

## Concept

To run the tests for QFTASM, the pyparsing package (pyparsing>=2.3.1) must be installed. This is since ./tools/qftasm/qftasm_pp.py depends on this package to parse the *.qftasm assembly files. The tests were verified on Python 3.6.8.

## Objective

Reproduce the documented solution for ELVM QFTASM (Conway's Game of Life) Backend and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Compilation Instructions
- Compilation Configurations
- Compilation Configurations (command 2)
- Interpreter Configurations

## Tools

python

## Phases

### analysis: Compilation Instructions

The following commands will allow you to compile C code and run it in the QFTASM interpreter: The interpreter also has an option to take standard input interactively during runtime, rather than supplying it from a pipe. This is described later in the "Interpreter Options" section. After elc compiles the *.eir assembly to *.qftasm, the code must be post-processed by ./tools/qftasm/qftasm_pp.py in order to create the actual QFTASM assembly. This is due to the fact that the current eir backend crea

```bash
out/8cc -S -I. -Ilibc -Iout -o tmp.eir [input.c]
out/elc -qftasm tmp.eir > tmp.qftasmpp   # elc outputs code that requires post-processing
python ./tools/qftasm/qftasm_pp.py tmp.qftasmpp > [output.qftasm]
echo "input to stdin" | python ./tools/qftasm/qftasm_interpreter.py [output.qftasm]
```

**Expected:** outputs of .

### analysis: Compilation Configurations

In ./target/qftasm.c and ./tools/qftasm/qftasm_interpreter.py, there are five configuration parameters that can be used to alter the output code: QFTASM_RAM_AS_STDIN_BUFFER and QFTASM_RAM_AS_STDOUT_BUFFER determines the method for handling standard input and output. By default, the compiler handles the code so that the stdin and stdout buffers are all included in the QFTASM RAM. The corresponding buffer positions are specified by QFTASM_RAMSTDIN_BUF_STARTPOSITION and QFTASM_RAMSTDOUT_BUF_STARTPO

```c
#define QFTASM_RAM_AS_STDIN_BUFFER
#define QFTASM_RAM_AS_STDOUT_BUFFER
#define QFTASM_JMPTABLE_IN_ROM
static const int QFTASM_RAMSTDIN_BUF_STARTPOSITION = 7167;
static const int QFTASM_RAMSTDOUT_BUF_STARTPOSITION = 8191;
static const int QFTASM_MEM_OFFSET = 2048
```

**Expected:** output code: QFTASM_RAM_AS_STDIN_BUFFER and QFTASM_RAM_AS_STDOUT_BUFFER determines the method for handling standard input and output.

### analysis: Compilation Configurations (command 2)

In ./target/qftasm.c and ./tools/qftasm/qftasm_interpreter.py, there are five configuration parameters that can be used to alter the output code: QFTASM_RAM_AS_STDIN_BUFFER and QFTASM_RAM_AS_STDOUT_BUFFER determines the method for handling standard input and output. By default, the compiler handles the code so that the stdin and stdout buffers are all included in the QFTASM RAM. The corresponding buffer positions are specified by QFTASM_RAMSTDIN_BUF_STARTPOSITION and QFTASM_RAMSTDOUT_BUF_STARTPO

```python
QFTASM_RAM_AS_STDIN_BUFFER = True
QFTASM_RAM_AS_STDOUT_BUFFER = True

QFTASM_RAMSTDIN_BUF_STARTPOSITION = 7167
QFTASM_RAMSTDOUT_BUF_STARTPOSITION = 8191
```

**Expected:** output code: QFTASM_RAM_AS_STDIN_BUFFER and QFTASM_RAM_AS_STDOUT_BUFFER determines the method for handling standard input and output.

### analysis: Interpreter Configurations

There are also several options for the interpreter ./tools/qftasm_interpreter.py: The first option debug_ramdump outputs a ram dump after the program terminates. The ram dump shows each RAM value as well as the number of times the RAM value was written. For simplicity, the values up to the maximum address that has a nonzero write count is shown. The second option debug_plot_memdist, when set to True, outputs a plot of the memory usage distribution as the filename memdist.png. This can be used to

```python
debug_ramdump = True
debug_plot_memdist = False   # Requires numpy and matplotlib when set to True
use_stdio = True
stdin_from_pipe = True
```

**Expected:** outputs a ram dump after the program terminates.

### analysis: Access to Native QFTASM RAM Addresses

./tools/qftasm/samples/calc.c uses the following definitions to access RAM using native QFT addresses: The value QFTASM_MEM_OFFSET is taken from the compiler configurations with the same identifier. Since the QFT architecture has a unified memory mapping scheme for both registers and memory, the ELVM backend uses the ELI address values as a virtual address with an offset QFTASM_MEM_OFFSET in the QFT memory address space. The QFTASM_NATIVE_ADDR(x) macro shown above cancels away this offset which

```c
#define QFTASM_MEM_OFFSET 95
#define QFTASM_NATIVE_ADDR(x) (x - QFTASM_MEM_OFFSET)

#define STDIN_BUF_POINTER_REG ((char*) QFTASM_NATIVE_ADDR(1))
#define curchar() (*((char*) QFTASM_NATIVE_ADDR(*STDIN_BUF_POINTER_REG)))
```

**Expected:** shown above cancels away this offset which allows access to raw QFT address values.

### analysis: Sample Code

./tools/qftasm/samples/calc.c is a sample program written for showing various features of the ELVM QFTASM backend. In the header, it uses 8cc-specific manual definitions of some functions such as malloc. This inhibits compilation by gcc, so it is left out from the tests directory. When compiled with the compilation configurations shown later, this program becomes 1001 QFTASM instructions long and uses 128 bytes of QFTASM RAM at runtime, therefore allowing execution on a 10-bit-ROM, 7-bit-RAM QFT

```c
#define QFTASM_RAM_AS_STDIN_BUFFER
#define QFTASM_RAM_AS_STDOUT_BUFFER
#define QFTASM_JMPTABLE_IN_ROM
static const int QFTASM_RAMSTDIN_BUF_STARTPOSITION = 125;
static const int QFTASM_RAMSTDOUT_BUF_STARTPOSITION = 127;
static const int QFTASM_MEM_OFFSET = 95;
```

**Expected:** showing various features of the ELVM QFTASM backend.

### analysis: Sample Code (command 2)

./tools/qftasm/samples/calc.c is a sample program written for showing various features of the ELVM QFTASM backend. In the header, it uses 8cc-specific manual definitions of some functions such as malloc. This inhibits compilation by gcc, so it is left out from the tests directory. When compiled with the compilation configurations shown later, this program becomes 1001 QFTASM instructions long and uses 128 bytes of QFTASM RAM at runtime, therefore allowing execution on a 10-bit-ROM, 7-bit-RAM QFT

```c
#define QFTASM_MEM_OFFSET 95
```

**Expected:** showing various features of the ELVM QFTASM backend.

### analysis: Sample Code (command 3)

./tools/qftasm/samples/calc.c is a sample program written for showing various features of the ELVM QFTASM backend. In the header, it uses 8cc-specific manual definitions of some functions such as malloc. This inhibits compilation by gcc, so it is left out from the tests directory. When compiled with the compilation configurations shown later, this program becomes 1001 QFTASM instructions long and uses 128 bytes of QFTASM RAM at runtime, therefore allowing execution on a 10-bit-ROM, 7-bit-RAM QFT

```bash
out/8cc -S -Itools/qftasm/samples -I. -Ilibc -Iout -o tmp.eir ./tools/qftasm/samples/calc.c
```

**Expected:** showing various features of the ELVM QFTASM backend.

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `crackme.tscript.dso/elvm/tools/qftasm/README.md`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/crackme.tscript.dso/elvm/tools/qftasm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

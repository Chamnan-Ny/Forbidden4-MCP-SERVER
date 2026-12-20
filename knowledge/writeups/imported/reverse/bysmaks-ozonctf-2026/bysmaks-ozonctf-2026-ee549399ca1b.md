# SCR1 RISC-V Core

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-29D147ACDCD712BE`
> Repository: bysmaks/OzonCTF-2026
> Original path: reverse/cisc-v/src/dev/scr1/README.md
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/reverse/cisc-v/src/dev/scr1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

Open sourced under SHL-license (see LICENSE file) - unrestricted commercial use allowed RV32I or RV32E ISA base + optional RVM and RVC standard extensions Machine privilege mode only 2 to 4 stage pipeline Optional Integrated Programmable Interrupt Controller with 16 IRQ lines Optional RISC-V Debug subsystem with JTAG interface Optional on-chip Tightly-Coupled Memory 32-bit AXI4/AHB-Lite external interface Written in SystemVerilog Optimized for area and power 3 predefined recommended configurations A number of fine-tuning options for custom configuration Verification suite provided Extensive documentation For more information on core architecture, see SCR1 External Architecture Specification.

## Concept

Open sourced under SHL-license (see LICENSE file) - unrestricted commercial use allowed RV32I or RV32E ISA base + optional RVM and RVC standard extensions Machine privilege mode only 2 to 4 stage pipeline Optional Integrated Programmable Interrupt Controller with 16 IRQ lines Optional RISC-V Debug subsystem with JTAG interface Optional on-chip Tightly-Coupled Memory 32-bit AXI4/AHB-Lite external interface Written in SystemVerilog Optimized for area and power 3 predefined recommended configurations A number of fine-tuning options for custom configuration Verification suite provided Extensive documentation For more information on core architecture, see SCR1 External Architecture Specification.

## Objective

Reproduce the documented solution for SCR1 RISC-V Core and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- RISC-V GCC toolchain
- Tests preparation
- Running simulation
- Running simulation (command 2)

## Tools

file, git

## Phases

### analysis: RISC-V GCC toolchain

RISC-V GCC toolchain is required to compile the software. You can use pre-built binaries or build the toolchain from scratch. Using pre-built binary tools Pre-built RISC-V GCC toolchain with support for all SCR1 architectural configurations is available for download from https://syntacore.com/tools/development-tools. 1. Download the archive for your platform. 2. Extract the archive to preferred directory . 3. Add the /bin folder to the $PATH environment variable: Building tools from source You c

```bash
export PATH=/bin:$PATH
```

### analysis: Tests preparation

The simulation package includes the following tests: hello - "Hello" sample program isr_sample - "Interrupt Service Routine" sample program riscv_isa - RISC-V ISA tests (submodule) riscv_arch - RISC-V Architectural tests (submodule) riscv_compliance - RISC-V Compliance tests (submodule) dhrystone21 - Dhrystone 2.1 benchmark coremark - EEMBC's CoreMark® benchmark (submodule) After the main SCR1 repository has been cloned execute the following command: This command will initialized submodules with

```bash
git submodule update --init --recursive
```

### analysis: Running simulation

To build RTL, compile and run tests from the repo root folder you have to call Makefile. By default, you may simply call Makefile without any parameters: make make run_vcs CFG=BASE BUS=AHB TARGETS="dhrystone21 coremark" SIM_BUILD_OPTS="-gui" make run_modelsim CFG=CUSTOM BUS=AXI ARCH=I VECT_IRQ=1 IPIC=1 TCM=0 TARGETS=isr_sample

Documented artifact:
In this case simulation will run on Verilator with following parameters: `CFG=MAX BUS=AHB TRACE=0 TARGETS="hello isr_sample riscv_isa riscv_compliance dhrystone21 coremark"`.

Makefile supports:

* choice of simulator - `run_ = `
* selection of external interface - `BUS = `,
* configuration setup - `CFG = `,
* parameters for CUSTOM configuration - `ARCH = , VECT_IRQ = , IPIC = , TCM = `
* tests subset to run - `TARGETS = `
* enabling tracelog - `TRACE = `
* and any additional options to pass to the simulator - `SIM_BUILD_OPTS`.

Examples:

### analysis: Running simulation (command 2)

To build RTL, compile and run tests from the repo root folder you have to call Makefile. By default, you may simply call Makefile without any parameters: make make run_vcs CFG=BASE BUS=AHB TARGETS="dhrystone21 coremark" SIM_BUILD_OPTS="-gui" make run_modelsim CFG=CUSTOM BUS=AXI ARCH=I VECT_IRQ=1 IPIC=1 TCM=0 TARGETS=isr_sample

Documented artifact:
Build and run parameters can be configured in the `./Makefile`.

After all the tests have finished, the results can be found in `build//test_results.txt`.

**IMPORTANT:** To ensure correct rebuild, please clean build directory between simulation runs:

### analysis: Running simulation (command 3)

To build RTL, compile and run tests from the repo root folder you have to call Makefile. By default, you may simply call Makefile without any parameters: make make run_vcs CFG=BASE BUS=AHB TARGETS="dhrystone21 coremark" SIM_BUILD_OPTS="-gui" make run_modelsim CFG=CUSTOM BUS=AXI ARCH=I VECT_IRQ=1 IPIC=1 TCM=0 TARGETS=isr_sample

Documented artifact:
Please refer to the *"Simulation environment"* chapter of the [SCR1 User Manual](https://github.com/syntacore/scr1/blob/master/docs/scr1_um.pdf) for more information on setting up a simulation run.

## SCR1 SDKs

FPGA-based SDKs are available at the .

Repo contains:

* Pre-build images and open designs for several standard FPGAs boards:
  * Digilent Arty (Xilinx)
  * Digilent Nexys 4 DDR (Xilinx)
  * Arria V GX Starter (Intel)
  * Terasic DE10-Lite (Intel)
* Software package:
  * Bootloader
  * Zephyr RTOS
  * Tests\SW samples
* User Guides for SDKs and tools

## Contacts

Report an issue: 

Ask a question: scr1@syntacore.com

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `reverse/cisc-v/src/dev/scr1/README.md`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/reverse/cisc-v/src/dev/scr1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

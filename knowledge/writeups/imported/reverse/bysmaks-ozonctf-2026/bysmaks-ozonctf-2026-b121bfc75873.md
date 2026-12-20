# scr1 ahb wrapper

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0C07A6D2B047FF4F`
> Repository: bysmaks/OzonCTF-2026
> Original path: reverse/cisc-v/src/dev/scr1/sim/verilator_wrap/scr1_ahb_wrapper.c
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/reverse/cisc-v/src/dev/scr1/sim/verilator_wrap/scr1_ahb_wrapper.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

include  include  include "Vscr1_top_tb_ahb.h" ifdef VCD_TRACE include "verilated_vcd_c.h" endif // #ifdef VCD_TRACE define STRINGIFY(s) _STRINGIFY(s) define _STRINGIFY(s) #s ifdef VCD_TRACE ifdef TRACE_LVLV else endif // #ifdef TRACE_LVLV ifdef VCD_FNAME

## Concept

include  include  include "Vscr1_top_tb_ahb.h" ifdef VCD_TRACE include "verilated_vcd_c.h" endif // #ifdef VCD_TRACE define STRINGIFY(s) _STRINGIFY(s) define _STRINGIFY(s) #s ifdef VCD_TRACE ifdef TRACE_LVLV else endif // #ifdef TRACE_LVLV ifdef VCD_FNAME

## Objective

Use the documented scr1 ahb wrapper script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- scr1 ahb wrapper
- reverse_engineering
- scr1 axi wrapper

## Phases

### analysis: Review the documented script

include  include  include "Vscr1_top_tb_ahb.h" ifdef VCD_TRACE include "verilated_vcd_c.h" endif // #ifdef VCD_TRACE define STRINGIFY(s) _STRINGIFY(s) define _STRINGIFY(s) #s ifdef VCD_TRACE ifdef TRACE_LVLV else endif // #ifdef TRACE_LVLV ifdef VCD_FNAME

**Expected:** The script's inputs and assumptions match the target.

### exploitation: scr1 ahb wrapper

Run the documented scr1 ahb wrapper script with challenge-specific values.

```c
#include 
#include 
#include "Vscr1_top_tb_ahb.h"
#ifdef VCD_TRACE
#include "verilated_vcd_c.h"
#endif // #ifdef VCD_TRACE

#define STRINGIFY(s) _STRINGIFY(s)
#define _STRINGIFY(s) #s

Vscr1_top_tb_ahb *top;

vluint64_t main_time = 0;

int main(int argc, char** argv) {
    Verilated::commandArgs(argc, argv);

    top = new Vscr1_top_tb_ahb;

#ifdef VCD_TRACE
    Verilated::traceEverOn(true);
    VerilatedVcdC* tfp = new VerilatedVcdC;
#ifdef TRACE_LVLV
    top->trace(tfp, TRACE_LVLV);
#else
    top->trace(tfp, 99);  // Trace 99 levels of hierarchy by default
#endif // #ifdef TRACE_LVLV

#ifdef VCD_FNAME
    tfp->open(STRINGIFY(VCD_FNAME));
#else
    tfp->open("./simx.vcd");
#endif // #ifdef VCD_FNAME
#endif // #ifdef VCD_TRACE

    while (!Verilated::gotFinish()) {
        if ((main_time % 10) == 1) {
            top->clk = 1;
        }
        if ((main_time % 10) == 6) {
            top->clk = 0;
        }
        top->eval();
        main_time++;
#ifdef VCD_TRACE
        tfp->dump(main_time);
#endif // #ifdef VCD_TRACE
    }
    top->final();
#ifdef VCD_TRACE
    tfp->close();
#endif // #ifdef VCD_TRACE
    delete top;
}
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

include  include  include "Vscr1_top_tb_axi.h" ifdef VCD_TRACE include "verilated_vcd_c.h" endif // #ifdef VCD_TRACE define STRINGIFY(s) _STRINGIFY(s) define _STRINGIFY(s) #s ifdef VCD_TRACE ifdef TRACE_LVLV else endif // #ifdef TRACE_LVLV ifdef VCD_FNAME

**Expected:** The script's inputs and assumptions match the target.

### exploitation: scr1 axi wrapper

Run the documented scr1 axi wrapper script with challenge-specific values.

```c
#include 
#include 
#include "Vscr1_top_tb_axi.h"
#ifdef VCD_TRACE
#include "verilated_vcd_c.h"
#endif // #ifdef VCD_TRACE

#define STRINGIFY(s) _STRINGIFY(s)
#define _STRINGIFY(s) #s

Vscr1_top_tb_axi *top;

vluint64_t main_time = 0;

int main(int argc, char** argv) {
    Verilated::commandArgs(argc, argv);

    top = new Vscr1_top_tb_axi;
#ifdef VCD_TRACE
    Verilated::traceEverOn(true);
    VerilatedVcdC* tfp = new VerilatedVcdC;
#ifdef TRACE_LVLV
    top->trace(tfp, TRACE_LVLV);
#else
    top->trace(tfp, 99);  // Trace 99 levels of hierarchy by default
#endif // #ifdef TRACE_LVLV

#ifdef VCD_FNAME
    tfp->open(STRINGIFY(VCD_FNAME));
#else
    tfp->open("./simx.vcd");
#endif // #ifdef VCD_FNAME
#endif // #ifdef VCD_TRACE

    while (!Verilated::gotFinish()) {
        if ((main_time % 10) == 1) {
            top->clk = 1;
        }
        if ((main_time % 10) == 6) {
            top->clk = 0;
        }
        top->eval();
        main_time++;
#ifdef VCD_TRACE
        tfp->dump(main_time);
#endif // #ifdef VCD_TRACE
    }
    top->final();
#ifdef VCD_TRACE
    tfp->close();
#endif // #ifdef VCD_TRACE
    delete top;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `reverse/cisc-v/src/dev/scr1/sim/verilator_wrap/scr1_ahb_wrapper.c`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/reverse/cisc-v/src/dev/scr1/sim/verilator_wrap/scr1_ahb_wrapper.c
- Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/reverse/cisc-v/src/dev/scr1/sim/verilator_wrap/scr1_axi_wrapper.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

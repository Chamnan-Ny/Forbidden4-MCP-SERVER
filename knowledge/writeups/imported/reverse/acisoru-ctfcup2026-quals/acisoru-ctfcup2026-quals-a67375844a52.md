# g(x, y) on Xilinx Versal (DSP58) over UART

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C381923BA947F095`
> Repository: acisoru/ctfcup2026-quals
> Original path: reverse/21st-century-man/src/generator/dsp58/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/reverse/21st-century-man/src/generator/dsp58/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Defaults: PART=xcvc1902-vsva2197-2MP-e-S (VCK190), 250 MHz PL clock from the CIPS, 115200 baud. Set the two UART pins in constraints/uart_pins.xdc first; place & route stops with a message until they are set. Program with Vivado Hardware Manager or program_device using firmware.pdi.

## Concept

Defaults: PART=xcvc1902-vsva2197-2MP-e-S (VCK190), 250 MHz PL clock from the CIPS, 115200 baud. Set the two UART pins in constraints/uart_pins.xdc first; place & route stops with a message until they are set. Program with Vivado Hardware Manager or program_device using firmware.pdi.

## Objective

Reproduce the documented solution for g(x, y) on Xilinx Versal (DSP58) over UART and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Build
- Protocol

## Tools

python

## Phases

### analysis: Build

Defaults: PART=xcvc1902-vsva2197-2MP-e-S (VCK190), 250 MHz PL clock from the CIPS, 115200 baud. Set the two UART pins in constraints/uart_pins.xdc first; place & route stops with a message until they are set. Program with Vivado Hardware Manager or program_device using firmware.pdi.

```bash
cd build
make                      # vitis-run (HLS) -> synth.dcp -> routed.dcp -> firmware.pdi
make PART=xcve2802-vsvh1760-2MP-e-S CLK_MHZ=200 BAUD=921600   # other device / clock / baud
make MODEL=../model/other.json      # new text: regenerates the ROMs first
make csim                 # C model vs reference (g++ only)
make sim                  # UART RTL simulation (iverilog)
make emulator             # desktop emulator for host/g_client.py
make clean
```

### analysis: Protocol

Little endian, IEEE-754 fp32 / int32, 8N1. g spans hundreds of orders of magnitude over the box (2^-15 inside a letter, 2^271 at its edge), so the reply carries its own exponent instead of a plain float.

```bash
python3 host/g_client.py --port /dev/ttyUSB0 --at 0.3,0.4
python3 host/g_client.py --port /dev/ttyUSB0 --scan model/hello.json     # ASCII picture of the inside flag
python3 host/g_client.py --port /dev/ttyUSB0 --check model/hello.json    # vs double precision
python3 host/g_client.py --emulator build/g_uart_emulator --scan model/hello.json   # no board
```

**Expected:** request  A5 | x[4] | y[4] | xor(x,y bytes)                           10 bytes
reply    5A | re[4] | im[4] | e[4] | flags | xor(bytes 1..13)        15 bytes

g(x + iy) = (re + i*im) * 2^e,   max(|re|, |im|) in [1, 2)
flags: 0x01 |g| < 1 (inside the smoothed text)   0x02 pole (re = im = NaN)
       0x04 g = 0 (a zero)                       0x80 bad request checksum

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `reverse/21st-century-man/src/generator/dsp58/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/reverse/21st-century-man/src/generator/dsp58/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

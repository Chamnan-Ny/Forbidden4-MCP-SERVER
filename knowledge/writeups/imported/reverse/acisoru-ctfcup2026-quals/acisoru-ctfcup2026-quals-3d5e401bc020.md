# g(x, y) on an iCE40 over UART, and back to C++

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3799AF687883BF2`
> Repository: acisoru/ctfcup2026-quals
> Original path: reverse/21st-century-man/src/generator/ice40/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/reverse/21st-century-man/src/generator/ice40/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

The model is the flag text, made with the generator in ../lemniscate: 39 glyphs need a high degree; --holes keep leaves the counters as holes (one pole each) instead of slitting them open, which is what keeps the letters readable with ~75 zeros per glyph (model/flag_preview.png is |g| < 1 of the final model). tools/scale_model.py then scales the text into the evaluator's [-4, 4) range (the raw text is 39 units wide) and rounds every zero and pole to a multiple of 2^-12, the resolution of the ROM, so that model/flag.json is exactly the function the hardware computes. CLK_MHZ and BAUD only set the UART bit period (CLK_MHZ*1e6/BAUD clocks per bit, 217 for the defaults); the arithmetic is clock-

## Concept

The model is the flag text, made with the generator in ../lemniscate: 39 glyphs need a high degree; --holes keep leaves the counters as holes (one pole each) instead of slitting them open, which is what keeps the letters readable with ~75 zeros per glyph (model/flag_preview.png is |g| < 1 of the final model). tools/scale_model.py then scales the text into the evaluator's [-4, 4) range (the raw text is 39 units wide) and rounds every zero and pole to a multiple of 2^-12, the resolution of the ROM, so that model/flag.json is exactly the function the hardware computes. CLK_MHZ and BAUD only set the UART bit period (CLK_MHZ*1e6/BAUD clocks per bit, 217 for the defaults); the arithmetic is clock-

## Objective

Reproduce the documented solution for g(x, y) on an iCE40 over UART, and back to C++ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Build
- Build (command 2)
- Bitstream -> C++ -> device
- Bitstream -> C++ -> device (command 2)

## Tools

python, docker

## Phases

### analysis: Build

The model is the flag text, made with the generator in ../lemniscate: 39 glyphs need a high degree; --holes keep leaves the counters as holes (one pole each) instead of slitting them open, which is what keeps the letters readable with ~75 zeros per glyph (model/flag_preview.png is |g| < 1 of the final model). tools/scale_model.py then scales the text into the evaluator's [-4, 4) range (the raw text is 39 units wide) and rounds every zero and pole to a multiple of 2^-12, the resolution of the ROM

```bash
make                                   # -> build/g.bin  (CLK_MHZ=200 BAUD=921600 UP5K/SG48 by default)
make CLK_MHZ=200 BAUD=921600 DEVICE=up5k PACKAGE=sg48 MODEL_RAW=model/flag_raw.json
make DEVICE=hx8k PACKAGE=ct256         # the other supported part (pcf/hx8k_ct256.pcf)
make sim                               # RTL regression, iverilog, every 7th of 3000 reference points
```

### analysis: Build (command 2)

The model is the flag text, made with the generator in ../lemniscate: 39 glyphs need a high degree; --holes keep leaves the counters as holes (one pole each) instead of slitting them open, which is what keeps the letters readable with ~75 zeros per glyph (model/flag_preview.png is |g| < 1 of the final model). tools/scale_model.py then scales the text into the evaluator's [-4, 4) range (the raw text is 39 units wide) and rounds every zero and pole to a multiple of 2^-12, the resolution of the ROM

```bash
text_lemniscate build '<REDACTED_FLAG>' -d 2940 --holes keep --spacing 0.3 \
    --no-map --model model/flag_raw.json
```

### analysis: Bitstream -> C++ -> device

tools/bitstream2cxx.sh bitstream.bin out_dir [-p pins.pcf] writes: out_dir/design.asc — the unpacked configuration (iceunpack), out_dir/design.v — a Verilog netlist of the chip (icebox_vlog): every LUT as an assign, every flip-flop as an always, the 29 SB_RAM40_4K blocks with their INIT_* contents, i.e. the coefficient ROM, out_dir/design.cc, design.h — the chip as a C++ class (yosys write_cxxrtl over the netlist plus yosys' own ice40/cells_sim.v models), plus the cxxrtl/ runtime headers, so the

```bash
make cxx          # tools/bitstream2cxx.sh build/g.bin build/cxx   (~1 min)
make device       # tools/run_device.sh build/cxx: compiles (several minutes) and runs
```

### analysis: Bitstream -> C++ -> device (command 2)

tools/bitstream2cxx.sh bitstream.bin out_dir [-p pins.pcf] writes: out_dir/design.asc — the unpacked configuration (iceunpack), out_dir/design.v — a Verilog netlist of the chip (icebox_vlog): every LUT as an assign, every flip-flop as an always, the 29 SB_RAM40_4K blocks with their INIT_* contents, i.e. the coefficient ROM, out_dir/design.cc, design.h — the chip as a C++ class (yosys write_cxxrtl over the netlist plus yosys' own ice40/cells_sim.v models), plus the cxxrtl/ runtime headers, so the

```bash
make device &                                            # prints /dev/pts/N, symlink build/g_uart
python3 ../dsp58/host/g_client.py --port build/g_uart --baud 921600 --timeout 60 --at 0,0
python3 ../dsp58/host/g_client.py --port build/g_uart --baud 921600 --timeout 60 --scan model/flag.json
make check                                               # 200 random points vs double precision
cargo run --manifest-path ../../problem/Cargo.toml -- --port build/g_uart       # the drawing checker
```

### analysis: Protocol

Identical to ../dsp58 (little endian, fp32 / int32, 8N1):

**Expected:** request  A5 | x[4] | y[4] | xor(x,y bytes)                           10 bytes
reply    5A | re[4] | im[4] | e[4] | flags | xor(bytes 1..13)        15 bytes
g(x + iy) = (re + i*im) * 2^e,  max(|re|, |im|) in [1, 2)
flags: 0x01 |g| < 1   0x02 pole (re = im = NaN)   0x04 zero   0x80 bad request checksum

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `reverse/21st-century-man/src/generator/ice40/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/reverse/21st-century-man/src/generator/ice40/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

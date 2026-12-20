---
id: reverse-fpga-bitstream-icestorm-trellis
name: FPGA bitstream and gateware reverse engineering
description: "Identify Lattice/Xilinx bitstreams and SPI flash images, unpack configuration memory to tiles and LUTs, recover BRAM contents and state machines, and reconstruct verification logic."
category: reverse
triggers: ["fpga", "bitstream", "ice40", "ecp5", "icestorm", "trellis", "project x-ray", "verilog", "vhdl", "lut", "cram", "gateware"]
tools: ["python3"]
optional_tools: ["python3", "iceunpack", "icebox_vlog", "icepack", "ecpunpack", "ecppack", "yosys", "nextpnr-ice40", "nextpnr-ecp5", "openFPGALoader", "openocd"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [reverse-category-overview, gap-reverse-plc]
references: [skill:reverse-category-overview, skill:gap-reverse-plc]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://prjicestorm.readthedocs.io/en/latest/overview.html"
source_license: "Reference-documentation"
---
# FPGA bitstream and gateware reverse engineering

Use for FPGA bitstream captures, SPI flash dumps, `.bin`/`.svf`/`.bit` files, or HDL-related CTF artifacts.

## Workflow

1. **Identify vendor, family, and container.** Search for bitstream framing: iCE40 starts with `FF 00` comment section and command token `7EAA997E`; ECP5 uses preamble `FFFFBDB3` and big-endian commands; Xilinx uses sync word `AA995566`; Intel/Altera has its own header. Check SPI flash dumps for a bitstream header at offset 0 or after a bootloader, and inspect JTAG IDCODE in the bitstream header.
2. **Unpack configuration memory.** For iCE40 use `iceunpack` to produce `.asc`, then `icebox_vlog` to render a gate-level Verilog netlist; inspect tiles of type LOGIC/IO/RAM. For ECP5 use `ecpunpack`/`pytrellis` with the Project Trellis database; for Xilinx use Project X-Ray plus `bit2fasm`/`fasm2asm` workflows. Record device package and bitstream options (CRC, compression, security bits, boot address).
3. **Extract logic and memory.** Decode LUT INIT bits, carry chains, flip-flops, IO standards, PLL/DSP settings, and BRAM/SPROM initialization. BRAM contents often hold a magic string, key, or flag. Trace state machines and compare datapath width to flag characters.
4. **Attack or reconstruct.** If the bitstream patches a checker, find the comparator constants or LUT equation that decides success, then either solve the logic equation, derive the flag from BRAM/LUT truth tables, or patch a copy of the bitstream and simulate/resynthesize to validate.
5. **Verify.** Validate the recovered logic in Yosys simulation or against known-good writes, and compute hashes of extracted BRAM/LUT data. Record bitstream offsets, tile coordinates, and the signal path from input to output.

## Research basis

- Primary reference: https://prjicestorm.readthedocs.io/en/latest/overview.html and https://prjicestorm.readthedocs.io/en/latest/format.html
- Secondary reference: https://prjtrellis.readthedocs.io/en/latest/architecture/bitstream_format.html and https://prjtrellis.readthedocs.io/en/latest/libtrellis/overview.html
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
hits = []
if bytes.fromhex("7eaa997e") in data:
    hits.append("ice40_bitstream_token")
if bytes.fromhex("ffffbdb3") in data:
    hits.append("ecp5_bitstream_preamble")
if bytes.fromhex("aa995566") in data:
    hits.append("xilinx_sync_word")
for term in [b"iCE40", b"ECP5", b"Lattice", b"Xilinx", b"Altera", b"BRAM", b"INIT_", b"LUT"]:
    if term.lower() in data.lower():
        hits.append("text:" + term.decode())
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "fpga_signals:", hits)
print("next: identify device/package, unpack to .asc/fasm, inspect LOGIC/BRAM tiles and INIT values")
```

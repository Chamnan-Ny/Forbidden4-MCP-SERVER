# Pwn2Win CTF 2016: Timekeeper's Lock

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8519C76EE1EEDCDA`
> Repository: ctfs/write-ups-2016
> Original path: pwn2win-ctf-2016/reverse/timekeeperslock-600/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/pwn2win-ctf-2016/reverse/timekeeperslock-600/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Pwn 2 Win CTF 2016
**Difficulty:** 

## Description

Some tools and libraries must be installed in order to run this write-up. Download and build IceStorm. Set the ICESTORM environment variable to the IceStorm repository path. Install Verilator. Install Python 3.

## Concept

Some tools and libraries must be installed in order to run this write-up. Download and build IceStorm. Set the ICESTORM environment variable to the IceStorm repository path. Install Verilator. Install Python 3.

## Objective

Reproduce the documented solution for Pwn2Win CTF 2016: Timekeeper's Lock and recover the flag.

## Prerequisites

- Some tools and libraries must be installed in order to run this write-up. Download and build IceStorm. Set the ICESTORM environment variable to the IceStorm repository path. Install Verilator. Install Python 3. Install: sudo apt-get install libftdi-dev; sudo apt-get install verilator; sudo apt-get install python3

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Preparing the environment
- Preparing the environment (command 2)
- Reversing the FPGA bitfile
- Simulating the circuit given an input

## Tools

wget, python, file, git

## Phases

### analysis: Preparing the environment

Some tools and libraries must be installed in order to run this write-up. Download and build IceStorm. Set the ICESTORM environment variable to the IceStorm repository path. Install Verilator. Install Python 3.

Documented artifact:
sudo apt-get install libftdi-dev
mkdir -p ~/git; cd ~/git
git clone https://github.com/cliffordwolf/icestorm.git
cd icestorm
git checkout -b ctf eb85e29ff0ca7b9031cf21db3dccaa70b7ef567a
make CXX=g++

**Expected:** sudo apt-get install verilator
...
sudo apt-get install python3

### analysis: Preparing the environment (command 2)

Some tools and libraries must be installed in order to run this write-up. Download and build IceStorm. Set the ICESTORM environment variable to the IceStorm repository path. Install Verilator. Install Python 3.

```bash
export ICESTORM=$HOME/git/icestorm
```

**Expected:** sudo apt-get install verilator
...
sudo apt-get install python3

### analysis: Reversing the FPGA bitfile

We have chosen the iCE40HX8K-CT256 chip to implement this challenge because mature and modern reverse engineering tools are available for it. The iceunpack and icebox_vlog.py tools from IceStorm are able to transform the FPGA bitfile into an equivalent circuit in Verilog RTL. This write-up provides a Makefile target to run these tools. Just type:

```bash
make chip.v
```

### analysis: Simulating the circuit given an input

First, the competitor was expected to set up a working simulation of the FPGA circuit. We provided the sample key mainly to allow such a simulation to be more easily validated, as our circuit has no output pins for flagging errors such as malformed UART signals or NMEA sentences. The circuit could be simulated with any Verilog simulator, in particular free-software ones, such as iverilog and verilator. However, iverilog is very slow for simulating such a large and complex (decomposed) circuit. A

```bash
make sim_input
```

**Expected:** gtkwave dump.vcd

### analysis: Simulating the circuit given an input (command 2)

First, the competitor was expected to set up a working simulation of the FPGA circuit. We provided the sample key mainly to allow such a simulation to be more easily validated, as our circuit has no output pins for flagging errors such as malformed UART signals or NMEA sentences. The circuit could be simulated with any Verilog simulator, in particular free-software ones, such as iverilog and verilator. However, iverilog is very slow for simulating such a large and complex (decomposed) circuit. A

```bash
./sim_input 01cd9de119e1231e29b0972a618da6c79fc1f3bd96cee86c93a8068bdc5e4c59 \
  '$GPRMC,110000.000,A,1547.9730,S,4751.8510,W,0.02,31.66,010415,,,A*61' \
  dump.vcd
lock: 1
```

**Expected:** gtkwave dump.vcd

### analysis: Gathering information about registers

By typing: Our Makefile runs a very simple parser which gathers a list of all the registers present in the chip.v file and their enable signals. The script also prints the table below. Taking into account the behavior observed for the enable signals in the simulation waveforms and the fact that the size of the key is 256 bits, the table above provides evidence that: Registers enabled by signal n6 probably hold the key typed in the keypad, as this signal is activated on each keystroke. Registers

```bash
make reginfo.h
```

### analysis: Locating keypad registers

Although at this point we have evidence that registers enabled by n6 hold the key typed in the keypad, important issues remain: The key might have suffered some transformation before being stored in the registers. We still cannot be sure that the key is stored exactly as typed. Even if the key is stored exactly as typed, simply knowing which are the members of the unordered set of 256 registers does not help much, since they can be ordered in any of 256! possible permutations. If the key is tran

```bash
make -j8 keypad_regs.h
```

### analysis: Reproducing the plots

If you intend to plot the figures above, first install the following scientific libraries for Python 3: Then run the corresponding Makefile target for each figure.

**Expected:** sudo apt-get install python3-matplotlib python3-scipy python3-pip
sudo -H python3 -m pip install lmfit

### analysis: The Trickster's Way

If we assume the correct key is stored in the unordered set of registers enabled by n4, the same issues we encountered when locating keypad registers arise again. The key bits might be ordered in any of the 256! possible permutations. Brute-forcing the correct order is computationally infeasible. Therefore, we need to find an efficient way to sort the key bits. First, we put the circuit into a state in which the door is open, by providing as inputs to the simulation the sample key given in the p

```bash
make extract_hash
```

### analysis: The Trickster's Way (command 2)

If we assume the correct key is stored in the unordered set of registers enabled by n4, the same issues we encountered when locating keypad registers arise again. The key bits might be ordered in any of the 256! possible permutations. Brute-forcing the correct order is computationally infeasible. Therefore, we need to find an efficient way to sort the key bits. First, we put the circuit into a state in which the door is open, by providing as inputs to the simulation the sample key given in the p

```bash
./extract_hash 1100 010415
01cd9de119e1231e29b0972a618da6c79fc1f3bd96cee86c93a8068bdc5e4c59
```

### analysis: The Mathematician's Way

Although the method we just explained is very efficient and relatively easy to implement, it is not general, and would not work: If no sample key was provided in the problem's statement. If the registers holding the correct key did not held it exactly as expected to be typed by the user, e.g. if the hash suffered some final transformation before being compared to keypad bits. A more general approach is to remember that the problem of finding a set of inputs such that the output of an arbitrary d

Documented artifact:
sudo apt-add-repository ppa:pypy/ppa && sudo apt-get update
sudo apt-get install pypy
wget https://bootstrap.pypa.io/get-pip.py && sudo -H pypy get-pip.py
sudo -H pypy -m pip install grako
sudo apt-get install minisat

**Expected:** output of an arbitrary digital circuit goes to logical high is a boolean satisfiability problem.

### analysis: The Mathematician's Way (command 2)

Although the method we just explained is very efficient and relatively easy to implement, it is not general, and would not work: If no sample key was provided in the problem's statement. If the registers holding the correct key did not held it exactly as expected to be typed by the user, e.g. if the hash suffered some final transformation before being compared to keypad bits. A more general approach is to remember that the problem of finding a set of inputs such that the output of an arbitrary d

```bash
make solve_hash
```

**Expected:** output of an arbitrary digital circuit goes to logical high is a boolean satisfiability problem.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `pwn2win-ctf-2016/reverse/timekeeperslock-600/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/pwn2win-ctf-2016/reverse/timekeeperslock-600/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Protocol

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4DA640BDB13657FB`
> Repository: google/google-ctf
> Original path: 2020/quals/hardware-registers/src/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2020/quals/hardware-registers/src/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2020
**Difficulty:** 

## Description

Request mode of operation (target only) Debugger session, enables Debugger commands, will put FLAG_FOOBAR as the flag. Allowed only once as first command. Challenge mode, Debugger commands are disabled, will put Challenge's flag. Allowed only once as first command. Terminate Session by the client. Might be run at any time.

## Concept

Request mode of operation (target only) Debugger session, enables Debugger commands, will put FLAG_FOOBAR as the flag. Allowed only once as first command. Challenge mode, Debugger commands are disabled, will put Challenge's flag. Allowed only once as first command. Terminate Session by the client. Might be run at any time.

## Objective

Reproduce the documented solution for Protocol and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Mode of operation
- Messages
- Application
- Debugger

## Phases

### analysis: Mode of operation

Request mode of operation (target only) Debugger session, enables Debugger commands, will put FLAG_FOOBAR as the flag. Allowed only once as first command. Challenge mode, Debugger commands are disabled, will put Challenge's flag. Allowed only once as first command. Terminate Session by the client. Might be run at any time.

**Expected:** &M
...
&D
...
&C
...
&T

### analysis: Messages

Exception message passed to the client before session close. Might be triggered by wrong command from the client or generic exception in emulator. Info text from the target.

**Expected:** !ERROR TEXT$
...
#INFO TEXT$

### analysis: Application

Writing one unsigned char (in hex XX) (input for server and output for client):

**Expected:** @WXX

### analysis: Debugger

Generic answer for Step, Stop, Continue and Breakpoint hit from the Debugger. Contains information of PC, SP, Flags and registers values in HEX representation. Continue. Run the execution flow until Stop command received, Breakpoint or Exception occurs. Stop. Will interrupt previously issued Cont command. Trace toggle. Will print the registers state on each instruction run. Hit the Breakpoint NNNN (target only) Break point info in response to List Breakpoints (target only). The "+" sign means en

Documented artifact:
*R|NN=VVVV,NN=VVVV$

**Expected:** *I|CYCLES,PC,SP,FLAGS,R0,...,R31,[SP]$
*I|CYCLES,PC,SP,FLAGS,R0,...,R31$
...
*S|NUMBER$
...
*C
...
*K
...
*T
...
*B|NNNN
...
*B#$
*B#-ADDR1$
*B#+ADDR1-ADDR2$
...
*B?
...
*B+ADDR
...
*B-NNNN
...
*B!NNNN
...
*R?
...
*X|ADDR
...
*X|FFFF..FF$

## Source

- Repository: `google/google-ctf`
- Path: `2020/quals/hardware-registers/src/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2020/quals/hardware-registers/src/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

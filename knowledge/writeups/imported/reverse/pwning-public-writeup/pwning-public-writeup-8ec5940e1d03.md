# hellomike

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82779613891E06A8`
> Repository: pwning/public-writeup
> Original path: 9447ctf2014/reversing/hellomike/hellomike.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2014/reversing/hellomike/hellomike.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 9447 CTF 2014
**Difficulty:** 

## Description

hellomike hellomike.beam is an Erlang bytecode file. A quick escript hellomike.beam will run it and reveal this to be a find-the-serial style challenge. It doesn't look like any Erlang bytecode decompilers exist (except for debug .beam files, which hellomike.beam is not), but we'd at least like to disassemble this into mnemonic form. Some googling reveals that Erlang has a built-in disassembler: The io:format bit removes the pretty-priniting limits; otherwise, the actual output would contain ellipses similar to the above. Niche languages always suffer from a lack of documentation, but I found an only slightly out-of-date writeup of how the BEAM VM works and its opcodes. http://synrc.com/publications/cat/Functional%20Languages/Erlang/beam.txt (Note that, compared to the beam_disasm output, argument order is somtimes different and there are missing opcodes.) Other documentation I used was

## Concept

hellomike hellomike.beam is an Erlang bytecode file. A quick escript hellomike.beam will run it and reveal this to be a find-the-serial style challenge. It doesn't look like any Erlang bytecode decompilers exist (except for debug .beam files, which hellomike.beam is not), but we'd at least like to disassemble this into mnemonic form. Some googling reveals that Erlang has a built-in disassembler: The io:format bit removes the pretty-priniting limits; otherwise, the actual output would contain ellipses similar to the above. Niche languages always suffer from a lack of documentation, but I found an only slightly out-of-date writeup of how the BEAM VM works and its opcodes. http://synrc.com/publications/cat/Functional%20Languages/Erlang/beam.txt (Note that, compared to the beam_disasm output, argument order is somtimes different and there are missing opcodes.) Other documentation I used was

## Objective

Reproduce the documented solution for hellomike and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** $ erl
Erlang/OTP 17 [erts-6.2] [source] [64-bit] [smp:8:8] [async-threads:10] [hipe] [kernel-poll:false]

Eshell V6.2  (abort with ^G)
1> io:format("~p~n",[beam_disasm:file("hellomike.beam")]).
{beam_file,hellomike,
           [{main,1,318},{module_info,0,342},{module_info,1,344}],
           [{vsn,[175001235647749787802935055027724804216]}],
           [{options,[{outdir,"/tmp"}]},
           ...
           {test,is_nonempty_list,{f,340},[{x,0}]},
           {get_list,{x,0},{x,1},{x,2}},
           {test,is_nil,{f,317},[{...}]},
           {allocate_zero,6,2},
           {move,{literal,...},{...}},
           ...

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** {select_val,{x,3},
                                   {f,56},
                                   {list,[{integer,51},
                                          {f,7},
                                          {integer,65},
                                          {f,8},
                                          {integer,70},
                                          {f,9},
                                          {integer,49},
                                          {f,10},
                                          {integer,67},
                                          {f,11},
                                          {integer,54},
                                          {f,12}]}},

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** {label,7}, %% A target of one of the switch statements
                       remove_message,
                       {test_heap,3,5},
                       {bif,self,nofail,[],{x,0}}, %% Sets the message target to "self"
                       {put_tuple,2,{x,1}},
                       {put,{integer,2}},
                       {put,{x,4}},
                       {line,3},
                       send, %% Sends the message (2, {x,4}). For every chunk, this is (, string[1:])
                       {move,{y,1},{x,0}},
                       {call_last,1,{hellomike,nfa_0,1},2}, %% A recursive tail-call to the begining of the function.

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** {put,{atom,success}},
                       {move,{y,1},{x,0}},
                       {line,66},
                       send,
                       {deallocate,2},
                       return,

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```text
table_x = { # Example table; real tables have more entries.
  0: {'A' : [0], 'B' : [1], 'C' : [0,1,2]},
  1: {'1' : [2,3], '2' : [0]},
  2: {'8' : [0]}
}
table_x_accept = {1, 2} # If the string becomes empty on these vertices, the NFA accepts the string.
def nfa_x():
  queue = [(0, argv[1])] # The first item is inserted by the Erlang `main`
  while queue:
    vertex, input = queue.pop(0)
    if len(input) == 0:
      return SUCCESS if vertex in table_x_accept else None
    t = table_x[vertex].get(input[0])
    if t is not None:
      queue.extend((i,input[1:]) for i in t)
  return None
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
success = 9999 # Vertices to represent accept state or fail state.
failure = 1234

nfa_0 = {
  ...
  (1, '9'): [2],
  (1, '1'): [2],
  (1, '8'): [2],
  (2, '\x00'): [failure], # I use '\x00' to represent the last edge to success or failure.
  (2, 'A'): [3],
  (2, '3'): [1],
  (2, '1'): [0],
  (2, 'C'): [1, 3],
  (2, 'F'): [1, 3],
  (2, 'E'): [0, 3],
  ...
}

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2014/reversing/hellomike/hellomike.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2014/reversing/hellomike/hellomike.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

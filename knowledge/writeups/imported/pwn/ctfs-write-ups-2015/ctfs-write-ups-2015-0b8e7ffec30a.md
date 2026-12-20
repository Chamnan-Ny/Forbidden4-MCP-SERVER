# ASIS Quals CTF 2015: Saw this -1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74864C126BB03919`
> Repository: ctfs/write-ups-2015
> Original path: asis-quals-ctf-2015/pwn/saw-this-1/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/pwn/saw-this-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** Asis Quals CTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups: (Common understanding) (Detailed understanding + python solution base) (C-Code, IDA decompiled output) (IDA decompiled output)

## Concept

by polym This writeup is based on following writeups: (Common understanding) (Detailed understanding + python solution base) (C-Code, IDA decompiled output) (IDA decompiled output)

## Objective

Reproduce the documented solution for ASIS Quals CTF 2015: Saw this -1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

netcat, python, gdb, file, radare2, ltrace

## Phases

### analysis: Meta

Keywords: Off-By-One (obo) for username in input function starting at 0x400B37 Pseudo Random Number Generator (prng) - seed leak We are given a xz compressed tar archive containing a x86-64bit stripped ELF for Linux: Running it: We can provide a username as well as guess a varying amount of numbers. Decompiling it with radare2 to see the application flow: PS: You can also decompile it using IDA to get a better C code representation of the binary as done in this or this writeup. We see the follow

```bash
unxz < sawthis_cdc323fa79278bcd63e91156dd83e91c | tar xvf -
saw/
saw/ld-linux-x86-64.so.2
saw/libc.so.6
saw/sawthis
cd saw/
file sawthis
sawthis: ELF 64-bit LSB  executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=e82f3cf2a0a534a51d0ea4010061595050d4be33, stripped
```

**Expected:** We see the following: main calls a function at addr.

### analysis: Meta (command 2)

Keywords: Off-By-One (obo) for username in input function starting at 0x400B37 Pseudo Random Number Generator (prng) - seed leak We are given a xz compressed tar archive containing a x86-64bit stripped ELF for Linux: Running it: We can provide a username as well as guess a varying amount of numbers. Decompiling it with radare2 to see the application flow: PS: You can also decompile it using IDA to get a better C code representation of the binary as done in this or this writeup. We see the follow

```bash
./sawthis

                           ,+,,.,.,,,.,@#
                         ##.....,..,;';,###
                         #@:###,,..'#+:,+@##
                        @#::,,::,.,,,,,+;;##@
                        @#@+'';:;:;;,;++@@#@@
                        +@@@::,#++++',,,##@##
                          ;@@:.,,,,,,,::.;.
                          .++';#+'';,,.##'
                          `+++##+'+,.@####+#':`
                          '@;;.;,:'#####+++@++##;
                       :##@#,..:###+#####@@#####+++
                     `####@@#+###@@+#+##@@@@##+#++###`
                     @#@#+#@##@@#+####+##@@@@@########;
                    ;##@@############@@##@@@@ .######+#@
                  :@#@@@@####@#########@##@@#`   @#@#+####
             .,,:##@@@@@@#########@#######@@#    @'':;#'#++
        ``...,#@:;@@@@@@; @###@@#######+#@@@#   `........#
    ,.;':.,,:;@@'+@@@+.  ,##+#@####@###@@+;:,+'+..:..:.:.`
    ,,;.+,,              ;##@########@.;#@@@@ ;:;';;+;':
      `.;:              `###@@######.'#@###@#: `.
       ,;     `,,:     +#####@###@.'##########
        .,:.```;,#  .@###@@@@@#,,+@@#@@@@#####`
               ,,`.:#;#######@@@@########@#@@#`
                  .:###'@@@@@@@;##########@#@+
                 ######@+@@@@: '###+###@@@@;,
              ++####@@@@:@.   @##++#####@@+
             +#####@@@@##@   ,@@@####@#@+,
            #@##@@@@@:,'+#',` ######@@@@.
           @####@@@# ;;'+#@########@#@@'
          @##@###@.  ,+###`:+@@######@@@
         ###+####@, #####+##+ '#@#####@
        '####@###;,'@@@+,+###@@@#####@@+'
       ;+######@@@+,@@#:'###'@###########+,
         `,@@#@@@.  ##+  ####@`@@###'. ###+#
         `@#@#+     ### .##@`#@@@@@'.   `@###
        ++@####+   ;@#+ ;##++#@@@@@`#@    @##+
       @+@'+##@##  ##+  ###'+###+#+``+@    @###
      ++@++++###,#.##+  +##@#+++#+++'#+;:.` @+##                 :@@#@@'
     #+@+'+##### `### ':## @++++++++##+++++++@###+';,`          @#' #`'##
 ,;+@@#@###+;   #####+### .++'++'++##@,:;+#######++++++++++##++#@+`'# ;#@
 @@@@@@#@+#+:`  @@######``,:@######@@@`          `,;+#######+#@@###+#' #@
     @@.        '+ # #        @@;`                          `,@@ ;###',##
     @@,      '+  '#  #`     #+@                             `#@' @# ;#@
     @@@    ;+    #.   #,   '+#                               @@' #`'#@
     :@@` ;#`    `#     #; ##@                                 +@@#@@`
      #@@#`      #+      ###+
       '#@'      #     .##@
         +@@#.  ,#  :+#@'
            ;@@@@@@@+,

 _     ___ _____ _____  _______      _____   __ ___   _____  ___ ___  ______
| |   |  _|_   _/  ___|| ___ | |    / _ \ \ / // _ \ |  __ \/ _ \|  \/  |  _|
| |   | |_  | | \ `--. | |_/ | |   / /_\ \ V // /_\ \| |  \/ /_\ | .  . | |_
| |   |  _| | |  `--. \|  __/| |   |  _  |\ / |  _  || | __|  _  | |\/| |  _|
| |___| |__ | | /\__/ /| |   | |___| | | || | | | | || |_\ | | | | |  | | |__
\_____\___/ \_/ \____/ \_|   \_____\_| |_/\_/ \_| |_/ \____\_| |_\_|  |_\___/

How can I call you? master
Welcome, master!
Choose
```

**Expected:** We see the following: main calls a function at addr.

### analysis: Meta (command 3)

Keywords: Off-By-One (obo) for username in input function starting at 0x400B37 Pseudo Random Number Generator (prng) - seed leak We are given a xz compressed tar archive containing a x86-64bit stripped ELF for Linux: Running it: We can provide a username as well as guess a varying amount of numbers. Decompiling it with radare2 to see the application flow: PS: You can also decompile it using IDA to get a better C code representation of the binary as done in this or this writeup. We see the follow

```bash
python solve.py
[+] Opening connection to localhost on port 6666: Done
Flag: <REDACTED_FLAG>
[*] Closed connection to localhost port 6666
```

**Expected:** We see the following: main calls a function at addr.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `asis-quals-ctf-2015/pwn/saw-this-1/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/pwn/saw-this-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

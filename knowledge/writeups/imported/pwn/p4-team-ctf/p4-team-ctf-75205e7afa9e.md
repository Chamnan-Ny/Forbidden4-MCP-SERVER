# Get started (pwn 100)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-08512AE9BA47198F`
> Repository: p4-team/ctf
> Original path: 2016-12-17-3dsctf/pwn_100_get_started/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-17-3dsctf/pwn_100_get_started/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** 2016 12 17 3 Dsctf
**Difficulty:** 

## Description

Public 2016 12 17 3 dsctf write-up for Get started (pwn 100).

## Concept

Public 2016 12 17 3 dsctf write-up for Get started (pwn 100).

## Objective

Reproduce the documented solution for Get started (pwn 100) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

checksec

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
int main(int argc, char ** argv) {
    printf("Qual a palavrinha magica? ");
    int32_t str;
    gets((char *)&str);
    return 0;
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```asm
; function: get_flag at 0x80489a0 -- 0x8048a1f
0x80489a0:   56                                 	push esi
0x80489a1:   83 ec 08                           	sub esp, 0x8
0x80489a4:   81 7c 24 10 4f d6 8c 30            	cmp dword [ esp + 0x10 ], 0x308cd64f
0x80489ac:   75 67                              	jnz 0x8048a15 
0x80489ae:   81 7c 24 14 d1 19 57 19            	cmp dword [ esp + 0x14 ], 0x195719d1
0x80489b6:   75 5d                              	jnz 0x8048a15 
0x80489b8:   c7 44 24 04 68 dd 0c 08            	mov dword [ esp + 0x4 ], 0x80cdd68 ; "rt"
0x80489c0:   c7 04 24 88 c3 0b 08               	mov dword [ esp ], 0x80bc388 ; "flag.txt"
0x80489c7:   e8 44 6c 00 00                     	call 0x804f610 
0x80489cc:   89 c6                              	mov esi, eax
0x80489ce:   89 34 24                           	mov dword [ esp ], esi
0x80489d1:   e8 8a 87 00 00                     	call 0x8051160 
0x80489d6:   0f b6 c8                           	movzx ecx, al
0x80489d9:   81 f9 ff 00 00 00                  	cmp ecx, 0xff
0x80489df:   74 2c                              	jz 0x8048a0d 
0x80489e1:   0f be c8                           	movsx ecx, al
0x80489e4:   66                                 	
0x80489e5:   66                                 	
0x80489e6:   66                                 	
0x80489e7:   2e                                 	
0x80489e8:   0f 1f 84 00 00 00 00 00            	nop dword [ eax + eax * 0x0 + 0x0 ]
0x80489f0:   89 0c 24                           	mov dword [ esp ], ecx
0x80489f3:   e8 a8 6d 00 00                     	call 0x804f7a0 
0x80489f8:   89 34 24                           	mov dword [ esp ], esi
0x80489fb:   e8 60 87 00 00                     	call 0x8051160 
0x8048a00:   0f be c8                           	movsx ecx, al
0x8048a03:   0f b6 c0                           	movzx eax, al
0x8048a06:   3d ff 00 00 00                     	cmp eax, 0xff
0x8048a0b:   75 e3                              	jnz 0x80489f0 
0x8048a0d:   89 34 24                           	mov dword [ esp ], esi
0x8048a10:   e8 bb 67 00 00                     	call 0x804f1d0 
0x8048a15:   83 c4 08                           	add esp, 0x8
0x8048a18:   5e                                 	pop esi
0x8048a19:   c3                                 	ret
0x8048a1a:   66                                 	
0x8048a1b:   0f 1f 44 00 00                     	nop dword [ eax + eax * 0x0 + 0x0 ]
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```asm
; function: main at 0x8048a20 -- 0x8048a4f
0x8048a20:   83 ec 3c                           	sub esp, 0x3c
0x8048a23:   c7 04 24 91 c3 0b 08               	mov dword [ esp ], 0x80bc391 ; "Qual a palavrinha magica? "
0x8048a2a:   e8 b1 66 00 00                     	call 0x804f0e0 
0x8048a2f:   8d 44 24 04                        	lea eax, dword [ esp + 0x4 ]
0x8048a33:   89 04 24                           	mov dword [ esp ], eax
0x8048a36:   e8 f5 6b 00 00                     	call 0x804f630 
0x8048a3b:   31 c0                              	xor eax, eax
0x8048a3d:   83 c4 3c                           	add esp, 0x3c
0x8048a40:   c3                                 	ret
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```asm
0x80489a4:   81 7c 24 10 4f d6 8c 30            	cmp dword [ esp + 0x10 ], 0x308cd64f
0x80489ac:   75 67                              	jnz 0x8048a15 
0x80489ae:   81 7c 24 14 d1 19 57 19            	cmp dword [ esp + 0x14 ], 0x195719d1
0x80489b6:   75 5d                              	jnz 0x8048a15
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```c
int main(int argc, char ** argv) {
    printf("Qual a palavrinha magica? ");
    int32_t str;
    gets((char *)&str);
    return 0;
}
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```asm
; function: get_flag at 0x80489a0 -- 0x8048a1f
0x80489a0:   56                                 	push esi
0x80489a1:   83 ec 08                           	sub esp, 0x8
0x80489a4:   81 7c 24 10 4f d6 8c 30            	cmp dword [ esp + 0x10 ], 0x308cd64f
0x80489ac:   75 67                              	jnz 0x8048a15 
0x80489ae:   81 7c 24 14 d1 19 57 19            	cmp dword [ esp + 0x14 ], 0x195719d1
0x80489b6:   75 5d                              	jnz 0x8048a15 
0x80489b8:   c7 44 24 04 68 dd 0c 08            	mov dword [ esp + 0x4 ], 0x80cdd68 ; "rt"
0x80489c0:   c7 04 24 88 c3 0b 08               	mov dword [ esp ], 0x80bc388 ; "flag.txt"
0x80489c7:   e8 44 6c 00 00                     	call 0x804f610 
0x80489cc:   89 c6                              	mov esi, eax
0x80489ce:   89 34 24                           	mov dword [ esp ], esi
0x80489d1:   e8 8a 87 00 00                     	call 0x8051160 
0x80489d6:   0f b6 c8                           	movzx ecx, al
0x80489d9:   81 f9 ff 00 00 00                  	cmp ecx, 0xff
0x80489df:   74 2c                              	jz 0x8048a0d 
0x80489e1:   0f be c8                           	movsx ecx, al
0x80489e4:   66                                 	
0x80489e5:   66                                 	
0x80489e6:   66                                 	
0x80489e7:   2e                                 	
0x80489e8:   0f 1f 84 00 00 00 00 00            	nop dword [ eax + eax * 0x0 + 0x0 ]
0x80489f0:   89 0c 24                           	mov dword [ esp ], ecx
0x80489f3:   e8 a8 6d 00 00                     	call 0x804f7a0 
0x80489f8:   89 34 24                           	mov dword [ esp ], esi
0x80489fb:   e8 60 87 00 00                     	call 0x8051160 
0x8048a00:   0f be c8                           	movsx ecx, al
0x8048a03:   0f b6 c0                           	movzx eax, al
0x8048a06:   3d ff 00 00 00                     	cmp eax, 0xff
0x8048a0b:   75 e3                              	jnz 0x80489f0 
0x8048a0d:   89 34 24                           	mov dword [ esp ], esi
0x8048a10:   e8 bb 67 00 00                     	call 0x804f1d0 
0x8048a15:   83 c4 08                           	add esp, 0x8
0x8048a18:   5e                                 	pop esi
0x8048a19:   c3                                 	ret
0x8048a1a:   66                                 	
0x8048a1b:   0f 1f 44 00 00                     	nop dword [ eax + eax * 0x0 + 0x0 ]
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-12-17-3dsctf/pwn_100_get_started/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-12-17-3dsctf/pwn_100_get_started/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

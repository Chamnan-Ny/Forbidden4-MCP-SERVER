# OWRJail revenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80CA5BAD37BAF844`
> Repository: brunoanc/ahau-ctf-2026-writeups
> Original path: pwn/owrjail_revenge/owrjail_revenge.md
> Source: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/pwn/owrjail_revenge/owrjail_revenge.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** Unknown
**Difficulty:** 

## Description

Tal vez si fue sencillo, una validación lo hará divertido. nc {target_ip} 1339

## Concept

Tal vez si fue sencillo, una validación lo hará divertido. nc {target_ip} 1339

## Objective

Reproduce the documented solution for OWRJail revenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Análisis
- Análisis (command 2)
- Análisis (command 3)
- Extracción

## Tools

netcat, python, objdump

## Phases

### analysis: Análisis

Comencé conectándome al servicio, el cual ahora dice: Esta versión intenta impedir que enviemos la instrucción syscall. Para saber cómo lo validaba, busqué las funciones disponibles en el nuevo binario: Desensamblé has_raw_syscall con: Siguiendo su lógica vemos que recorre nuestra entrada buscando únicamente estas dos secuencias: La validación sólo se ejecuta antes de nuestro shellcode. Revisando main también vemos que el tercer argumento de mmap es 7, es decir, la memoria tiene permisos de lect

Documented artifact:
=== orwjail: revenge ===
Back again? No syscalls in your bytes, no name for the flag.
stage1>

**Expected:** lea rsi, [rip]       /* una dirección dentro de stage1 */
and rsi, -0x1000     /* mask 0xfffffffffffff000: base de la página */
add rsi, 0x100       /* dirección donde cargaremos stage2 */

### analysis: Análisis (command 2)

Comencé conectándome al servicio, el cual ahora dice: Esta versión intenta impedir que enviemos la instrucción syscall. Para saber cómo lo validaba, busqué las funciones disponibles en el nuevo binario: Desensamblé has_raw_syscall con: Siguiendo su lógica vemos que recorre nuestra entrada buscando únicamente estas dos secuencias: La validación sólo se ejecuta antes de nuestro shellcode. Revisando main también vemos que el tercer argumento de mmap es 7, es decir, la memoria tiene permisos de lect

```bash
nm -n orwjail_revenge
...
0000000000401537 t has_raw_syscall
00000000004015c9 T main
```

**Expected:** lea rsi, [rip]       /* una dirección dentro de stage1 */
and rsi, -0x1000     /* mask 0xfffffffffffff000: base de la página */
add rsi, 0x100       /* dirección donde cargaremos stage2 */

### analysis: Análisis (command 3)

Comencé conectándome al servicio, el cual ahora dice: Esta versión intenta impedir que enviemos la instrucción syscall. Para saber cómo lo validaba, busqué las funciones disponibles en el nuevo binario: Desensamblé has_raw_syscall con: Siguiendo su lógica vemos que recorre nuestra entrada buscando únicamente estas dos secuencias: La validación sólo se ejecuta antes de nuestro shellcode. Revisando main también vemos que el tercer argumento de mmap es 7, es decir, la memoria tiene permisos de lect

```bash
objdump -d -M intel orwjail_revenge
```

**Expected:** lea rsi, [rip]       /* una dirección dentro de stage1 */
and rsi, -0x1000     /* mask 0xfffffffffffff000: base de la página */
add rsi, 0x100       /* dirección donde cargaremos stage2 */

### analysis: Extracción

Teniendo ambos stages, los podemos implementar en Python (ve revenge_solve.py) y enviarlos juntos: El primer read toma exactamente los 64 bytes de stage1. Los demás bytes quedan disponibles para el read que construimos dentro del loader, por lo que terminan almacenados en el offset 0x100 y se ejecutan como stage2. Al ejecutarlo, obtenemos como salida la flag.

```python
io = remote("{target_ip}", 1339)
io.recvuntil(b"stage1> ")
io.send(stage1 + stage2)
print(io.recvall().decode(), end="")
```

## Source

- Repository: `brunoanc/ahau-ctf-2026-writeups`
- Path: `pwn/owrjail_revenge/owrjail_revenge.md`
- Commit: `3353491bacd5d51ee07ece74b7aea4c624d7bca8`
- URL: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/pwn/owrjail_revenge/owrjail_revenge.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

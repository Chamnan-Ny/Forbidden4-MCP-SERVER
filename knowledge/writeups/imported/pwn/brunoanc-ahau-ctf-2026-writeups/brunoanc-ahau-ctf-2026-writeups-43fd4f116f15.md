# OWRJail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FDA4DB797EDB3861`
> Repository: brunoanc/ahau-ctf-2026-writeups
> Original path: pwn/owrjail/owrjail.md
> Source: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/pwn/owrjail/owrjail.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** Unknown
**Difficulty:** 

## Description

Este binario ejecuta tu shellcode, ¿sencillo no? nc {target_ip} 1337 o nc {target_ip} 1338

## Concept

Este binario ejecuta tu shellcode, ¿sencillo no? nc {target_ip} 1337 o nc {target_ip} 1338

## Objective

Reproduce the documented solution for OWRJail and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Análisis
- Análisis (command 2)
- Análisis (command 3)
- Extracción

## Tools

netcat, python, pwntools, objdump

## Phases

### analysis: Análisis

Comencé conectándome al servicio, el cual dice: De entrada ya podemos saber que no podemos usar syscalls tradicionales como open y read. Además, al revisar el Dockerfile, vemos que efectivamente el nombre de la flag es aleatorio: Por lo tanto, primero tenemos que poder listar /home/ctf, que afortunadamente es el workdir del proceso. Después busqué a qué funciones teníamos acceso y cuales estaban restringidas, mediante el binario que nos dieron para descargar. Con nm encontré una función llamada

Documented artifact:
=== orwjail ===
Your shellcode runs. execve, open, openat, read... all gone.
The flag has no name you can guess. Go find it.
shellcode>

### analysis: Análisis (command 2)

Comencé conectándome al servicio, el cual dice: De entrada ya podemos saber que no podemos usar syscalls tradicionales como open y read. Además, al revisar el Dockerfile, vemos que efectivamente el nombre de la flag es aleatorio: Por lo tanto, primero tenemos que poder listar /home/ctf, que afortunadamente es el workdir del proceso. Después busqué a qué funciones teníamos acceso y cuales estaban restringidas, mediante el binario que nos dieron para descargar. Con nm encontré una función llamada

Documented artifact:
WORKDIR /home/ctf
RUN mv /home/ctf/flag.txt "/home/ctf/flag_$(tr -dc a-f0-9 < /dev/urandom | head -c 16).txt"

### analysis: Análisis (command 3)

Comencé conectándome al servicio, el cual dice: De entrada ya podemos saber que no podemos usar syscalls tradicionales como open y read. Además, al revisar el Dockerfile, vemos que efectivamente el nombre de la flag es aleatorio: Por lo tanto, primero tenemos que poder listar /home/ctf, que afortunadamente es el workdir del proceso. Después busqué a qué funciones teníamos acceso y cuales estaban restringidas, mediante el binario que nos dieron para descargar. Con nm encontré una función llamada

```bash
nm -n orwjail | grep seccomp
000000000040127b t install_seccomp
```

### analysis: Extracción

Teniendo el código conceptual, lo podemos implementa en Python (ve owrjail_solve.py) usando pwntools para ensamblar y enviar el shellcode: Al ejecutarlo, obtenemos como salida la flag.

```python
io = remote("{target_ip}", 1337)
io.recvuntil(b"shellcode> ")
io.send(shellcode)
print(io.recvall().decode(), end="")
```

## Source

- Repository: `brunoanc/ahau-ctf-2026-writeups`
- Path: `pwn/owrjail/owrjail.md`
- Commit: `3353491bacd5d51ee07ece74b7aea4c624d7bca8`
- URL: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/pwn/owrjail/owrjail.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

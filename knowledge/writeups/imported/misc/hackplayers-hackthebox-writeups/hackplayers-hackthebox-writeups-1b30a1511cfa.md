# Hawk (.102)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-06A2E4F1168A2B66`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Hawk/fiti-hawk.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Hawk/fiti-hawk.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Una vez logeados, vemos que tenemos RCE desde la edición de los posts. Subiremos por tanto una reverse shell en php (oneliner) Usando nc –lvnp 443 y la siguiente reverse shell en php, conseguiremos shell como www-data. Nota: Recuerda poner el formato del texto en PHP Code. Aunque somos www-data, podemos leer la flag de user Privesc Subimos socat a la víctima (static binaries github) y hacemos port forwarding al puerto 8082. Así accedemos a la consola. Podremos logearnos sin credenciales (por defecto no tienen pass). El error aparece porque la bbdd no está en test, sino en root. Cambiando “test” por “root” en el parámetro JDBC URL obtendremos acceso. Nota: Info con la vulnerabilidad https://m

## Concept

Una vez logeados, vemos que tenemos RCE desde la edición de los posts. Subiremos por tanto una reverse shell en php (oneliner) Usando nc –lvnp 443 y la siguiente reverse shell en php, conseguiremos shell como www-data. Nota: Recuerda poner el formato del texto en PHP Code. Aunque somos www-data, podemos leer la flag de user Privesc Subimos socat a la víctima (static binaries github) y hacemos port forwarding al puerto 8082. Así accedemos a la consola. Podremos logearnos sin credenciales (por defecto no tienen pass). El error aparece porque la bbdd no está en test, sino en root. Cambiando “test” por “root” en el parámetro JDBC URL obtendremos acceso. Nota: Info con la vulnerabilidad https://m

## Objective

Reproduce the documented solution for Hawk (.102) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

gobuster, netcat, socat, file, openssl

## Phases

### exploitation: Exploitation

Una vez logeados, vemos que tenemos RCE desde la edición de los posts. Subiremos por tanto una reverse shell en php (oneliner) Usando nc –lvnp 443 y la siguiente reverse shell en php, conseguiremos shell como www-data. Nota: Recuerda poner el formato del texto en PHP Code. Aunque somos www-data, podemos leer la flag de user Privesc Subimos socat a la víctima (static binaries github) y hacemos port forwarding al puerto 8082. Así accedemos a la consola. Podremos logearnos sin credenciales (por def

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Hawk/fiti-hawk.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Hawk/fiti-hawk.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

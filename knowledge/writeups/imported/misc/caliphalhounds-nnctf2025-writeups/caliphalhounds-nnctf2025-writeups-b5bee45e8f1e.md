# Urgencia Espacial

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CAC7C293B37E9A2C`
> Repository: CaliphalHounds/nnctf2025_writeups
> Original path: misc/Urgencia_Espacial/solver/writeup.md
> Source: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/misc/Urgencia_Espacial/solver/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Hace unas horas, el equipo de comunicaciones terrestres detectó una transmisión urgente desde la Estación Espacial Internacional (ISS). Sin embargo, el mensaje llega corrupto e ilegible. El sistema de la ISS tiene un fallo conocido: el mensaje se envía con ráfagas de ruido que corrompen partes de la información. Cada vez que intentamos recibirlo, obtenemos una versión diferente y distorsionada. Tienes acceso a la consola de recepción y solo a un número limitado de intentos antes de que el canal se bloquee. Necesitamos reconstruir el mensaje que la tripulación intenta enviarnos. Puede tratarse de una advertencia vital para la seguridad de la Tierra.

## Concept

Hace unas horas, el equipo de comunicaciones terrestres detectó una transmisión urgente desde la Estación Espacial Internacional (ISS). Sin embargo, el mensaje llega corrupto e ilegible. El sistema de la ISS tiene un fallo conocido: el mensaje se envía con ráfagas de ruido que corrompen partes de la información. Cada vez que intentamos recibirlo, obtenemos una versión diferente y distorsionada. Tienes acceso a la consola de recepción y solo a un número limitado de intentos antes de que el canal se bloquee. Necesitamos reconstruir el mensaje que la tripulación intenta enviarnos. Puede tratarse de una advertencia vital para la seguridad de la Tierra.

## Objective

Reproduce the documented solution for Urgencia Espacial and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Archivos
- Resolución

## Tools

python, pwntools

## Phases

### analysis: Archivos

server.py

```python
#!/usr/bin/env python3
import os
import sys
import binascii
import secrets
from reedsolo import RSCodec

def banner():

    print(r'''                                                                                                                                               
                     .                                    
                   :#+                      =*.           
                  =@= .:.                 . .*%-          
                 +@: -%*.                 *#: -@=         
                -@- -@= .+=            :- .+@- -@-        
               .%* :@= .##:            :%*. +@: *%.       
               -@: *%  *%.    :*%%*-    .%*  %* :@-       
               =@. %* .@+    .%@@@@@:    =@. +@..@+       
               -@: ##  ##    .*@@@@#.    =@. +%..@+       
               .@= -@: -@=    .#%#%.    :@+ .%* :@-       
                +@. *%: -%=   -@:.@=   -%*  +@. *%.       
                .%#. *%= ..  .%*  +@.  :: .*%: =@-        
                 .##: -+.    +@:=*#@*     **. =@-         
                  .+%=      :@@*+-.-@:      :*%-          
                    :-      *@%+.   #%.     -+.           
                           -@-.+%*: .@=                   
                          .%*   .+%*:+@.                  
                          =@-.    .=##@*                  
                         .@**#+-.   .+@@:                 
                         *%  .=*%*=***+##.                
                        -@: .-+*##*%#=.:@=                
                       .%@+##*=:.  .-+#*%@.               
                       =@+-:          .:+@*               
                      .#=                -%.                                                                                              
    ''')

def print_confidential(remaining):
    print()
    print("╔══════════════════════════════════════════════════════════════╗")
    print("║                    C O M U N I C A C I Ó N                   ║")
    print("║                    C O N F I D E N C I A L                   ║")
    print("╠══════════════════════════════════════════════════════════════╣")
    print("║  Canal: ISS — Enlace Seguro                                  ║")
    print("║  Restricciones: Lectura Única — Protocolo Establecido        ║")
    print("║  Esta transmisión es CLASIFICADA.                            ║")
    print("╠══════════════════════════════════════════════════════════════╣")
    print("║                        I N T E R F A Z                       ║")
    print("╠══════════════════════════════════════════════════════════════╣")
    print("║  [1] Iniciar comunicación                                    ║")
    print("║  [2] Cerrar la comunicación                                  ║")
    print("╠══════════════════════════════════════════════════════════════╣")
    print(f"║  Intentos restantes: {remaining: bytes:
    arr = bytearray(cw)
    for _ in range(bursts):
        start = secrets.randbelow(N)
        blen = secrets.randbelow(BURST_MAX - BURST_MIN + 1) + BURST_MIN
        end = min(N, start + blen)

        for i in range(start, end):
            arr[i] = secrets.randbelow(256)
    
    return bytes(arr)

N = 256
K = 254
NSYM = N - K
MAX_QUERIES = 32
BURST_MIN = 3
BURST_MAX = 6
BURST_PER_QUERY = 50

message = FLAG.ljust(K, b'\x00')
rsc = RSCodec(NSYM)
codeword = rsc.encode(message)

def main():

    queries = 0

    banner()
    print_confidential(MAX_QUERIES - queries)

    while True:
        cmd = input().strip().lower()

        if cmd == "2":
            print("\n[!] Cerrando canal...\n")
            break

        elif cmd == "1":
            if queries >= MAX_QUERIES:
                print("[!] No se permiten más intentos de comunicación, canal saturado.\n")
                break

            queries += 1
            corrupted = apply_bursts(codeword, BURST_PER_QUERY)

            print("\n--- TRANSMISION CORRUPTA RECIBIDA ---")
            print(binascii.hexlify(corrupted).decode())
            pr
```

### exploitation: Resolución

El archivo server.py simula un sistema de comunicación con la ISS que transmite un mensaje secreto protegido con Reed-Solomon para añadir redundancia. Cada vez que el usuario solicita una transmisión, el servidor devuelve el mensaje corrupto aleatoriamente por ráfagas de ruido que sustituyen varios bytes en posiciones distintas, lo que hace que cada intento sea diferente. Para resolver este ejercicio, tenemos que conectarnos al servidor y recibir todos los mensajes corruptos para posteriormente

```py
from pwn import remote
import binascii
import collections
from reedsolo import RSCodec

def connect_to_server(host, port):
    io = remote(host, port)
    io.recvuntil("opción: ".encode())
    return io

def collect_samples(io, max_queries):
    samples = []
    for i in range(max_queries):
        io.sendline(b"1")
        io.recvuntil(b"--- TRANSMISION CORRUPTA RECIBIDA ---")
        io.recvline()
        hexline = io.recvline().strip().decode()

        cw = binascii.unhexlify(hexline)
        samples.append(cw)
        print(f"[+] Muestra {i+1}/{max_queries} recibida")

        if i < max_queries - 1:
            io.recvuntil("opción: ".encode())
    return samples

def majority_vote(samples, n):
    """Aplica votación por mayoria byte a byte para reconstruir la cadena original."""
    consensus = bytearray()
    for pos in range(n):
        counter = collections.Counter(s[pos] for s in samples)
        byte_common, count = counter.most_common(1)[0]
        consensus.append(byte_common)
        print(f"Pos {pos:3d}: Byte {byte_common:02x} (frecuencia: {count}/{len(samples)})")
    return consensus

def decode_reed_solomon(consensus, nsym):
    rsc = RSCodec(nsym)
    decoded = rsc.decode(consensus)
    message = decoded[0] if isinstance(decoded, tuple) else decoded
    return message.rstrip(b"\x00").decode(errors="ignore")

def main():

    N = 256
    K = 254
    NSYM = N - K
    MAX_QUERIES = 32
    HOST = "localhost"
    PORT = 5000

    io = connect_to_server(HOST, PORT)
    samples = collect_samples(io, MAX_QUERIES)
    io.close()
    print(f"\n[+] Recogidas {len(samples)} muestras")

    consensus = majority_vote(samples, N)
    print("\n[+] Cadena original reconstruida.")

    flag = decode_reed_solomon(consensus, NSYM)
    print("\n[!] Flag recuperada:", flag)

if __name__ == "__main__":
    main()
```

**Expected:** [+] Recogidas 32 muestras

[+] Cadena original reconstruida.

[!] Flag recuperada: Beeep beep bep... Sabemos que NavajaNegra2025 acaba de comenzar. Por motivos obvios, nuestro equipo no podra asistir en esta edicion. De todas formas, queremos enviaros un regalo muy espacial: <REDACTED_FLAG>

## Source

- Repository: `CaliphalHounds/nnctf2025_writeups`
- Path: `misc/Urgencia_Espacial/solver/writeup.md`
- Commit: `6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692`
- URL: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/misc/Urgencia_Espacial/solver/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

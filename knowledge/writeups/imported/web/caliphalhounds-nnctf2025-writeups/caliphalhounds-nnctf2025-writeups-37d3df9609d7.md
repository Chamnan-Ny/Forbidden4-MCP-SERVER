# Run, Forest, Run 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D72DA29BB51A9FF`
> Repository: CaliphalHounds/nnctf2025_writeups
> Original path: research/Run,_Forest,_Run/solver/writeup1.md
> Source: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/research/Run,_Forest,_Run/solver/writeup1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Un joven campestre ha detectado disparos y quejidos constantes de animales procedentes del interior del bosque. El joven decidido se adentró en el bosque para saber qué estaba ocurriendo y descubre a dos hombres armados y encapuchados, que al verse sorprendidos, comienzan a huir para no ser detectados. Durante la persecución, el joven alcanza el coche de los cazadores, pero estos logran escapar. Sin embargo, en la huida a uno de ellos se le cae un pendrive del bolsillo justo antes de subir al vehículo. Nuestro joven campestre, conmovido por la situación, decide dar parte a la policía sobre lo ocurrido y entrega tanto su relato como el pendrive obtenido en la persecución. El jefe de policía,

## Concept

Un joven campestre ha detectado disparos y quejidos constantes de animales procedentes del interior del bosque. El joven decidido se adentró en el bosque para saber qué estaba ocurriendo y descubre a dos hombres armados y encapuchados, que al verse sorprendidos, comienzan a huir para no ser detectados. Durante la persecución, el joven alcanza el coche de los cazadores, pero estos logran escapar. Sin embargo, en la huida a uno de ellos se le cae un pendrive del bolsillo justo antes de subir al vehículo. Nuestro joven campestre, conmovido por la situación, decide dar parte a la policía sobre lo ocurrido y entrega tanto su relato como el pendrive obtenido en la persecución. El jefe de policía,

## Objective

Reproduce the documented solution for Run, Forest, Run 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Archivos
- Foro GTA SA
- Discord
- Discord (command 2)

## Tools

git

## Phases

### analysis: Archivos

Reporte_02343.zip

Documented artifact:
Reporte_02343.zip
|-- Compilado
|   |-- activador.cs
|   |-- cuchillo.cs
|   |-- lanzamiento.cs
|-- Documentación.md
|-- intro.gif

### analysis: Foro GTA SA

Al hacer click, entraremos a un foro con temática del videojuego GTA San Andreas. En él se encuentran los siguientes hilos. El hilo con el nombre [Hilo] El mejor servidor de Roleplay GTA SA, se corresponde con la continuación de la resolución del segundo reto. En él se hablará sobre el mejor servidor de roleplay actual del GTA SA. En el segundo hilo nombrado como [Hilo] Iceberg y misterios del GTA SA., es un mero hilo informativo en el que se narran los misterios más relevantes descubiertos dent

**Expected:** [HILO CERRADO] Ayuda sobre la instalación de scripts en cleo.
[Hilo] Iceberg y misterios del GTA SA.
[Hilo] El mejor servidor de Roleplay GTA SA

### analysis: Discord

Al entrar en el grupo de Discord observamos que se encuentra formado por 4 personas: En este grupo llamado Comando Panceta, se encuentran 4 integrantes: Weber es el jefe, exmilitar y amante de las armas y la caza, junto a él se encuentra su mano derecha Buttershoka amante de lo militar, ofrece sus servicios al jefe. Además se encuentran dos recién llegados Akio un maestro en crear armas caseras y por último Aeloop un genio desarrollador web. Los canales que forman el grupo son los siguientes: En

Documented artifact:
Weber
Buttershoka
Akio
Aeloop

### analysis: Discord (command 2)

Al entrar en el grupo de Discord observamos que se encuentra formado por 4 personas: En este grupo llamado Comando Panceta, se encuentran 4 integrantes: Weber es el jefe, exmilitar y amante de las armas y la caza, junto a él se encuentra su mano derecha Buttershoka amante de lo militar, ofrece sus servicios al jefe. Además se encuentran dos recién llegados Akio un maestro en crear armas caseras y por último Aeloop un genio desarrollador web. Los canales que forman el grupo son los siguientes: En

Documented artifact:
Bienvenida
Reglas
Reclutamiento
General
Entrenamientos
Armas
Dietas

General (Chat voz)
Reuniones (Chat voz)
Despacho (Chat voz)

### analysis: Página Web

Accediendo a la web mencionada, logramos obtener los archivos correspondientes al repositorio .git expuesto. Con la herramienta git-dumper nos descargamos el proyecto. Una vez descargado el repositorio, filtramos por los commits. Obtenemos los archivos del commit titulado CV añadidos en miembros. En la carpeta llamada cv/, se encuentran los currículums de cada uno de los integrantes del grupo. Observando los currículums filtrados, podemos ver que todos proceden de Santiago de Compostela y además

Documented artifact:
cv
|--pdf
│   |-- Alejandro.pdf
│   |-- Brais.pdf
│   |-- Carlos.pdf
│   |--Diego.pdf
|-- png
    |--Alejandro.png
    |-- Brais.png
    |-- Carlos.png
    |-- Diego.png

**Expected:** [~]─$ pip install git-dumper

[~]─$ git-dumper https://challs.caliphalhounds.com45104/.git .
...
[~]─$ git log

    commit 360b679124dc5c230c715de2c1a06296f009ac37 (HEAD -> master)
    Author: Aeloop 
    Date:   Sat Aug 23 19:55:15 2025 +0200

        Página web final

    commit e44662be8d2f831a8adb9d124197c71d02a22c07
    Author: Aeloop 
    Date:   Sun Aug 17 20:17:00 2025 +0200

        CV añadidos en miembros

    commit 9f948a3b6c6b33dbbb3c0098554819b1a72f2b30
    Author: Aeloop 
    Date:   Sun Aug 17 18:33:00 2025 +0200

        Prototipo de la página web
...
[~]─$ git checkout 5fd536d2d2f3c3aefaf2e3e6c6b4cbc464a532a2

## Source

- Repository: `CaliphalHounds/nnctf2025_writeups`
- Path: `research/Run,_Forest,_Run/solver/writeup1.md`
- Commit: `6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692`
- URL: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/research/Run,_Forest,_Run/solver/writeup1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

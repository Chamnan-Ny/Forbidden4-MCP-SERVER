# Run, Forest, Run 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F19071D60E4D62CA`
> Repository: CaliphalHounds/nnctf2025_writeups
> Original path: research/Run,_Forest,_Run/solver/writeup2.md
> Source: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/research/Run,_Forest,_Run/solver/writeup2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Un joven campestre ha detectado disparos y quejidos constantes de animales procedentes del interior del bosque. El joven decidido se adentró en el bosque para saber qué estaba ocurriendo y descubre a dos hombres armados y encapuchados, que al verse sorprendidos, comienzan a huir para no ser detectados. Durante la persecución, el joven alcanza el coche de los cazadores, pero estos logran escapar. Sin embargo, en la huida a uno de ellos se le cae un pendrive del bolsillo justo antes de subir al vehículo. Nuestro joven campestre, conmovido por la situación, decide dar parte a la policía sobre lo ocurrido y entrega tanto su relato como el pendrive obtenido en la persecución. El jefe de policía,

## Concept

Un joven campestre ha detectado disparos y quejidos constantes de animales procedentes del interior del bosque. El joven decidido se adentró en el bosque para saber qué estaba ocurriendo y descubre a dos hombres armados y encapuchados, que al verse sorprendidos, comienzan a huir para no ser detectados. Durante la persecución, el joven alcanza el coche de los cazadores, pero estos logran escapar. Sin embargo, en la huida a uno de ellos se le cae un pendrive del bolsillo justo antes de subir al vehículo. Nuestro joven campestre, conmovido por la situación, decide dar parte a la policía sobre lo ocurrido y entrega tanto su relato como el pendrive obtenido en la persecución. El jefe de policía,

## Objective

Reproduce the documented solution for Run, Forest, Run 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Archivos
- Foro GTA SA
- Chat del servidor de Roleplay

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

Al hacer click, entraremos a un foro con temática del videojuego GTA San Andreas. En él se encuentran los siguientes hilos. El hilo titulado [HILO CERRADO] Ayuda sobre la instalación de scripts en cleo. corresponde a el camino para resolver el reto 1. A resumidas cuentas, en el encontraremos la resolución de Aeloop a la duda de Fausto34 sobre cómo instalar su mod de cuchillos. En dicho hilo se filtrará posteriormente la dirección al servidor de discord del grupo llamado Comando Panceta. Para más

**Expected:** [HILO CERRADO] Ayuda sobre la instalación de scripts en cleo.
[Hilo] Iceberg y misterios del GTA SA.
[Hilo] El mejor servidor de Roleplay GTA SA

### analysis: Chat del servidor de Roleplay

El archivo chat.log.txt pertenece al último chat del servidor antes del mantenimiento. Si leemos detenidamente el chat, en él encontraremos los mensajes que se mandaron una hora antes de que el servidor cerrase por mantenimiento, coincidiendo con el log procedente de server.log.txt. En el chat podemos encontrar varios usuarios que están roleando dentro del servidor. Entre estas conversaciones destaca Squeezy y Weber al hablar sobre el grupo militar que Weber está creando aclarando que actualment

**Expected:** [21:47] Fatma_T: Tenemos que pedir más carne que la última vez. Se acercan las fiestas y
        hay escasez de carne para los pinchos de kebab.
[21:50] [Comando Panceta] Weber: ¿De cuántos kilos de carne estamos hablando?
[21:56] [Comando Panceta] Fatma_T: Necesitamos unos 500 kg de carne para el próximo pedido. 
        ¿Creéis que estará lista para el 10 de octubre?
[22:00] [Comando Panceta] Weber: Ya sabes que nunca he fallado en una encargo.
[22:01] [Comando Panceta] Weber: Esta vez iré con mi ayudante.
[22:02] [Comando Panceta] Fatma_T: Perfecto, a las 3 am y como siempre.
        Triangulación: aHR0cDovL2NoYWxscy5jYWxpcGhhbGhvdW5kcy5jb206NDQyMzQv

## Source

- Repository: `CaliphalHounds/nnctf2025_writeups`
- Path: `research/Run,_Forest,_Run/solver/writeup2.md`
- Commit: `6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692`
- URL: https://github.com/CaliphalHounds/nnctf2025_writeups/blob/6f2fa1b03ad0ec1435a360f9c5004e0ca3cab692/research/Run,_Forest,_Run/solver/writeup2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

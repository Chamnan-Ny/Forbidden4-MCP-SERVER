# Paparazzi

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0C8A0F4D42015A2D`
> Repository: brunoanc/ahau-ctf-2026-writeups
> Original path: osint/paparazzi/paparazzi.md
> Source: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/osint/paparazzi/paparazzi.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `metadata_osint`
**Platform:** Unknown
**Difficulty:** 

## Description

_¿Qué voy a hacer? Je ne sais pas_ _¿Qué voy a hacer? Je ne sais plus_ _¿Qué voy a hacer? Je suis perdu_ _¿Qué horas son, mi corazón?_ _Me gusta la moto, me gustas tú_ _Me gusta correr, me gustas tú_ _Me gusta la lluvia, me gustas tú_ Hay un cantante que me gusta mucho, parece que se está moviendo por alguna ciudad, estaría increíble "encontrármelo en la calle" y tomarme una foto con él. La única pista que encontré es que está esperando en la parada de autobús que sale en el vídeo, ¿podrías encontrarla por mí? Formato: <REDACTED_FLAG> Ej. <REDACTED_FLAG>

## Concept

_¿Qué voy a hacer? Je ne sais pas_ _¿Qué voy a hacer? Je ne sais plus_ _¿Qué voy a hacer? Je suis perdu_ _¿Qué horas son, mi corazón?_ _Me gusta la moto, me gustas tú_ _Me gusta correr, me gustas tú_ _Me gusta la lluvia, me gustas tú_ Hay un cantante que me gusta mucho, parece que se está moviendo por alguna ciudad, estaría increíble "encontrármelo en la calle" y tomarme una foto con él. La única pista que encontré es que está esperando en la parada de autobús que sale en el vídeo, ¿podrías encontrarla por mí? Formato: <REDACTED_FLAG> Ej. <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Paparazzi and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Análisis
- Extracción

## Phases

### analysis: Análisis

En el video se menciona Sant Cosme (en L'Hospitalet de Llobregat, área metropolitana de Barcelona), y poco después aparece la parada de bus. Intenté revisar esa escena en cámara lenta y con zoom para leer algún texto, pero no logré encontrar nada legible. Sin poder leer el texto directamente, recurrí a Overpass Turbo, una herramienta de consulta sobre datos de OpenStreetMap. Centré el mapa en Sant Cosme y usé la siguiente consulta Overpass QL para filtrar únicamente las paradas de autobús dentro

```bash
Node 1688383732

Tags:
bench = yes
bus = yes
highway = bus_stop
name = Antoni Martín i Sánchez
name:ca = Antoni Martín i Sánchez
network = AMB Bus Metropolità
operator = Àrea Metropolitana de Barcelona
public_transport = platform
ref = 000821
route_ref = 65 L20 PR2 PR3
shelter = yes
url = https://www.ambmobilitat.cat/Principales/DatosParada.aspx?cerca=1&CodParada=000821

Coordinates: 41.3169535 / 2.0849548 (lat/lon)
```

**Expected:** [out:json][timeout:25];
(
  node["highway"="bus_stop"]({{bbox}});
  node["public_transport"="platform"]({{bbox}});
);
out body;
>;
out skel qt;

### analysis: Extracción

La parada que coincidía visualmente correspondía al mismo nodo de ejemplo anterior: ref = 000821, ubicada en Carrer del Riu Llobregat. Usando el ref (sin ceros a la izquierda) como ID de parada y el nombre de la calle en el formato pedido, armé la flag:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `brunoanc/ahau-ctf-2026-writeups`
- Path: `osint/paparazzi/paparazzi.md`
- Commit: `3353491bacd5d51ee07ece74b7aea4c624d7bca8`
- URL: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/osint/paparazzi/paparazzi.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

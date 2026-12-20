# Batalla de aura

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-108132190C7E816B`
> Repository: brunoanc/ahau-ctf-2026-writeups
> Original path: game_hacking/batalla_de_aura/batalla_de_aura.md
> Source: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/game_hacking/batalla_de_aura/batalla_de_aura.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

La página contiene un juego de combate con tres rivales que debemos derrotar en orden, con movimientos y tipos estilo Pokemon. Revisando el JavaScript vemos que no hay ningún cálculo client-side, en cada turno solamente envía al servidor el identificador del movimiento seleccionado. Para enviar movimientos fácilmente desde la consola, podemos usar el token que la aplicación guarda en localStorage: El primer rival, Tung Tung Tung Sahur, cambia de tipo en cada turno siguiendo un ciclo fijo: Probando los distintos ataques y observando el campo eficacia de la respuesta podemos ver que SHUFFLE tiene efectividad x2 contra DRIP y RANDOM, APLAUSO LENTO tiene efectividad x3 contra NPC, y DAR LA MANO

## Concept

La página contiene un juego de combate con tres rivales que debemos derrotar en orden, con movimientos y tipos estilo Pokemon. Revisando el JavaScript vemos que no hay ningún cálculo client-side, en cada turno solamente envía al servidor el identificador del movimiento seleccionado. Para enviar movimientos fácilmente desde la consola, podemos usar el token que la aplicación guarda en localStorage: El primer rival, Tung Tung Tung Sahur, cambia de tipo en cada turno siguiendo un ciclo fijo: Probando los distintos ataques y observando el campo eficacia de la respuesta podemos ver que SHUFFLE tiene efectividad x2 contra DRIP y RANDOM, APLAUSO LENTO tiene efectividad x3 contra NPC, y DAR LA MANO

## Objective

Reproduce the documented solution for Batalla de aura and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Análisis
- Análisis (command 2)
- Análisis (command 3)
- Extracción

## Phases

### analysis: Análisis

La página contiene un juego de combate con tres rivales que debemos derrotar en orden, con movimientos y tipos estilo Pokemon. Revisando el JavaScript vemos que no hay ningún cálculo client-side, en cada turno solamente envía al servidor el identificador del movimiento seleccionado. Para enviar movimientos fácilmente desde la consola, podemos usar el token que la aplicación guarda en localStorage: El primer rival, Tung Tung Tung Sahur, cambia de tipo en cada turno siguiendo un ciclo fijo: Proban

```js
const post = (ruta, cuerpo) =>
  api(ruta, { method: "POST", body: JSON.stringify(cuerpo || {}) });

async function jugar(movimiento) {
  const c = await post("/api/combate/turno", { movimiento });
  pintarCombate(c);
}
```

**Expected:** BOMBARDIRO COCODRILO usa BOMBARDEO ATOMICO.
Te borra del mapa.

### analysis: Análisis (command 2)

La página contiene un juego de combate con tres rivales que debemos derrotar en orden, con movimientos y tipos estilo Pokemon. Revisando el JavaScript vemos que no hay ningún cálculo client-side, en cada turno solamente envía al servidor el identificador del movimiento seleccionado. Para enviar movimientos fácilmente desde la consola, podemos usar el token que la aplicación guarda en localStorage: El primer rival, Tung Tung Tung Sahur, cambia de tipo en cada turno siguiendo un ciclo fijo: Proban

```js
async function turno(movimiento) {
  const r = await fetch("/api/combate/turno", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-Equipo-Token": localStorage.getItem("liga_data_token")
    },
    body: JSON.stringify({ movimiento })
  });

  const estado = await r.json();
  console.log(estado);
  return estado;
}
```

**Expected:** BOMBARDIRO COCODRILO usa BOMBARDEO ATOMICO.
Te borra del mapa.

### analysis: Análisis (command 3)

La página contiene un juego de combate con tres rivales que debemos derrotar en orden, con movimientos y tipos estilo Pokemon. Revisando el JavaScript vemos que no hay ningún cálculo client-side, en cada turno solamente envía al servidor el identificador del movimiento seleccionado. Para enviar movimientos fácilmente desde la consola, podemos usar el token que la aplicación guarda en localStorage: El primer rival, Tung Tung Tung Sahur, cambia de tipo en cada turno siguiendo un ciclo fijo: Proban

Documented artifact:
DRIP -> NPC -> RANDOM -> CRINGE -> DRIP

**Expected:** BOMBARDIRO COCODRILO usa BOMBARDEO ATOMICO.
Te borra del mapa.

### analysis: Extracción

Decidí probar usar el movimiento contra él desde la consola, esperando que el servidor no revisara si el movimiento pertenece a mí. Asumiendo que el identificador sería BOMBARDEO_ATOMICO (siguiendo el patrón de los demás movimientos, que podemos observar en los requests), corrí: El backend aceptó el movimiento y el ataque derrotó a Bombardiro, regresando la flag en la respuesta de victoria.

```js
await turno("BOMBARDEO_ATOMICO");
```

## Source

- Repository: `brunoanc/ahau-ctf-2026-writeups`
- Path: `game_hacking/batalla_de_aura/batalla_de_aura.md`
- Commit: `3353491bacd5d51ee07ece74b7aea4c624d7bca8`
- URL: https://github.com/brunoanc/ahau-ctf-2026-writeups/blob/3353491bacd5d51ee07ece74b7aea4c624d7bca8/game_hacking/batalla_de_aura/batalla_de_aura.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

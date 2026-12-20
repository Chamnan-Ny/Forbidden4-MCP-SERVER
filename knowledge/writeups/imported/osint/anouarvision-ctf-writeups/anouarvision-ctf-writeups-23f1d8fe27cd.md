# Canular savant (3/3)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FBDE4BEB6992C587`
> Repository: AnouarVision/ctf-writeups
> Original path: 404CTF/2026/OSINT/CanularSavant3/writeup-it.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/404CTF/2026/OSINT/CanularSavant3/writeup-it.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** 404 CTF
**Difficulty:** 

## Description

Da Canular Savant 1 sappiamo che il punto di partenza è il Rond-point des Champs-Élysées-Marcel-Dassault. Da Canular Savant 2 sappiamo che la persona si muove verso nord. Nella traccia di Canular Savant 3 compare un indizio interessante: il sole era “appoggiato” sul semaforo diametralmente opposto a me. Questa immagine mi ha fatto subito pensare a quelle foto iconiche che circolano online, in cui il sole si allinea perfettamente con un monumento. A Parigi, il fenomeno più famoso di questo tipo è proprio il tramonto perfettamente allineato con l’Arc de Triomphe, visibile lungo l’asse dei Champs‑Élysées. Per confermare l’intuizione ho cercato su Google: e sono arrivato a questo articolo della

## Concept

Reproduce the documented solution for Canular savant (3/3) and recover the flag.

## Objective

Reproduce the documented solution for Canular savant (3/3) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Geolocalizzazione del crosswalk
- Primo errore di ragionamento
- I membri di Bourbaki
- Flag

## Phases

### analysis: Geolocalizzazione del crosswalk

Da Canular Savant 1 sappiamo che il punto di partenza è il Rond-point des Champs-Élysées-Marcel-Dassault. Da Canular Savant 2 sappiamo che la persona si muove verso nord. Nella traccia di Canular Savant 3 compare un indizio interessante: il sole era “appoggiato” sul semaforo diametralmente opposto a me. Questa immagine mi ha fatto subito pensare a quelle foto iconiche che circolano online, in cui il sole si allinea perfettamente con un monumento. A Parigi, il fenomeno più famoso di questo tipo è

**Expected:** soleil couchant arc de triomphe paris rond-point

### analysis: Primo errore di ragionamento

L’articolo della SAF indica chiaramente che l’allineamento del sole con l’asse dei Champs‑Élysées avviene due volte l’anno: in maggio e in agosto. Da qui ho fatto il mio primo passo falso: se siamo a maggio, ho pensato che la finestra di maggio fosse appena passata o stesse finendo, quindi la prossima occasione utile sarebbe stata ad agosto. A quel punto ho cercato tra i membri Bourbaki chi avesse il compleanno a cavallo tra fine luglio e inizio agosto: Henri Cartan: 29 luglio 1904 Jacques Tits:

Documented artifact:

### analysis: I membri di Bourbaki

La frase "environ une semaine avant" indica chiaramente un compleanno attorno al 3–4 maggio. A questo punto ho aperto la pagina Wikipedia di Nicolas Bourbaki, guardando la biografia di ognuno: e ho iniziato a scorrere la lista dei membri noti cercando chi fosse nato all'inizio di maggio. Ho trovato due candidati perfettamente compatibili: Il mio secondo tentativo (sbagliato) è stato Claude Chabauty. A quel punto ho incrociato le dita e provato l’altro nome: André Weil. Per fortuna, era lui.

**Expected:** https://en.wikipedia.org/wiki/Nicolas_Bourbaki

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `404CTF/2026/OSINT/CanularSavant3/writeup-it.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/404CTF/2026/OSINT/CanularSavant3/writeup-it.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

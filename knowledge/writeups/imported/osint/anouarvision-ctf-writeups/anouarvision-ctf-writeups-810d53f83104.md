# C'était caché

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9260560686A334A9`
> Repository: AnouarVision/ctf-writeups
> Original path: 404CTF/2026/OSINT/C'EtaitCache/writeup-it.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/404CTF/2026/OSINT/C'EtaitCache/writeup-it.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** 404 CTF
**Difficulty:** 

## Description

La challenge fornisce un’immagine che mostra lo screenshot di una repository pubblica, quasi interamente oscurata da grossi scarabocchi rossi. Ingrandendo però si distingue ancora qualcosa nella barra dell’URL: si leggono pezzi come alice-reco..., ...ileur-repo-pos... e alla fine FLAG.TXT. Vediamo anche dei commit. Il resto viene coperto. Ok, alice-reco + "grande dame française de l'informatique", ho cercato su Google: Primo risultato: Alice Recoque, pioniera dell'informatica francese, una delle prime donne a lavorare sui grandi calcolatori negli anni '60-'70. Il pezzo di URL che si vedeva era chiaramente alice-recoque come username. Il suo profilo GitHub contiene una sola repository pubblic

## Concept

Reproduce the documented solution for C'était caché and recover the flag.

## Objective

Reproduce the documented solution for C'était caché and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Ricostruzione dell’immagine censurata
- Esplorazione della cronologia Git
- Esplorazione della cronologia Git (command 2)
- Esplorazione della cronologia Git (command 3)

## Tools

file, git

## Phases

### analysis: Ricostruzione dell’immagine censurata

La challenge fornisce un’immagine che mostra lo screenshot di una repository pubblica, quasi interamente oscurata da grossi scarabocchi rossi. Ingrandendo però si distingue ancora qualcosa nella barra dell’URL: si leggono pezzi come alice-reco..., ...ileur-repo-pos... e alla fine FLAG.TXT. Vediamo anche dei commit. Il resto viene coperto. Ok, alice-reco + "grande dame française de l'informatique", ho cercato su Google: Primo risultato: Alice Recoque, pioniera dell'informatica francese, una delle

**Expected:** alice reco informatique française

### analysis: Esplorazione della cronologia Git

Dopo aver clonato la repository, il primo passo è analizzare la cronologia completa dei commit. Per farlo utilizziamo: L’output è enorme: compaiono tante rinominazioni, tutte con lo stesso pattern, da maiuscolo a minuscolo, ad esempio R100 A/A/A.TXT a/a/a.txt. A questo punto decido di cercare la stringa 404CTF in tutta la history, includendo ogni commit: Tramite git rev-list --all | xargs git grep, abbiamo individuato il file s/t/k/flag.txt (S/T/K/FLAG.TXT nei commit più datati) come contenitore

```bash
git clone https://github.com/alice-recoque/le-meilleur-repo-possible.git
cd le-meilleur-repo-possible
```

**Expected:** output è enorme: compaiono tante rinominazioni, tutte con lo stesso pattern, da maiuscolo a minuscolo, ad esempio R100 A/A/A.

### analysis: Esplorazione della cronologia Git (command 2)

Dopo aver clonato la repository, il primo passo è analizzare la cronologia completa dei commit. Per farlo utilizziamo: L’output è enorme: compaiono tante rinominazioni, tutte con lo stesso pattern, da maiuscolo a minuscolo, ad esempio R100 A/A/A.TXT a/a/a.txt. A questo punto decido di cercare la stringa 404CTF in tutta la history, includendo ogni commit: Tramite git rev-list --all | xargs git grep, abbiamo individuato il file s/t/k/flag.txt (S/T/K/FLAG.TXT nei commit più datati) come contenitore

```bash
git log --all --name-status
```

**Expected:** output è enorme: compaiono tante rinominazioni, tutte con lo stesso pattern, da maiuscolo a minuscolo, ad esempio R100 A/A/A.

### analysis: Esplorazione della cronologia Git (command 3)

Dopo aver clonato la repository, il primo passo è analizzare la cronologia completa dei commit. Per farlo utilizziamo: L’output è enorme: compaiono tante rinominazioni, tutte con lo stesso pattern, da maiuscolo a minuscolo, ad esempio R100 A/A/A.TXT a/a/a.txt. A questo punto decido di cercare la stringa 404CTF in tutta la history, includendo ogni commit: Tramite git rev-list --all | xargs git grep, abbiamo individuato il file s/t/k/flag.txt (S/T/K/FLAG.TXT nei commit più datati) come contenitore

```bash
git rev-list --all | xargs git grep -a "404CTF"
```

**Expected:** output è enorme: compaiono tante rinominazioni, tutte con lo stesso pattern, da maiuscolo a minuscolo, ad esempio R100 A/A/A.

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `404CTF/2026/OSINT/C'EtaitCache/writeup-it.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/404CTF/2026/OSINT/C'EtaitCache/writeup-it.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

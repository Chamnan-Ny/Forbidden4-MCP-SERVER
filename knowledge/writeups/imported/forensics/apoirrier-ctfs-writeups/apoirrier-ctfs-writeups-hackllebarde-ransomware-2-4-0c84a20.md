# Hackllebarde ransomware [2/4]

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-16CD7A0E77385B57`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Forensics/Ransomware2.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Forensics/Ransomware2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

On nous donne un dump mémoire à analyser. Je décide de l'analyser avec volatility (j'ai tenté d'utiliser volatility3 mais sans succès, donc comme j'ai l'habitude de la version originale j'ai résolu le challenge avec python2). Pour utiliser volatility, il faut créer un profil qui permette d'analyser le dump mémoire. Pour ce faire, j'essaie de savoir à quel type de machine j'ai affaire : Suggested Profile(s) : No suggestion Aucun résultat, et on m'indique qu'il s'agit d'un dump Linux. Je cherche donc à avoir la bonne version de la distribution et du noyau: Je dois donc créer un profil pour cette version de Linux. Pour ce faire, je télécharge une image d'Ubuntu 18.04 et je lance la VM. Je vérif

## Concept

Reproduce the documented solution for Hackllebarde ransomware [2/4] and recover the flag.

## Objective

Reproduce the documented solution for Hackllebarde ransomware [2/4] and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 6/6 snippets parsed; none executed.

## Indicators

- Création du profil volatility
- Création du profil volatility (command 2)
- Création du profil volatility (command 3)
- Analyser le dump mémoire

## Tools

wget, netcat, python, strings, volatility

## Phases

### analysis: Création du profil volatility

On nous donne un dump mémoire à analyser. Je décide de l'analyser avec volatility (j'ai tenté d'utiliser volatility3 mais sans succès, donc comme j'ai l'habitude de la version originale j'ai résolu le challenge avec python2). Pour utiliser volatility, il faut créer un profil qui permette d'analyser le dump mémoire. Pour ce faire, j'essaie de savoir à quel type de machine j'ai affaire : Suggested Profile(s) : No suggestion Aucun résultat, et on m'indique qu'il s'agit d'un dump Linux. Je cherche d

```bash
volatility -f dumpmem.raw imageinfo
```

### analysis: Création du profil volatility (command 2)

On nous donne un dump mémoire à analyser. Je décide de l'analyser avec volatility (j'ai tenté d'utiliser volatility3 mais sans succès, donc comme j'ai l'habitude de la version originale j'ai résolu le challenge avec python2). Pour utiliser volatility, il faut créer un profil qui permette d'analyser le dump mémoire. Pour ce faire, j'essaie de savoir à quel type de machine j'ai affaire : Suggested Profile(s) : No suggestion Aucun résultat, et on m'indique qu'il s'agit d'un dump Linux. Je cherche d

```bash
strings dumpmem.raw | grep -i 'Linux version'
```

### analysis: Création du profil volatility (command 3)

On nous donne un dump mémoire à analyser. Je décide de l'analyser avec volatility (j'ai tenté d'utiliser volatility3 mais sans succès, donc comme j'ai l'habitude de la version originale j'ai résolu le challenge avec python2). Pour utiliser volatility, il faut créer un profil qui permette d'analyser le dump mémoire. Pour ce faire, j'essaie de savoir à quel type de machine j'ai affaire : Suggested Profile(s) : No suggestion Aucun résultat, et on m'indique qu'il s'agit d'un dump Linux. Je cherche d

```bash
sudo apt search linux-image | grep 5.4.0-107-generic
```

### analysis: Analyser le dump mémoire

Je commence par regarder quels processus sont ouverts: Un extrait de la réponse: 2645 1000 1000 /usr/bin/python3 ./JeNeSuisPasDuToutUnFichierMalveillant 2646 1000 1000 sh -c nc -lvnp 13598 > /tmp/secret 2647 1000 1000 nc -lvnp 13598 2662 1000 1000 bash On a donc le nom du fichier malveillant. Je cherche ensuite une connection effectuée: TCP {target_ip} :13598 {target_ip} :38088 ESTABLISHED nc/2647 J'ai donc l'IP ({target_ip}) et le port (38088). J'ai ensuite passé pas mal de temps à trouv

```bash
volatility --plugins=profile -f dumpmem.raw --profile=LinuxUbuntu_5_4_0-107-generic_profilex64 linux_psaux
```

### analysis: Analyser le dump mémoire (command 2)

Je commence par regarder quels processus sont ouverts: Un extrait de la réponse: 2645 1000 1000 /usr/bin/python3 ./JeNeSuisPasDuToutUnFichierMalveillant 2646 1000 1000 sh -c nc -lvnp 13598 > /tmp/secret 2647 1000 1000 nc -lvnp 13598 2662 1000 1000 bash On a donc le nom du fichier malveillant. Je cherche ensuite une connection effectuée: TCP {target_ip} :13598 {target_ip} :38088 ESTABLISHED nc/2647 J'ai donc l'IP ({target_ip}) et le port (38088). J'ai ensuite passé pas mal de temps à trouv

```bash
volatility --plugins=profile -f dumpmem.raw --profile=LinuxUbuntu_5_4_0-107-generic_profilex64 linux_netscan
```

### analysis: Analyser le dump mémoire (command 3)

Je commence par regarder quels processus sont ouverts: Un extrait de la réponse: 2645 1000 1000 /usr/bin/python3 ./JeNeSuisPasDuToutUnFichierMalveillant 2646 1000 1000 sh -c nc -lvnp 13598 > /tmp/secret 2647 1000 1000 nc -lvnp 13598 2662 1000 1000 bash On a donc le nom du fichier malveillant. Je cherche ensuite une connection effectuée: TCP {target_ip} :13598 {target_ip} :38088 ESTABLISHED nc/2647 J'ai donc l'IP ({target_ip}) et le port (38088). J'ai ensuite passé pas mal de temps à trouv

```bash
strings dumpmem.raw | grep https
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Forensics/Ransomware2.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Forensics/Ransomware2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

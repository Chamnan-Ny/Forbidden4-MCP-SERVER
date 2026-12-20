# Writeup Exfiltration

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7871511704DB0397`
> Repository: BreizhCTF/breizhctf-2025
> Original path: forensic/exfiltration/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/forensic/exfiltration/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

Le fichier capture.pcap est une capture Wireshark et le fichier sslkey.log contient les clés des sessions TLS (HTTPS). Dans Wireshark on ouvre la capture et on charge le fichier de log (Éditer > Préférences > Protocols > TLS > (Pre)-Master-Secret log filename). En faisant Statistiques > Conversation > TCP. En triant par taille décroissante, on voit 3 uploads de 55 Mo et un 4e de 18 Mo vers la même IP : On peut filtrer sur le 1er flux. On scroll tout en bas pour voir la version HTTP en clair. Les headers indiquent un POST vers l'URL https://ul-fpwka456.swisstransfer.com/api/uploadChunk/5152a233-dbc9-4651-b653-dbbdb6ed6b56/86fe7749-4c48-4813-8671-df655d69a902/1/0. Si on regarde le 2e flux on p

## Concept

Le fichier capture.pcap est une capture Wireshark et le fichier sslkey.log contient les clés des sessions TLS (HTTPS). Dans Wireshark on ouvre la capture et on charge le fichier de log (Éditer > Préférences > Protocols > TLS > (Pre)-Master-Secret log filename). En faisant Statistiques > Conversation > TCP. En triant par taille décroissante, on voit 3 uploads de 55 Mo et un 4e de 18 Mo vers la même IP : On peut filtrer sur le 1er flux. On scroll tout en bas pour voir la version HTTP en clair. Les headers indiquent un POST vers l'URL https://ul-fpwka456.swisstransfer.com/api/uploadChunk/5152a233-dbc9-4651-b653-dbbdb6ed6b56/86fe7749-4c48-4813-8671-df655d69a902/1/0. Si on regarde le 2e flux on p

## Objective

Reproduce the documented solution for Writeup Exfiltration and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Résolution
- Résolution (command 2)

## Tools

python, file, wireshark, tshark

## Phases

### exploitation: Résolution

On peut essaye de copier à la main les 55 Mo de données brut dans chaque paquet mais cela fera vraisemblablement crasher Wireshark ou pourra amener à des données incomplètes. La solution que j'ai choisie est d'utiliser ce sript Python pour créer un pcap embarquant les secrets TLS (commande : python3 tls-decryption/decrypt.py capture.pcap sslkey.log). On peut ensuite utiliser tshark pour extraire les données correspondant à chaque upload : On peut désormais tout concaténer et interpréter les donn

```bash
tshark -r dsb-capture.pcap -T fields -e data -Y 'http.request.method == "POST" && http.request.uri == "/api/uploadChunk/5152a233-dbc9-4651-b653-dbbdb6ed6b56/86fe7749-4c48-4813-8671-df655d69a902/0/0"' > 0.hex

tshark -r dsb-capture.pcap -T fields -e data -Y 'http.request.method == "POST" && http.request.uri == "/api/uploadChunk/5152a233-dbc9-4651-b653-dbbdb6ed6b56/86fe7749-4c48-4813-8671-df655d69a902/1/0"' > 1.hex

tshark -r dsb-capture.pcap -T fields -e data -Y 'http.request.method == "POST" && http.request.uri == "/api/uploadChunk/5152a233-dbc9-4651-b653-dbbdb6ed6b56/86fe7749-4c48-4813-8671-df655d69a902/2/0"' > 2.hex

tshark -r dsb-capture.pcap -T fields -e data -Y 'http.request.method == "POST" && http.request.uri == "/api/uploadChunk/5152a233-dbc9-4651-b653-dbbdb6ed6b56/86fe7749-4c48-4813-8671-df655d69a902/3/1"' > 3.hex
```

### exploitation: Résolution (command 2)

On peut essaye de copier à la main les 55 Mo de données brut dans chaque paquet mais cela fera vraisemblablement crasher Wireshark ou pourra amener à des données incomplètes. La solution que j'ai choisie est d'utiliser ce sript Python pour créer un pcap embarquant les secrets TLS (commande : python3 tls-decryption/decrypt.py capture.pcap sslkey.log). On peut ensuite utiliser tshark pour extraire les données correspondant à chaque upload : On peut désormais tout concaténer et interpréter les donn

```bash
cat *.hex > file.hex

xxd -r -ps file.hex final.zip

file final.zip
final: Zip archive data, at least v2.0 to extract, compression method=deflate
```

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `forensic/exfiltration/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/forensic/exfiltration/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Vivre pas cher

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4FC2CDEC34ED0185`
> Repository: apoirrier/CTFs-writeups
> Original path: DGHack2022/Forensics/VivrePasCher.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2022/Forensics/VivrePasCher.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** DGHack 2022
**Difficulty:** 

## Description

On nous donne une image disque à analyser. J'ouvre l'image dans Autopsy, il s'agit d'une image d'un système Linux. La description parle de code source dévoilé sans arrêt, il y a donc probablement un programme qui tourne régulièrement et qui envoie le code quand il est mis à jour. Je regarde donc dans les cronjob aux emplacements /etc/cron* mais je ne trouve rien. De même, /home et /root ne contiennent rien d'intéressant. Il s'agit peut-être d'un service alors ? Je regarde /etc/init.d et /etc/systemd. Gagné ! Je trouve le fichier suivant: /etc/systemd/system/systembd.service On voit que le service est une backdoor qui est exécutée par root et dont la commande est /usr/sbin/groupdel start_back

## Concept

Reproduce the documented solution for Vivre pas cher and recover the flag.

## Objective

Reproduce the documented solution for Vivre pas cher and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Trouver la backdoor
- Analyse du fichier
- Analyse du fichier (command 2)
- Analyse du fichier (command 3)

## Tools

strings, ghidra, autopsy

## Phases

### analysis: Trouver la backdoor

On nous donne une image disque à analyser. J'ouvre l'image dans Autopsy, il s'agit d'une image d'un système Linux. La description parle de code source dévoilé sans arrêt, il y a donc probablement un programme qui tourne régulièrement et qui envoie le code quand il est mis à jour. Je regarde donc dans les cronjob aux emplacements /etc/cron* mais je ne trouve rien. De même, /home et /root ne contiennent rien d'intéressant. Il s'agit peut-être d'un service alors ? Je regarde /etc/init.d et /etc/sys

**Expected:** [Unit]
Description=backdoor
After=network.target

[Service]
User=root
Type=simple
ExecStart=/usr/sbin/groupdel start_backdoor
Restart=on-failure
RestartSec=10s

[Install]
WantedBy=multi-user.target

### analysis: Analyse du fichier

J'extraie donc l'exécutable /usr/sbin/groupdel et je l'ouvre avec Ghidra : La fonction start_backdoor n'est pas présente dans l'exécutable et est définie par une librairie. Je cherche la librairie utilisée grâce à la commande strings groupdel | grep .so. La librairie est donc /usr/lib/libsysd.so, je l'extraie et l'ouvre avec Ghidra : Il s'agit du flag en base 64. Flag :

```c
undefined8 main(int param_1,long param_2)
{
  int iVar1;
  
  if (param_1 == 2) {
    iVar1 = strcmp(*(char **)(param_2 + 8),"start_backdoor");
    if (iVar1 == 0) {
      start_backdoor(0x2a);
    }
  }
  return 0;
}
```

### analysis: Analyse du fichier (command 2)

J'extraie donc l'exécutable /usr/sbin/groupdel et je l'ouvre avec Ghidra : La fonction start_backdoor n'est pas présente dans l'exécutable et est définie par une librairie. Je cherche la librairie utilisée grâce à la commande strings groupdel | grep .so. La librairie est donc /usr/lib/libsysd.so, je l'extraie et l'ouvre avec Ghidra : Il s'agit du flag en base 64. Flag :

```bash
strings groupdel | grep .so
/lib64/ld-linux-x86-64.so.2
libc.so.6
/usr/lib/libsysd.so
__dso_handle
```

### analysis: Analyse du fichier (command 3)

J'extraie donc l'exécutable /usr/sbin/groupdel et je l'ouvre avec Ghidra : La fonction start_backdoor n'est pas présente dans l'exécutable et est définie par une librairie. Je cherche la librairie utilisée grâce à la commande strings groupdel | grep .so. La librairie est donc /usr/lib/libsysd.so, je l'extraie et l'ouvre avec Ghidra : Il s'agit du flag en base 64. Flag :

```c
void start_backdoor(int param_1)
{
  if (param_1 == 0x31a4b3) {
    printf("debug");
    printf(
          "REdIQUNLe1N5c3RlbURJc0FGcmVuY2hFeHByZXNzaW9uQWJvdXRMaXZpbmdPdXRPZlJlc291cmNlZnVsbmVzc1dpd GhMaXR0bGVNb25leX0K"
          );
  }
  do {
    sleep(1);
    puts("Program running as intended.");
  } while( true );
}
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `DGHack2022/Forensics/VivrePasCher.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2022/Forensics/VivrePasCher.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Le Polyglotte

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E492711A33F9DF8C`
> Repository: apoirrier/CTFs-writeups
> Original path: BrigitteFriang/Polyglotte.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/BrigitteFriang/Polyglotte.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Comme tout challenge Forensics, je vérifie le type des fichiers avec file, les chaînes de caractères avec strings et les fichiers inclus avec binwalk. Le PDF contient une mine d'informations. Le début du fichier est ce qui suit, le fin est par contre des bytes non déchiffrables. On voit une partie HTML avec un script javascript qui définit un flag. En utilisant CyberChef, on découvre la chaîne de caractères [0]aa938a16. On remarque aussi une autre suite de chiffres en héxadécimal, qui se traduit par [1]4d862d5a. Enfin, on voit une grande série de chiffres, qui se traduit par: Ce document concerne l operation soleil atomique. Cette operation est strictement confidentielle et ne doit en aucun

## Concept

Reproduce the documented solution for Le Polyglotte and recover the flag.

## Objective

Reproduce the documented solution for Le Polyglotte and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Exploration
- Ouvrir le zip
- Dernier morceau
- Dernier morceau (command 2)

## Tools

python, strings, file, binwalk, hashcat, john, cyberchef, ghidra

## Phases

### analysis: Exploration

Comme tout challenge Forensics, je vérifie le type des fichiers avec file, les chaînes de caractères avec strings et les fichiers inclus avec binwalk. Le PDF contient une mine d'informations. Le début du fichier est ce qui suit, le fin est par contre des bytes non déchiffrables. On voit une partie HTML avec un script javascript qui définit un flag. En utilisant CyberChef, on découvre la chaîne de caractères [0]aa938a16. On remarque aussi une autre suite de chiffres en héxadécimal, qui se traduit

Documented artifact:

	
		Flag
		
	
	
	var flag = [91,48,93,97,97,57,51,56,97,49,54];
>
endobj

3 0 obj
>
endobj

4 0 obj
>
endobj

5 0 obj
>
>> >> /Contents 7 0 R /Type /Page >>
endobj

6 0 obj
>
>> >> /Contents [9 0 R 8 0 R] /Type /Page >>
endobj

7 0 obj
>
stream
BT
 /F1 50 Tf
 10 400 Td
 0 0 0 rg
  Tj
ET
endstream
endobj

8 0 obj
>
stream
BT
 /F1 70 Tf
 150 700 Td
 255 255 255 rg
 (Top Secret) Tj
ET
endstream
endobj

9 0 obj
>
stream
BT
 /F1 9 Tf
 30 600 Td
 1 0 0 700 0 0 Tm
 0 0 0 rg
 <43 65 20 64 6f 63 75 6d 65 6e 74 20 63 6f 6e 63 65 72 6e 65 20 6c 20 6f 70 65 72 61 74 69 6f 6e 20 73 6f 6c 65 69 6c 20 61 74 6f 6d 69 71 75 65 2e 0a 43 65 74 74 65 20 6

### analysis: Ouvrir le zip

Le reste du PDF ne semble pas donner plus d'informations. Je décide donc d'ouvrir le ZIP en brute forçant le mot de passe. J'utilise JohnTheRipper avec la liste rockyou.txt pour ouvrir le ZIP avec les commandes suivantes: J'obtiens alors le mot de passe finenuke, ce qui me permet d'ouvrir le ZIP. A l'intérieur, le fichier texte suivant: Et l'image suivante: On a trouvé un bout de flag, une clé, un iv. Mais il manque le morceau 2.

```bash
zip2john secrets.zip > secret_john
john --wordlist=rockyou.txt secret_john
```

**Expected:** Ange Albertini
key='\xce]`^+5w#\x96\xbbsa\x14\xa7\x0ei'
iv='\xc4\xa7\x1e\xa6\xc7\xe0\xfc\x82'
[3]4037402d4

### exploitation: Dernier morceau

Avec des recherches sur Google en combinant le titre du challenge et Ange Albertini, je tombe sur cette présentation. J'obtiens toutes les informations nécessaires sur les fichiers polyglottes. Effectivement, le fichier est à la fois un PDF, une page web, contient des données cachées... La seule chose non testée et qui semble intéressante et d'encrypter ou décrypter le fichier, surtout qu'on a un IV et une clé. J'ai mis un peu de temps à trouver, mais finalement le hint m'a aidé à trouver le cip

```c
undefined8 main(void)
{
  size_t sVar1;
  byte *__dest;
  long in_FS_OFFSET;
  char local_28 [24];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  puts("Operation Soleil Atomique");
  printf("Entrez le mot de passe : ");
  fgets(local_28,0x10,stdin);
  sVar1 = strlen(local_28);
  __dest = (byte *)malloc(sVar1 + 1);
  strcpy((char *)__dest,local_28);
  checkpassword(__dest);
  if (((((((__dest[1] ^ *__dest) == 0x69) && ((__dest[2] ^ __dest[1]) == 0x6f)) &&
        ((__dest[3] ^ __dest[2]) == 0x38)) &&
       (((__dest[4] ^ __dest[3]) == 0x56 && ((__dest[5] ^ __dest[4]) == 0x50)))) &&
      (((__dest[6] ^ __dest[5]) == 0x57 &&
       (((__dest[7] ^ __dest[6]) == 0x50 && ((__dest[8] ^ __dest[7]) == 0x56)))))) &&
     (((__dest[9] ^ __dest[8]) == 6 && (__dest[9] == 0x34)))) {
    puts("Bravo");
                    /* WARNING: Subroutine does not return */
    exit(0);
  }
  puts("Mauvais mot de passe");
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return 0;
}
```

### exploitation: Dernier morceau (command 2)

Avec des recherches sur Google en combinant le titre du challenge et Ange Albertini, je tombe sur cette présentation. J'obtiens toutes les informations nécessaires sur les fichiers polyglottes. Effectivement, le fichier est à la fois un PDF, une page web, contient des données cachées... La seule chose non testée et qui semble intéressante et d'encrypter ou décrypter le fichier, surtout qu'on a un IV et une clé. J'ai mis un peu de temps à trouver, mais finalement le hint m'a aidé à trouver le cip

```python
#!/usr/bin/env python3
import angr, time, claripy

BINARY='./evil'
OUTFILE='out'
FLAG_LENGTH = 0x10

GOOD = b"Bravo"
BAD = b"Mauvais"

t=time.time()
proj = angr.Project(BINARY, auto_load_libs=False)
print(proj.arch)
print(proj.filename)
print("Entry: 0x%x" % proj.entry)

password = "flag", 8*FLAG_LENGTH)
state = proj.factory.entry_state(args=[BINARY, OUTFILE], stdin=password)
simgr = proj.factory.simulation_manager(state)
simgr.explore(find=lambda s: GOOD in s.posix.dumps(1), avoid=lambda s: BAD in s.posix.dumps(1))

print(simgr.found[0].posix.dumps(0))
print(time.time() - t, "seconds")
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `BrigitteFriang/Polyglotte.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/BrigitteFriang/Polyglotte.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

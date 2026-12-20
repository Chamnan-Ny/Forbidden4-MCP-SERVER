# 0000

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3F7EB68B1537C7E6`
> Repository: Dvd848/CTFs
> Original path: 2023_GoogleCTF_BQ/0000.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_GoogleCTF_BQ/0000.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2023 GoogleCTF BQ
**Difficulty:** 

## Description

Julius Caesar used the Caesar cipher to send secret messages to his generals during his military campaigns. The cipher is a simple substitution cipher that shifts each letter of the alphabet by a certain number of positions. Caesar used a shift of three, so each letter in his messages was replaced by the letter three positions to its right in the alphabet. For example, the letter "A" would be replaced by the letter "D," the letter "B" would be replaced by the letter "E," and so on. Caesar's generals knew the shift value, so they could easily decrypt the messages. However, the cipher was still effective at protecting Caesar's messages from his enemies, who did not know the shift value. Caesar

## Concept

Julius Caesar used the Caesar cipher to send secret messages to his generals during his military campaigns. The cipher is a simple substitution cipher that shifts each letter of the alphabet by a certain number of positions. Caesar used a shift of three, so each letter in his messages was replaced by the letter three positions to its right in the alphabet. For example, the letter "A" would be replaced by the letter "D," the letter "B" would be replaced by the letter "E," and so on. Caesar's generals knew the shift value, so they could easily decrypt the messages. However, the cipher was still effective at protecting Caesar's messages from his enemies, who did not know the shift value. Caesar

## Objective

Reproduce the documented solution for 0000 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 0
- Challenge 0 (command 2)
- Challenge 1
- Challenge 1 (command 2)

## Tools

python

## Phases

### analysis: Challenge 0

Let's test your knowledge on Caesar's methods This is ROT13, translation is:

Documented artifact:
Naljnl, Pnrfne jnf n fxvyyrq pbzzhavpngbe, naq ur hfrq n inevrgl bs zrgubqf gb xrrc uvf zrffntrf frperg sebz uvf rarzvrf. Bar bs gurfr zrgubqf jnf gur Pnrfne pvcure, n fvzcyr grpuavdhr gb boshfpngr pbzzhavpngvbaf. <REDACTED_FLAG>

### analysis: Challenge 0 (command 2)

Let's test your knowledge on Caesar's methods This is ROT13, translation is:

Documented artifact:
Anyway, Caesar was a skilled communicator, and he used a variety of methods to keep his 
messages secret from his enemies. One of these methods was the Caesar cipher, a simple 
technique to obfuscate communications. <REDACTED_FLAG>

### analysis: Challenge 1

This one is not exactly caeser but it might be the key This is a Vigenère cipher and the key is caeser:

Documented artifact:
Vhi Nixgnije tkplwr zu a tglpcltzasgtmu sldsxatlvisf czrhij. Ik ks e eoig sshhzutmuakgd zwrjkor gf kje Gsejcr gapygr, azitj uwws r uirylv uhmxt mclyw tf gngjygv tlw eevivw mvuseye. <REDACTED_FLAG>

### analysis: Challenge 1 (command 2)

This one is not exactly caeser but it might be the key This is a Vigenère cipher and the key is caeser:

Documented artifact:
The Vigenere cipher is a polyalphabetic substitution cipher. It is a more sophisticated 
version of the Caesar cipher, which uses a single shift value to encrypt the entire message. 
<REDACTED_FLAG>

### analysis: Challenge 2

We use our alphabet too frequently, let's try an alternative one This is a substitution cipher, solvable with this online service for example.

Documented artifact:
PDV KLRBC IOEXQ AEY TLGMF EJVO PDV NSWH ZEU.
PDRF PVYP RF S MSQUOSG, XDRBD GVSQF PDSP RP BEQPSRQF SNN 26 NVPPVOF EA PDV VQUNRFD SNMDSIVP. PDRF GSCVF RP RZVSN AEO AOVKLVQBH SQSNHFRF, SF PDV BOHMPSQSNHFP BSQ BEGMSOV PDV AOVKLVQBH EA NVPPVOF RQ PDV BRMDVOPVYP PE PDV CQEXQ AOVKLVQBH EA NVPPVOF RQ PDV VQUNRFD NSQULSUV.

AEO VYSGMNV, PDV GEFP BEGGEQ NVPPVO RQ PDV VQUNRFD NSQULSUV RF V. RA PDV GEFP BEGGEQ NVPPVO RQ PDV BRMDVOPVYP RF Y, PDVQ PDV BOHMPSQSNHFP BSQ SFFLGV PDSP Y RF NRCVNH PE IV S FLIFPRPLPREQ AEO V.

EPDVO BEGGEQ NVPPVOF RQ PDV VQUNRFD NSQULSUV RQBNLZV P, S, E, R, Q, F, SQZ D. PDV BOHMPSQSNHFP BSQ LFV PDRF RQAEOGSPREQ PE GSCV VZLBSPVZ ULVFFVF SIELP PDV EPDVO FLIFPRPLPREQF RQ PDV BRMDVOPVYP.

<REDACTED_FLAG>

### analysis: Challenge 2 (command 2)

We use our alphabet too frequently, let's try an alternative one This is a substitution cipher, solvable with this online service for example.

Documented artifact:
THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG.
THIS TEXT IS A PANGRAM, WHICH MEANS THAT IT CONTAINS ALL 26 LETTERS OF THE ENGLISH ALPHABET. THIS MAKES IT IDEAL FOR FREQUENCY ANALYSIS, AS THE CRYPTANALYST CAN COMPARE THE FREQUENCY OF LETTERS IN THE CIPHERTEXT TO THE KNOWN FREQUENCY OF LETTERS IN THE ENGLISH LANGUAGE.

FOR EXAMPLE, THE MOST COMMON LETTER IN THE ENGLISH LANGUAGE IS E. IF THE MOST COMMON LETTER IN THE CIPHERTEXT IS X, THEN THE CRYPTANALYST CAN ASSUME THAT X IS LIKELY TO BE A SUBSTITUTION FOR E.

OTHER COMMON LETTERS IN THE ENGLISH LANGUAGE INCLUDE T, A, O, I, N, S, AND H. THE CRYPTANALYST CAN USE THIS INFORMATION TO MAKE EDUCATED GUESSES ABOUT THE OTHER SUBSTITUTIONS IN THE CIPHERTEXT.

<REDACTED_FLAG>

### analysis: Challenge 3

This tricky one introduces transposition This one was a bit trickier to solve. As a transposition cipher, the plaintext got encrypted by splitting it into chunks of length n, writing them one over the other in a table, and shuffling the columns. To decrypt it, we need to perform the opposite procedure. It would be very helpful if we could identify a word standing out. Luckily, if we carefully inspect the characters of the ciphertext, we can see some capital letters which spell out FLAG, in addit

Documented artifact:
rs␣r␣enigm␣␣aierhe␣i␣gluucsclhetersnti␣a␣rla␣t␣riayrgpetai␣diu␣Fawhiho}sipatfy␣ihr␣a␣rfa␣pes␣etohwrea␣octtonee␣eihetTpxcdeghi␣ro␣ped␣yGaledemXToneepetlhtseghectnatanst␣ripctiharaics␣foarscee␣ebrn␣te␣doemrr␣c__ltcsaicsa␣coo␣wbrn␣␣aranmeibti,haarhra,sipklti␣ci.ctst␣a␣lxtcnaenlkLeoakelXpohry␣patakrntd␣cilxsU␣inehe␣cwthers␣rpo␣narahhtr␣aienlsrtrr␣o.{rd___nXnti␣␣ornrtoyrgoors␣te.ksip␣␣crs␣␣c␣pohelhgctn␣ie␣erntatecg␣teeeAsuvesuX

### analysis: Challenge 3 (command 2)

This tricky one introduces transposition This one was a bit trickier to solve. As a transposition cipher, the plaintext got encrypted by splitting it into chunks of length n, writing them one over the other in a table, and shuffling the columns. To decrypt it, we need to perform the opposite procedure. It would be very helpful if we could identify a word standing out. Luckily, if we carefully inspect the characters of the ciphertext, we can see some capital letters which spell out FLAG, in addit

Documented artifact:
rs r enigm  aierhe i gluucsclhetersnti a rla t riayrgpetai diu Fawhiho}
sipatfy ihr a rfa pes etohwrea octtonee eihetTpxcdeghi ro ped yGaledemX
Toneepetlhtseghectnatanst ripctiharaics foarscee ebrn te doemrr c__ltcs
aicsa coo wbrn  aranmeibti,haarhra,sipklti ci.ctst a lxtcnaenlkLeoakelX
pohry patakrntd cilxsU inehe cwthers rpo narahhtr aienlsrtrr o.{rd___nX
nti  ornrtoyrgoors te.ksip  crs  c pohelhgctn ie erntatecg teeeAsuvesuX

### analysis: Challenge 3 (command 3)

This tricky one introduces transposition This one was a bit trickier to solve. As a transposition cipher, the plaintext got encrypted by splitting it into chunks of length n, writing them one over the other in a table, and shuffling the columns. To decrypt it, we need to perform the opposite procedure. It would be very helpful if we could identify a word standing out. Luckily, if we carefully inspect the characters of the ciphertext, we can see some capital letters which spell out FLAG, in addit

Documented artifact:
rs r enigm  aierhe i gluucsclhetersnti a rla t riayrgpetai diu Fawhiho}
aicsa coo wbrn  aranmeibti,haarhra,sipklti ci.ctst a lxtcnaenlkLeoakelX
nti  ornrtoyrgoors te.ksip  crs  c pohelhgctn ie erntatecg teeeAsuvesuX
sipatfy ihr a rfa pes etohwrea octtonee eihetTpxcdeghi ro ped yGaledemX
pohry patakrntd cilxsU inehe cwthers rpo narahhtr aienlsrtrr o.{rd___nX
Toneepetlhtseghectnatanst ripctiharaics foarscee ebrn te doemrr c__ltcs

## Source

- Repository: `Dvd848/CTFs`
- Path: `2023_GoogleCTF_BQ/0000.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2023_GoogleCTF_BQ/0000.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

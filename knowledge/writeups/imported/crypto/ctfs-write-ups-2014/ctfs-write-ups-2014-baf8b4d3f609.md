# ASIS Cyber Security Contest Finals 2014: Ultra Secure

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-638DE46F9DD13604`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-finals-2014/ultra-secure/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/ultra-secure/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Asis CTF Finals 2014
**Difficulty:** 

## Description

First let's connect to the service and see what we need to do If you google some of key features of this cryptosystem we quickly come to the conclusion that this is a Paillier cryptosystem. Answering Paillier gives us new information. It seems like we can encrypt and decrypt messages and we can but there are some limitations: We can only encrypt/decrypt integers We can't decrypt the secret (duh it's likely the flag) We can't decrypt/encrypt really large numbers. An interesting feature of the Paillier system is the Homomorphic properties. This identity is really usefull: This means we can know D(secret) + m_2 by decrypting the encrypted version of m_2 multiplied with secret. But since we can'

## Concept

First let's connect to the service and see what we need to do If you google some of key features of this cryptosystem we quickly come to the conclusion that this is a Paillier cryptosystem. Answering Paillier gives us new information. It seems like we can encrypt and decrypt messages and we can but there are some limitations: We can only encrypt/decrypt integers We can't decrypt the secret (duh it's likely the flag) We can't decrypt/encrypt really large numbers. An interesting feature of the Paillier system is the Homomorphic properties. This identity is really usefull: This means we can know D(secret) + m_2 by decrypting the encrypted version of m_2 multiplied with secret. But since we can'

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Finals 2014: Ultra Secure and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python

## Phases

### analysis: Write-up

First let's connect to the service and see what we need to do If you google some of key features of this cryptosystem we quickly come to the conclusion that this is a Paillier cryptosystem. Answering Paillier gives us new information. It seems like we can encrypt and decrypt messages and we can but there are some limitations: We can only encrypt/decrypt integers We can't decrypt the secret (duh it's likely the flag) We can't decrypt/encrypt really large numbers. An interesting feature of the Pai

```bash
nc asis-ctf.ir 12445

    Here we use a well-known cryptosystem, which introduced in late 90s as a part of PhD Thesis. This cryptosystem is a probabilistic asymmetric algorithm, so computer nerds are familiar with the basics. The power of this cryptosystem is based on the fact that no efficient general method for computing discrete logarithms on conventional computers is known. In real world it could be used in a situation where there is a need for anonymity and a mechanism to validate, like election.
What's the name of this cryptosystem?
```

**Expected:** 312297583190587351458137431380785408561144079636591681208619346428876861270850912733847184254477966663881634771561389507014978092603348639752023175244091649730048589982867752333512863931604180416460758858834247438893704154885898939981322625658760458931477676038950504043387828218684225085126061041045616606366038003171348569328265909629270290356532433942132981636025919553658034062710641354232206614287339987328297437585450601990328499529000849761619575357764721850032262663234053608997621038879298169658587018163190471754083729630359432041430309138927003684672819536681979821421566465558117262044624406325139876689

### analysis: Write-up (command 2)

First let's connect to the service and see what we need to do If you google some of key features of this cryptosystem we quickly come to the conclusion that this is a Paillier cryptosystem. Answering Paillier gives us new information. It seems like we can encrypt and decrypt messages and we can but there are some limitations: We can only encrypt/decrypt integers We can't decrypt the secret (duh it's likely the flag) We can't decrypt/encrypt really large numbers. An interesting feature of the Pai

```bash
nc asis-ctf.ir 12445

...

What's the name of this cryptosystem?
Paillier
The secret is: 45710623737087701711820134797542238364727935815041561117965550719730211404995880962189849763186419941404256428269541230638298594081804054803929405338706331501510355769791788035782101048794197150178174026969607210826909631760346060869225182396182048777369368142016863385200586265163953840808342248328628488558966204179925698305553258440383522033840372138701862745580428470631799476191017336213672662419943702985732053645939959855799510630518494500337262650866518227631714070805564029135334485129969768206948775297659476280347999959347004640627153560223776086816027050734375066512946795924861244218488564290260122095
Tell us your choise:
------------------------
[E]ncrypt: [D]ecrypt:
```

**Expected:** 312297583190587351458137431380785408561144079636591681208619346428876861270850912733847184254477966663881634771561389507014978092603348639752023175244091649730048589982867752333512863931604180416460758858834247438893704154885898939981322625658760458931477676038950504043387828218684225085126061041045616606366038003171348569328265909629270290356532433942132981636025919553658034062710641354232206614287339987328297437585450601990328499529000849761619575357764721850032262663234053608997621038879298169658587018163190471754083729630359432041430309138927003684672819536681979821421566465558117262044624406325139876689

### analysis: Write-up (command 3)

First let's connect to the service and see what we need to do If you google some of key features of this cryptosystem we quickly come to the conclusion that this is a Paillier cryptosystem. Answering Paillier gives us new information. It seems like we can encrypt and decrypt messages and we can but there are some limitations: We can only encrypt/decrypt integers We can't decrypt the secret (duh it's likely the flag) We can't decrypt/encrypt really large numbers. An interesting feature of the Pai

Documented artifact:
D(E(m_1, r_1)*E(m_2, r_2) % n**2) = m_1 + m_2 % n

**Expected:** 312297583190587351458137431380785408561144079636591681208619346428876861270850912733847184254477966663881634771561389507014978092603348639752023175244091649730048589982867752333512863931604180416460758858834247438893704154885898939981322625658760458931477676038950504043387828218684225085126061041045616606366038003171348569328265909629270290356532433942132981636025919553658034062710641354232206614287339987328297437585450601990328499529000849761619575357764721850032262663234053608997621038879298169658587018163190471754083729630359432041430309138927003684672819536681979821421566465558117262044624406325139876689

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-finals-2014/ultra-secure/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-finals-2014/ultra-secure/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

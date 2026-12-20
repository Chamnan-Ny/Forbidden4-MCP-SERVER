# Privacy-Enhanced Mail?

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-542B03AAE5BDD201`
> Repository: AnouarVision/ctf-writeups
> Original path: CryptoHack/General/DataFormats/PrivacyEnhancedEmail/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/CryptoHack/General/DataFormats/PrivacyEnhancedEmail/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Extract the private key exponent d as a decimal integer from a PEM-formatted RSA key. A .pem file containing an RSA private key is provided. The goal is to parse it and read the value of the private exponent d.

## Concept

Extract the private key exponent d as a decimal integer from a PEM-formatted RSA key. A .pem file containing an RSA private key is provided. The goal is to parse it and read the value of the private exponent d.

## Objective

Reproduce the documented solution for Privacy-Enhanced Mail? and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- The PEM format
- DER and ASN.1
- Script
- Output

## Tools

python, file, openssl, pycryptodome

## Phases

### analysis: The PEM format

PEM (*Privacy-Enhanced Mail*) is a container format for cryptographic material: keys, certificates, certificate signing requests. Originally defined in RFC 1421 (1993) and still widely used today. Its structure is straightforward: The header and footer delimit the content and indicate its type. The exact number of hyphens (five on each side) is mandatory; any deviation causes cryptographic tools to reject the file.

Documented artifact:
-----BEGIN -----

-----END -----

### analysis: DER and ASN.1

The data inside the PEM envelope is Base64-encoded DER. DER (*Distinguished Encoding Rules*) is a binary serialisation of ASN.1 (*Abstract Syntax Notation One*) structures. ASN.1 is a schema language that describes the layout of structured data; DER is one specific binary encoding of that layout. For an RSA private key, the ASN.1 structure (defined in PKCS#1, RFC 8017) is: All nine components of the RSA key are stored in the file. PyCryptodome's RSA.import_key() parses this structure and exposes

Documented artifact:
RSAPrivateKey ::= SEQUENCE {
  version           Version,
  modulus           INTEGER,  -- n
  publicExponent    INTEGER,  -- e
  privateExponent   INTEGER,  -- d
  prime1            INTEGER,  -- p
  prime2            INTEGER,  -- q
  exponent1         INTEGER,  -- d mod (p-1)
  exponent2         INTEGER,  -- d mod (q-1)
  coefficient       INTEGER   -- q^{-1} mod p
}

### analysis: Script

RSA.import_key() automatically detects the PEM envelope, Base64-decodes the payload, parses the DER-encoded ASN.1 structure and returns an RsaKey object. The private exponent is accessible as key.d.

```python
#!/usr/bin/env python3

from Crypto.PublicKey import RSA

with open("privacy_enhanced_mail.pem", "rb") as f:
    key = RSA.import_key(f.read())

print("n =", key.n)
print("e =", key.e)
print("d =", key.d)
```

**Expected:** returns an RsaKey object.

### analysis: Output

Perform the documented Output step.

Documented artifact:
n = 26124679192169889396930934594832586381657134721686408924896834485060090555447728243939971092349402332074454486145878854389143530141373933722653891290019906610577753022692077234140341656358959283765125231270643044696534867962805725825537895613786330008756084561171245956707982250227295378042076449176123946956113645318308358321054079310928155027500387749858456348127116165713751772907631453999182598166262185646676504916701909739665176036875153096733843037813451945185657285876119684429491038512154912202328310916557054320574419560706752579862983046984243934133129484246182865617610979022586832515264075436754108666379
e = 65537
d = 156827002880563313647871710458199736549911499491979599298608612281800217073168519244562055436655658108926741900598313302314369709144747745627149456205191443897851589089941819513488460174325064641635649609937842541533954067991013147600334450651934295925123499520209829322185244623410021020620634354893188133164645116217369439384407104706949123362376802197462045951289591618005952163662375382964473353758188719525200269931021483288970835471842864932411915059536016688589411297909669092369411278513702024211358970910867635698847600991122910720569706363804173490195797

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** 15682700288056331364787171045819973654991149949197959929860861228180021707316851924456205543665565810892674190059831330231436970914474774562714945620519144389785158908994181951348846017432506464163564960993784254153395406799101314760033445065193429592512349952020982932218524462341002102062063435489318813316464511621736943938440710470694912336237680219746204595128959161800595216366237538296447335375818871952520026993102148328897083547184286493241191505953601668858941129790966909236941127851370202421135897091086763569884760099112291072056970636380417349019579768748054760104838790424708988260443926906673795975104689

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `CryptoHack/General/DataFormats/PrivacyEnhancedEmail/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/CryptoHack/General/DataFormats/PrivacyEnhancedEmail/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Break In 2017 - Mysterious GIF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FEC52C4D85FBB079`
> Repository: ctfs/write-ups-2017
> Original path: breakin-ctf-2017/misc/Mysterious-GIF/README.md
> Source: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/breakin-ctf-2017/misc/Mysterious-GIF/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Breakin CTF 2017
**Difficulty:** 

## Description

by ironmaniiith The given GIF when analyzed with binwalk gives you the following information As we can see, it's much more than just a GIF, some extra zip file is also present at the last of the GIF. The original size of the given GIF is: 2783442 bytes. Hence when you extract the last 2783442-2670386, i.e. 113056 bytes, you get a zip file, which on extracting gives a zip file again by the name of temp.zip. This file is not actually a zip file (which can be found by using binwalk again on temp.zip), but rather it's a concatenation of several (265) encrypted files, starting from partaa.enc and going till partke.enc Now the next target is to find a way to decrypt these encrypted files. On obser

## Concept

by ironmaniiith The given GIF when analyzed with binwalk gives you the following information As we can see, it's much more than just a GIF, some extra zip file is also present at the last of the GIF. The original size of the given GIF is: 2783442 bytes. Hence when you extract the last 2783442-2670386, i.e. 113056 bytes, you get a zip file, which on extracting gives a zip file again by the name of temp.zip. This file is not actually a zip file (which can be found by using binwalk again on temp.zip), but rather it's a concatenation of several (265) encrypted files, starting from partaa.enc and going till partke.enc Now the next target is to find a way to decrypt these encrypted files. On obser

## Objective

Reproduce the documented solution for Break In 2017 - Mysterious GIF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings, file, binwalk, openssl

## Phases

### analysis: Write-up

by ironmaniiith The given GIF when analyzed with binwalk gives you the following information As we can see, it's much more than just a GIF, some extra zip file is also present at the last of the GIF. The original size of the given GIF is: 2783442 bytes. Hence when you extract the last 2783442-2670386, i.e. 113056 bytes, you get a zip file, which on extracting gives a zip file again by the name of temp.zip. This file is not actually a zip file (which can be found by using binwalk again on temp.zi

Documented artifact:
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             GIF image data, version "89a", 440 x 608
2670386       0x28BF32        Zip archive data, at least v1.0 to extract, compressed size: 112890, uncompressed size: 112890, name: temp.zip
2783320       0x2A7858        End of Zip archive
2783420       0x2A78BC        End of Zip archive

### analysis: Write-up (command 2)

by ironmaniiith The given GIF when analyzed with binwalk gives you the following information As we can see, it's much more than just a GIF, some extra zip file is also present at the last of the GIF. The original size of the given GIF is: 2783442 bytes. Hence when you extract the last 2783442-2670386, i.e. 113056 bytes, you get a zip file, which on extracting gives a zip file again by the name of temp.zip. This file is not actually a zip file (which can be found by using binwalk again on temp.zi

Documented artifact:
comment: 4d494945767749424144414e42676b71686b6947397730424151454641415343424b6b776767536c41674541416f4942415144644d4e624c3571565769435172
comment: 5832773639712f377933536849507565707478664177525162524f72653330633655772f6f4b3877655a547834346d30414c6f75685634364b63514a6b687271
comment: 67384f79337335593546563177434b3736367532574c775672574d49554a47316a4444725276595049635135557143703545445143696f524d4763555a456732
comment: 75766c3134324c44424161654f4c7a464d3465324a637a532b307238356d5052724353786a4c4b4c614c774949516e5a58497058535552562f776a6877575231
comment: 664a474738512b7563454170615873634e435546343462506d344850434a2f306d7244435457482f59324350564a6b4e6b2b6f305637564f74484b734d4c344e
comment: 434e414a483434572f4952774a6e744e572b4e3848726770526b467567686d4e6a63776c456b7274554b4731735243792f2f57687544756e5632706853525176
comment: 486f74425a76796441674d424141454367674542414a79614e336d6c6b756e772b617137704b5561677636437a6442477964394a78447941706b314b374f4938
comment: 54

### analysis: Write-up (command 3)

by ironmaniiith The given GIF when analyzed with binwalk gives you the following information As we can see, it's much more than just a GIF, some extra zip file is also present at the last of the GIF. The original size of the given GIF is: 2783442 bytes. Hence when you extract the last 2783442-2670386, i.e. 113056 bytes, you get a zip file, which on extracting gives a zip file again by the name of temp.zip. This file is not actually a zip file (which can be found by using binwalk again on temp.zi

Documented artifact:
MIIEvwIBADANBgkqhkiG9w0BAQEFAASCBKkwggSlAgEAAoIBAQDdMNbL5qVWiCQr
X2w69q/7y3ShIPueptxfAwRQbROre30c6Uw/oK8weZTx44m0ALouhV46KcQJkhrq
g8Oy3s5Y5FV1wCK766u2WLwVrWMIUJG1jDDrRvYPIcQ5UqCp5EDQCioRMGcUZEg2
uvl142LDBAaeOLzFM4e2JczS+0r85mPRrCSxjLKLaLwIIQnZXIpXSURV/wjhwWR1
fJGG8Q+ucEApaXscNCUF44bPm4HPCJ/0mrDCTWH/Y2CPVJkNk+o0V7VOtHKsML4N
CNAJH44W/IRwJntNW+N8HrgpRkFughmNjcwlEkrtUKG1sRCy//WhuDunV2phSRQv
HotBZvydAgMBAAECggEBAJyaN3mlkunw+aq7pKUagv6CzdBGyd9JxDyApk1K7OI8
TBhsFM/3tBFeA1Y/Av+uhCLrygrkBye/ic7/+05o8S9+egMkRXNHKAuyR3gRikwY
vxEKcJgjZZLRFVyAY7/lGv4wNBh3bIPDfF1Dg9szYnkwIH9lLEFyemM74AiAYlcq
dVdZIE/bq2Z4JO0t9HCgHZNfQ7JdRfejNJQVYUD01Qu5dMtOR4eIMdbWkhbVXw2T
E0H7xQxtjwT6zUrpqEvvO7e3FHEsBIX65VRXRLbv9OoayJxcRqX8eJkRi4L/Yzo4
KTpEmkduJLXsFwt3aqQTbjZHXOlTT4NEdsH2p0TsCAECgYEA/e1bszO0a1+cBaDQ
jQO+Pv9BsJFDB3o1LGuUHMNS8FDpn3J46UkYyk52vIa0v4TcjqSSHNIvXW0TDEUk
bNFA1HpUxVxlw0Bieeh8Bg3HfXyQBhXvdTD7k0lsDmMEo4UPKYS6D5cYWyrwhd5n
CD0LrxebgO75RxL5QEIE+4CVIQkCgYEA3v8R/XKRVJPE4aEeg7pQ4uTvcFxjENNe
xx

## Source

- Repository: `ctfs/write-ups-2017`
- Path: `breakin-ctf-2017/misc/Mysterious-GIF/README.md`
- Commit: `29056b28ac3afdc026f36f00a597652149ef3225`
- URL: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/breakin-ctf-2017/misc/Mysterious-GIF/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

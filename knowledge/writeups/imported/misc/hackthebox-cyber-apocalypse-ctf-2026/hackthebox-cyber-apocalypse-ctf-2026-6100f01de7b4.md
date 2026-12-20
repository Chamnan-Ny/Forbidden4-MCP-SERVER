# Overstrike

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1CA88812EC6BA2CF`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: mobile/Overstrike/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/mobile/Overstrike/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Overstrike 15th July 2026 Prepared By: lawbyte Challenge Author: lawbyte Difficulty: Easy

## Concept

Install the APK and play it first. The game drops you underground as Elric, on a floor that ends at a pit of fire. The archive we need sits on the far side. The vow-stones that should bridge the gap are scattered in the dark, and a plate in the corner prints two 64-bit numbers. Gold seals lie around the floor. Walk over one and Carried Mark climbs by a few units, and the stones jump to a new scattered layout every time it changes. That tells us the mark controls the world. Collect all of them and the stones stay dark, so there is no way across by playing. The answer is in the binary. An APK is a zip file. Start with the native libraries, because they name the engine. libgodot_android.so mean

## Objective

Reproduce the documented solution for Overstrike and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Android APK inspection
- Reading decompiled C# in dnSpy or ILSpy
- Basic modular arithmetic

## Tools

python, strings, file, ghidra

## Phases

### analysis: Analysis

Install the APK and play it first. The game drops you underground as Elric, on a floor that ends at a pit of fire. The archive we need sits on the far side. The vow-stones that should bridge the gap are scattered in the dark, and a plate in the corner prints two 64-bit numbers. Gold seals lie around the floor. Walk over one and Carried Mark climbs by a few units, and the stones jump to a new scattered layout every time it changes. That tells us the mark controls the world. Collect all of them an

```bash
file Overstrike.apk
Overstrike.apk: Zip archive data, at least v2.0 to extract, compression method=store

unzip -l Overstrike.apk | grep -iE 'lib/|godot'
 71366968  lib/arm64-v8a/libgodot_android.so
  1374336  lib/arm64-v8a/libc++_shared.so
  3103832  lib/arm64-v8a/libmonosgen-2.0.so
```

**Expected:** Carried Mark : 0x0000000000000000
World Seal   : 0xE220A8397B1DCDAF
The vow-stones are dark. Your mark is not the true seal.

### analysis: Analysis (command 2)

Install the APK and play it first. The game drops you underground as Elric, on a floor that ends at a pit of fire. The archive we need sits on the far side. The vow-stones that should bridge the gap are scattered in the dark, and a plate in the corner prints two 64-bit numbers. Gold seals lie around the floor. Walk over one and Carried Mark climbs by a few units, and the stones jump to a new scattered layout every time it changes. That tells us the mark controls the world. Collect all of them an

```bash
unzip -j Overstrike.apk 'lib/arm64-v8a/libgodot_android.so' -d .
for m in TrueSeal CarriedMark '<REDACTED_FLAG>' Vaultrune UnsealRegistry; do
    echo "  $m : $(strings -a libgodot_android.so | grep -c "$m")"
  done
  TrueSeal : 0
  CarriedMark : 0
  <REDACTED_FLAG>
  Vaultrune : 0
  UnsealRegistry : 0
```

**Expected:** Carried Mark : 0x0000000000000000
World Seal   : 0xE220A8397B1DCDAF
The vow-stones are dark. Your mark is not the true seal.

### analysis: Analysis (command 3)

Install the APK and play it first. The game drops you underground as Elric, on a floor that ends at a pit of fire. The archive we need sits on the far side. The vow-stones that should bridge the gap are scattered in the dark, and a plate in the corner prints two 64-bit numbers. Gold seals lie around the floor. Walk over one and Carried Mark climbs by a few units, and the stones jump to a new scattered layout every time it changes. That tells us the mark controls the world. Collect all of them an

```bash
unzip -l Overstrike.apk | grep -c '\.dll'
342

unzip -l Overstrike.apk | grep -i 'Overstrike\.dll'
    61952  assets/.godot/mono/publish/x86_64/Overstrike.dll
    61952  assets/.godot/mono/publish/arm64/Overstrike.dll
```

**Expected:** Carried Mark : 0x0000000000000000
World Seal   : 0xE220A8397B1DCDAF
The vow-stones are dark. Your mark is not the true seal.

### analysis: The vulnerability

Open Overstrike.dll in dnSpy. A decompiler turns compiled code back into readable C#. Nothing is obfuscated, and the class names line up with what we saw in the game: GameState holds the two numbers from the plate. Cut to the parts that matter: _Process runs once per frame, and it rewrites WorldSeal from CarriedMark every time. So WorldSeal is not stored state. It is a calculated value, a print taken from the mark we carry. BridgeBuilder shows what the stones test, and that they keep testing it:

Documented artifact:
Class Archive
Class BridgeBuilder
Class CameraRig
Class GameState
Class Hud
Class IntroOverlay
Class JumpButton
Class Main
Class MarkPickup
Class Player
Class VirtualJoystick

**Expected:** shows what the stones test, and that they keep testing it: The seal is what the game shows and what the stones check, so it is the natural thing to attack with a memory editor.

### analysis: The vulnerability (command 2)

Open Overstrike.dll in dnSpy. A decompiler turns compiled code back into readable C#. Nothing is obfuscated, and the class names line up with what we saw in the game: GameState holds the two numbers from the plate. Cut to the parts that matter: _Process runs once per frame, and it rewrites WorldSeal from CarriedMark every time. So WorldSeal is not stored state. It is a calculated value, a print taken from the mark we carry. BridgeBuilder shows what the stones test, and that they keep testing it:

Documented artifact:
public class GameState : Node
{
	public ulong CarriedMark;

	public ulong WorldSeal;

	public const ulong TrueSeal = 15682021040575554950uL;

	private static readonly byte[] SealedRecord = new byte[56]
	{
		13, 86, 51, 68, 18, 110, 68, 15, 54, 61,
		236, 94, 135, 202, 213, 182, 4, 1, 182, 181,
		150, 228, 184, 126, 121, 224, 236, 220, 7, 82,
		153, 251, 179, 104, 0, 87, 32, 34, 3, 60,
		166, 96, 124, 50, 253, 31, 124, 179, 220, 157,
		120, 115, 19, 47, 96, 11
	};

	public bool WorldIsAligned => WorldSeal == 15682021040575554950uL;

	public override void _Process(double delta)
	{
		WorldSeal = Mix(CarriedMark);
	}
}

**Expected:** shows what the stones test, and that they keep testing it: The seal is what the game shows and what the stones check, so it is the natural thing to attack with a memory editor.

### analysis: The vulnerability (command 3)

Open Overstrike.dll in dnSpy. A decompiler turns compiled code back into readable C#. Nothing is obfuscated, and the class names line up with what we saw in the game: GameState holds the two numbers from the plate. Cut to the parts that matter: _Process runs once per frame, and it rewrites WorldSeal from CarriedMark every time. So WorldSeal is not stored state. It is a calculated value, a print taken from the mark we carry. BridgeBuilder shows what the stones test, and that they keep testing it:

Documented artifact:
public override void _Process(double delta)
{
	GameState instance = GameState.Instance;
	if (instance != null && instance.WorldSeal != _lastSeal)
	{
		Rebuild(instance.WorldSeal);        // rebuild whenever the seal changes
	}
}

private void Rebuild(ulong seal)
{
	bool flag = (_lastAligned = seal == 15682021040575554950uL);
	// aligned: a solid span.  otherwise: scatter the stones into the rift.
}

**Expected:** shows what the stones test, and that they keep testing it: The seal is what the game shows and what the stones check, so it is the natural thing to attack with a memory editor.

### analysis: 1. Read the mixing function

Everything depends on Mix. This is what dnSpy prints: Negative multipliers and >>> shifts hide what this is. The real code uses unsigned 64-bit values, and the decompiler printed those constants as signed numbers. Convert them back: 0x9E3779B97F4A7C15 is the golden ratio constant. Those three together are splitmix64, a small bit-mixing function from random number generators, used here unchanged.

Documented artifact:
public static ulong Mix(ulong x)
{
	long num = (long)x + -7046029254386353131L;
	long num2 = (num ^ (num >>> 30)) * -4658895280553007687L;
	long num3 = (num2 ^ (num2 >>> 27)) * -7723592293110705685L;
	return (ulong)(num3 ^ (num3 >>> 31));
}

### analysis: 1. Read the mixing function (command 2)

Everything depends on Mix. This is what dnSpy prints: Negative multipliers and >>> shifts hide what this is. The real code uses unsigned 64-bit values, and the decompiler printed those constants as signed numbers. Convert them back: 0x9E3779B97F4A7C15 is the golden ratio constant. Those three together are splitmix64, a small bit-mixing function from random number generators, used here unchanged.

```python
>>> for v in (-7046029254386353131, -4658895280553007687, -7723592293110705685):
...     print(hex(v & (2**64 - 1)))
0x9e3779b97f4a7c15
0xbf58476d1ce4e5b9
0x94d049bb133111eb
```

### exploitation: 3. Dump the class for the solver

Retyping a 56-byte array invites typos, so dump the class to disk and let the script parse it. dnSpy and ILSpy share the same decompiler, so this matches what the GUI shows. ilspycmd just scripts better.

```bash
dotnet tool install -g ilspycmd --version 9.1.0.7988
ilspycmd -t GameState Overstrike.dll > GameState.cs
```

**Expected:** shows.

### exploitation: 4. Run the solver

The script reads both constants out of GameState.cs, reverses the mixer, rebuilds the keystream, and XORs it over the blob. Run it in the same folder as GameState.cs: The last two lines are the challenge in miniature. Same blob, one wrong mark, and the Registry is unreadable. A standalone copy of the solver, with the constants written in, is in htb/solve.py.

```python
#!/usr/bin/env python3
"""Overstrike solver. Reads TrueSeal and SealedRecord from the decompiled source."""
import hashlib, re

MASK = (1 > 30)) * 0xBF58476D1CE4E5B9) & MASK
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
    return (z ^ (z >> 31)) & MASK

# Undo z = x ^ (x >> s). Each pass recovers more high bits, so repeat it.
def inv_xorshift_right(z, s):
    x = z
    for _ in range(64 // s + 1):
        x = z ^ (x >> s)
    return x & MASK

# Reverse the mixer. Both multipliers are odd, so they invert mod 2^64.
def unmix(z):
    z = inv_xorshift_right(z & MASK, 31)
    z = (z * pow(0x94D049BB133111EB, -1, 1 << 64)) & MASK
    z = inv_xorshift_right(z, 27)
    z = (z * pow(0xBF58476D1CE4E5B9, -1, 1 << 64)) & MASK
    z = inv_xorshift_right(z, 30)
    return (z - 0x9E3779B97F4A7C15) & MASK

# Same as UnsealRegistry(). key = SHA256(mark), keystream = SHA256(key || counter).
def unseal(carried):
    key = hashlib.sha256(carried.to_bytes(8, "little")).digest()
    ks, ctr = b"", 0
    while len(ks) < len(sealed):
        ks += hashlib.sha256(key + ctr.to_bytes(4, "little")).digest()
        ctr += 1
    return bytes(a ^ b for a, b in zip(sealed, ks))

carried = unmix(true_seal)
assert mix(carried) == true_seal, "inverse failed"
print(f"[+] forge CarriedMark = {carried}  (<REDACTED_FLAG>)")
print(f"[*] round-trip Mix(CarriedMark) == TrueSeal : {mix(carried) == true_seal}")
print(f"[+] {unseal(carried).decode()}")
print(f"[-] a wrong mark (7) unseals to noise: {unseal(7)[:16].hex()} ...")
```

### exploitation: 4. Run the solver (command 2)

The script reads both constants out of GameState.cs, reverses the mixer, rebuilds the keystream, and XORs it over the blob. Run it in the same folder as GameState.cs: The last two lines are the challenge in miniature. Same blob, one wrong mark, and the Registry is unreadable. A standalone copy of the solver, with the constants written in, is in htb/solve.py.

```bash
python3 solve.py
[*] TrueSeal   = 15682021040575554950  (0xD9A1BB0CABB52586)
[*] SealedRecord = 56 bytes
[+] forge CarriedMark = 15549431037298259574  (0xD7CAAD24DD98B676)
[*] round-trip Mix(CarriedMark) == TrueSeal : True
[+] <REDACTED_FLAG>
[-] a wrong mark (7) unseals to noise: 711924f0cee0363d1273a28c124a10f4 ...
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `mobile/Overstrike/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/mobile/Overstrike/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

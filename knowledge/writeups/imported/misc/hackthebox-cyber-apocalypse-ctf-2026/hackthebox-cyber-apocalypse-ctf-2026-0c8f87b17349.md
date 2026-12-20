# Salt Crown

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AD648A32A9B72E1F`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: mobile/Salt Crown/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/mobile/Salt%20Crown/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Salt Crown 16th July 2026 Prepared By: lawbyte Challenge Author: lawbyte Difficulty: Hard

## Concept

Play it for a few minutes first. The game is short and it shows you the shape of the problem. Elric has one button, SEAT, and no attack. The dead climb out of drains in the road and march toward the city behind him. Two readouts move as they come: STRIKE-PLATE LOAD climbs, HOST COHESION falls. Shards that took sit in the road glowing cyan. The briefing sets the rule. Place five shards on the exact beat. It never says which beat, and nothing in the game ever will.

## Objective

Reproduce the documented solution for Salt Crown and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Android APK inspection
- Reading decompiled C# in dnSpy
- Static analysis of stripped ARM64 in Ghidra
- Porting an algorithm from disassembly to a script

## Tools

python, strings, file, ghidra

## Phases

### analysis: Unpacking the APK

An APK is a ZIP file, so list it. Four things are worth picking out. The two libgodot_android.so files are the stock Godot engine, one per architecture. They hold no challenge code. Ruling them out now saves a long detour into a 76 MB binary. The libmonosgen files beside them say the game runs a Mono runtime, so there is managed code somewhere. SaltCrown.dll matches the package name and is small. That is the game logic. The two copies are identical, because IL does not care about the CPU. libash

```bash
unzip -l SaltCrown.apk | sort -rn | head -14
 81414520   lib/x86_64/libgodot_android.so
 76461152   lib/arm64-v8a/libgodot_android.so
  3269544   lib/x86_64/libmonosgen-2.0.so
  3103832   lib/arm64-v8a/libmonosgen-2.0.so
   836552   lib/x86_64/libSystem.IO.Compression.Native.so
   759248   lib/arm64-v8a/libSystem.IO.Compression.Native.so
   430080   lib/arm64-v8a/libashvault.android.template_release.arm64.so
   409600   lib/x86_64/libashvault.android.template_release.x86_64.so
   117760   assets/.godot/mono/publish/x86_64/SaltCrown.dll
   117760   assets/.godot/mono/publish/arm64/SaltCrown.dll
     8036   AndroidManifest.xml
     1024   assets/native/ashvault.gdextension
      256   assets/rubbings/ashvault.dat
```

### analysis: Reading the managed half

Pull the DLL out and check what it is. BSJB is the signature of the CLI metadata header. It means the file holds CIL bytecode, the .NET intermediate language, and no native machine code. A native decompiler cannot read it. Pointing Ghidra at it goes about how you would expect: Ghidra guesses a CPU that is not there, then chokes on the metadata. It can describe the PE wrapper, but it has no CIL decompiler. Keep it open though. There is a file in this APK it is right for. For managed code we use d

```bash
unzip -j SaltCrown.apk 'assets/.godot/mono/publish/arm64/SaltCrown.dll' -d .
file SaltCrown.dll
SaltCrown.dll: PE32+ executable (DLL) (console) Aarch64 Mono/.Net assembly, for MS Windows, 2 sections
```

**Expected:** INFO  Using Loader: Portable Executable (PE) (AutoImporter)
INFO  Using Language/Compiler: AARCH64:LE:64:v8A:windows (AutoImporter)
ERROR Failed to markup Constant: Cannot read field "streamIndex" because "blob" is null (CliStreamMetadata)

### analysis: Reading the managed half (command 2)

Pull the DLL out and check what it is. BSJB is the signature of the CLI metadata header. It means the file holds CIL bytecode, the .NET intermediate language, and no native machine code. A native decompiler cannot read it. Pointing Ghidra at it goes about how you would expect: Ghidra guesses a CPU that is not there, then chokes on the metadata. It can describe the PE wrapper, but it has no CIL decompiler. Keep it open though. There is a file in this APK it is right for. For managed code we use d

```bash
xxd SaltCrown.dll | grep -i bsjb | head -1
00011530: 072a 0000 4253 4a42 0100 0100 0000 0000  .*..BSJB........
```

**Expected:** INFO  Using Loader: Portable Executable (PE) (AutoImporter)
INFO  Using Language/Compiler: AARCH64:LE:64:v8A:windows (AutoImporter)
ERROR Failed to markup Constant: Cannot read field "streamIndex" because "blob" is null (CliStreamMetadata)

### analysis: Reading the managed half (command 3)

Pull the DLL out and check what it is. BSJB is the signature of the CLI metadata header. It means the file holds CIL bytecode, the .NET intermediate language, and no native machine code. A native decompiler cannot read it. Pointing Ghidra at it goes about how you would expect: Ghidra guesses a CPU that is not there, then chokes on the metadata. It can describe the PE wrapper, but it has no CIL decompiler. Keep it open though. There is a file in this APK it is right for. For managed code we use d

```bash
dnSpy.exe SaltCrown.dll
```

**Expected:** INFO  Using Loader: Portable Executable (PE) (AutoImporter)
INFO  Using Language/Compiler: AARCH64:LE:64:v8A:windows (AutoImporter)
ERROR Failed to markup Constant: Cannot read field "streamIndex" because "blob" is null (CliStreamMetadata)

### analysis: The vulnerability

Director.Forge is where the flag comes from. Two things fall out of this straight away. Only seats where Bites is true get folded in. And the fold takes two values per seat: ChokeIndex, and Tolerances.PhaseBucket(ChokeIndex). Where the seat physically sits never enters. So the whole challenge is those two numbers, for every choke that bites. Now look at what Unseal does. The flag is not in the assembly. There is a 24 byte blob and a keystream built from measured. Searching for the flag confirms

Documented artifact:
private void Forge()
{
	uint measured = 2166136261u;
	foreach (ShardSeat seat in _seats.Where((ShardSeat s) => s.Bites).OrderBy((ShardSeat s) => s.ChokeIndex))
	{
		measured = SaltCrownSpec.Measure(measured, seat.ChokeIndex, Tolerances.PhaseBucket(seat.ChokeIndex));
	}
	Crown = SaltCrownSpec.Unseal(measured);
	State = Phase.Forged;
}

**Expected:** returns something flag shaped: <REDACTED_FLAG>

### analysis: The vulnerability (command 2)

Director.Forge is where the flag comes from. Two things fall out of this straight away. Only seats where Bites is true get folded in. And the fold takes two values per seat: ChokeIndex, and Tolerances.PhaseBucket(ChokeIndex). Where the seat physically sits never enters. So the whole challenge is those two numbers, for every choke that bites. Now look at what Unseal does. The flag is not in the assembly. There is a 24 byte blob and a keystream built from measured. Searching for the flag confirms

Documented artifact:
public static class SaltCrownSpec
{
	private static readonly byte[] SealedSpec = new byte[24]
	{
		117, 201, 171, 107, 154, 83, 207, 191, 31, 233,
		126, 74, 147, 148, 37, 224, 41, 207, 135, 169,
		194, 128, 222, 220
	};

	private const string Frame = "HTB";

	public const uint Unmeasured = 2166136261u;

	public static uint Measure(uint acc, int chokeIndex, uint phaseBucket)
	{
		acc = Mix(acc, (uint)chokeIndex);
		acc = Mix(acc, phaseBucket);
		return acc;
	}

	public static string Unseal(uint measured)
	{
		byte[] array = new byte[SealedSpec.Length];
		uint num = measured;
		for (int i = 0; i > 24));
		}
		return "<REDACTED_FLAG>";
	}

**Expected:** returns something flag shaped: <REDACTED_FLAG>

### analysis: The vulnerability (command 3)

Director.Forge is where the flag comes from. Two things fall out of this straight away. Only seats where Bites is true get folded in. And the fold takes two values per seat: ChokeIndex, and Tolerances.PhaseBucket(ChokeIndex). Where the seat physically sits never enters. So the whole challenge is those two numbers, for every choke that bites. Now look at what Unseal does. The flag is not in the assembly. There is a 24 byte blob and a keystream built from measured. Searching for the flag confirms

```bash
strings -a -e l SaltCrown.dll | grep "<REDACTED_FLAG>"
<REDACTED_FLAG>
strings -a -e l SaltCrown.dll | grep "p3rf3ct"
$
```

**Expected:** returns something flag shaped: <REDACTED_FLAG>

### analysis: The face and the spine

Tolerances decides whether a seat bites. It checks two conditions, and only one of them decides anything. This is a position check. It is readable, it looks like the rule, and it is not enough on its own. It is the decoy. The condition that actually matters is timing: ShardSeat.Resolve shows both together: Put a shard on a perfect choke at the wrong moment and it seats without complaint, contributes nothing, and the march walks over it. A perfect face on a wrong spine, which is the theme of the

Documented artifact:
public static bool SeatsAtChoke(Vector3 pos, out int index)
	{
		index = -1;
		float num = float.MaxValue;
		for (int i = 0; i  8.1f))
			{
				float num3 = new Vector2(pos.X, pos.Z - num2).Length();
				if (num3 = 0;
	}

**Expected:** shows both together: Put a shard on a perfect choke at the wrong moment and it seats without complaint, contributes nothing, and the march walks over it.

### analysis: The face and the spine (command 2)

Tolerances decides whether a seat bites. It checks two conditions, and only one of them decides anything. This is a position check. It is readable, it looks like the rule, and it is not enough on its own. It is the decoy. The condition that actually matters is timing: ShardSeat.Resolve shows both together: Put a shard on a perfect choke at the wrong moment and it seats without complaint, contributes nothing, and the march walks over it. A perfect face on a wrong spine, which is the theme of the

Documented artifact:
public static uint PhaseBucket(int index)
	{
		return WearLattice.AdmitBucket(index);
	}

	public static uint BeatBucket(float phase)
	{
		return (uint)(Frac(phase) * 256f) & 0xFF;
	}

	public static bool EngagesCleanly(int index, float phaseAtBedding)
	{
		return BucketDistance(BeatBucket(phaseAtBedding), PhaseBucket(index)) <= 8;
	}

**Expected:** shows both together: Put a shard on a perfect choke at the wrong moment and it seats without complaint, contributes nothing, and the march walks over it.

### analysis: The face and the spine (command 3)

Tolerances decides whether a seat bites. It checks two conditions, and only one of them decides anything. This is a position check. It is readable, it looks like the rule, and it is not enough on its own. It is the decoy. The condition that actually matters is timing: ShardSeat.Resolve shows both together: Put a shard on a perfect choke at the wrong moment and it seats without complaint, contributes nothing, and the march walks over it. A perfect face on a wrong spine, which is the theme of the

Documented artifact:
bool flag = Tolerances.SeatsAtChoke(pos, out var index);
		ChokeIndex = index;
		Bites = flag && Tolerances.EngagesCleanly(index, phase);

**Expected:** shows both together: Put a shard on a perfect choke at the wrong moment and it seats without complaint, contributes nothing, and the march walks over it.

### analysis: Where the managed code stops

PhaseBucket forwards to WearLattice.AdmitBucket, and that is where the DLL runs out. No algorithm. It reads a file, hands the bytes to something called AshVault, and returns the answer. ClassDB.Instantiate is how Godot builds a class the C# side has no binding for, which means AshVault comes from a GDExtension. That is native code, and it explains the .so we spotted while unpacking. This is the point of the challenge. The managed half gives you the rule and no answers. Reading C# gets you this f

Documented artifact:
public static class WearLattice
{
	public const string RubbingPath = "res://rubbings/ashvault.dat";

	private static GodotObject _vault;

	private static byte[] _rubbing;

	public static uint AdmitBucket(int choke)
	{
		if (_vault == null)
		{
			_vault = ClassDB.Instantiate("AshVault").AsGodotObject();
		}
		if (_rubbing == null)
		{
			_rubbing = LoadRubbing();
		}
		byte[] array = new byte[_rubbing.Length];
		Array.Copy(_rubbing, array, _rubbing.Length);
		Variant result = _vault.Call("admit_bucket", array, choke);
		return (uint)(int)result;
	}

**Expected:** returns the answer.

### analysis: 1. Confirm the native target

Stripped, so Ghidra will not name anything for us. What survives is more useful than symbols: One exported function. That is the GDExtension entry point, and the config file shipped beside it says so: GDExtension registers its classes by name at runtime, so the registration strings survive stripping: That is the way in. The method name is a string literal, and the function pointer that implements it is registered next to that string.

```bash
unzip -j SaltCrown.apk 'lib/arm64-v8a/libashvault.android.template_release.arm64.so' -d .
file libashvault.android.template_release.arm64.so
ELF 64-bit LSB shared object, ARM aarch64, version 1 (SYSV), dynamically linked, stripped
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `mobile/Salt Crown/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/mobile/Salt%20Crown/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

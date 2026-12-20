# Artifact Of Dangerous Sighting

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-766C7013E87159DA`
> Repository: jon-brandy/hackthebox
> Original path: Categories/Forensics/Artifact Of Dangerous Sighting/README.md
> Source: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Forensics/Artifact%20Of%20Dangerous%20Sighting/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Pandora has been using her computer to uncover the secrets of the elusive relic. She has been relentlessly scouring through all the reports of its sightings. However, upon returning from a quick coffee break, her heart races as she notices the Windows Event Viewer tab open on the Security log. This is so strange! Immediately taking control of the situation she pulls out the network cable, takes a snapshot of her machine and shuts it down. She is determined to uncover who could be trying to sabotage her research, and the only way to do that is by diving deep down and following all traces ...

## Concept

Pandora has been using her computer to uncover the secrets of the elusive relic. She has been relentlessly scouring through all the reports of its sightings. However, upon returning from a quick coffee break, her heart races as she notices the Windows Event Viewer tab open on the Security log. This is so strange! Immediately taking control of the situation she pulls out the network cable, takes a snapshot of her machine and shuts it down. She is determined to uncover who could be trying to sabotage her research, and the only way to do that is by diving deep down and following all traces ...

## Objective

Reproduce the documented solution for Artifact Of Dangerous Sighting and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- STEPS:
- STEPS: (command 2)
- STEPS: (command 3)
- FLAG

## Tools

file, cyberchef

## Phases

### analysis: STEPS:

1. Given a .vhdx file, let's open it using FTK IMAGER. 2. Actually i already opened all the sub-dir and our objective is at this path -> /root/C/Users/Pandora/Roaming/Windows/PSReadline. 3. We found the ConsoleHost_history.txt file. 4. Let's grab the .ps1 file. Using windows powershell Go to our mounted disk (Drive D). Then go to C directory. Next use this path to grab the content -> "D:\C\Windows\Tasks\ActiveSyncProvider.dll:hidden.ps1". 5. Looks like the powershell command is encoded in base64

Documented artifact:
powerShell.exe -WindowStyle hiddeN -ExecuTionPolicy ByPasS -enc JAB7AFsAfgBAAH0AIAA9ACAAJAAoACkAOwAgACQAewAhACEAQAAhACEAXQB9ACAAPQAgACsAKwAkAHsAWwB+AEAAfQA7ACAAJAB7AFsAWwAhAH0AIAA9ACAALQAtACQAewBbAH4AQAB9ACAAKwAgACQAewAhACEAQAAhACEAXQB9ACAAKwAgACQAewAhACEAQAAhACEAXQB9ADsAIAAkAHsAfgB+AH4AXQB9ACAAPQAgACQAewBbAFsAIQB9ACAAKwAgACQAewAhACEAQAAhACEAXQB9ADsAIAAkAHsAWwAhACEAWwAhAH0AIAA9ACAAJAB7AFsAWwAhAH0AIAArACAAJAB7AFsAWwAhAH0AOwAgACQAewAoAH4AKAAhAH0AIAA9ACAAJAB7AH4AfgB+AF0AfQAgACsAIAAkAHsAWwBbACEAfQA7ACAAJAB7ACEAfgAhACkAKQB9ACAAPQAgACQAewBbACEAIQBbACEAfQAgACsAIAAkAHsAWwBbACEAfQA7ACAAJAB7ACgAKAAhAH0AIAA9ACAAJAB7ACEAIQBAACEAIQBdAH0AIAArACAAJAB7AFsAIQAhAFsAIQB9ACAAKwAgACQAewBbAFsAIQB9ADsAIAAkAHsAPQAhACEAQAAhACEAfQAgAKAAPQAgACQAewB+AH4AfgBdAH0AIAAtACAAJAB7ACEAIQBAACEAIQBdAH0AIAArACAAJAB7ACEAfgAhACkAKQB9ADsAIAAkAHsAIQA9AH0AIAA9ACAAoAAkAHsAKAAoACEAfQAgAC0AIAAkAHsAfgB+AH4AXQB9ACAAKwAgACQAewAhAH4AIQApACkAfQAgAC0AIAAkAHsAIQAhAEAAIQAhAF0AfQA7ACAAJAB7AD0AQAAhAH4AIQB9ACAAPQAgACIAI

**Expected:** [Char]35 + [Char]35 + [Char]35 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32
 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char
]46 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]43 + [Char]32 + [Char]32 + [Char]46 + [Char]10 + [C
har]35 + [Char]35 + [Char]35 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]58 +
 [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]46 + [Char]32 + [Char]58 + [Char]46 + [Char]3
2 + [Char]46 + [Char]95 + [Char]95 + [Char]95 + [Char]45 + [Char]45 + [Char]45 + [Char]45 + [Char]45 + [Char]45 + [Char]45 + [Char

### analysis: STEPS: (command 2)

1. Given a .vhdx file, let's open it using FTK IMAGER. 2. Actually i already opened all the sub-dir and our objective is at this path -> /root/C/Users/Pandora/Roaming/Windows/PSReadline. 3. We found the ConsoleHost_history.txt file. 4. Let's grab the .ps1 file. Using windows powershell Go to our mounted disk (Drive D). Then go to C directory. Next use this path to grab the content -> "D:\C\Windows\Tasks\ActiveSyncProvider.dll:hidden.ps1". 5. Looks like the powershell command is encoded in base64

Documented artifact:
${[~@} = $(); ${!!@!!]} = ++${[~@}; ${[[!} = --${[~@} + ${!!@!!]} + ${!!@!!]}; ${~~~]} = ${[[!} + ${!!@!!]}; ${[!![!} = ${[[!} + ${[[!}; ${(~(!} = ${~~~]} + ${[[!}; ${!~!))} = ${[!![!} + ${[[!}; ${((!} = ${!!@!!]} + ${[!![!} + ${[[!}; ${=!!@!!}  = ${~~~]} - ${!!@!!]} + ${!~!))}; ${!=} =  ${((!} - ${~~~]} + ${!~!))} - ${!!@!!]}; ${=@!~!} = "".("$(@{})"[14]+"$(@{})"[16]+"$(@{})"[21]+"$(@{})"[27]+"$?"[1]+"$(@{})"[3]); ${=@!~!} = "$(@{})"[14]+"$?"[3]+"${=@!~!}"[27]; ${@!=} = "["+"$(@{})"[7]+"$(@{})"[22]+"$(@{})"[20]+"$?"[1]+"]";
"${@!=}${~~~]}${(~(!} + ${@!=}${~~~]}${(~(!} + ${@!=}${~~~]}${(~(!} + ${@!=}${~~~]}${[[!} + ${@!=}${[!![!}${!~!))} + ${@!=}${~~~]}${[[!} + ${@!=}${~~~]}${[[!} + ${@!=}${~~~]}${[[!} + ${@!=}${~~~]}${[[!} + ${@!=}${~~~]}${[[!} + ${@!=}${[!![!}${!~!))} + ${@!=}${~~~]}${[[!} + ${@!=}${~~~]}${[[!} + ${@!=}${~~~]}${[[!} + ${@!=}${~~~]}${[[!} + ${@!=}${~~~]}${[[!} + ${@!=}${~~~]}${[[!} + ${@!=}${~~~]}${[[!} + ${@!=}${[!![!}${!~!))} + ${@!=}${~~~]}${

**Expected:** [Char]35 + [Char]35 + [Char]35 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32
 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char
]46 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]43 + [Char]32 + [Char]32 + [Char]46 + [Char]10 + [C
har]35 + [Char]35 + [Char]35 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]58 +
 [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]46 + [Char]32 + [Char]58 + [Char]46 + [Char]3
2 + [Char]46 + [Char]95 + [Char]95 + [Char]95 + [Char]45 + [Char]45 + [Char]45 + [Char]45 + [Char]45 + [Char]45 + [Char]45 + [Char

### analysis: STEPS: (command 3)

1. Given a .vhdx file, let's open it using FTK IMAGER. 2. Actually i already opened all the sub-dir and our objective is at this path -> /root/C/Users/Pandora/Roaming/Windows/PSReadline. 3. We found the ConsoleHost_history.txt file. 4. Let's grab the .ps1 file. Using windows powershell Go to our mounted disk (Drive D). Then go to C directory. Next use this path to grab the content -> "D:\C\Windows\Tasks\ActiveSyncProvider.dll:hidden.ps1". 5. Looks like the powershell command is encoded in base64

Documented artifact:
$result = [Char]35 + [Char]35 + [Char]35 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]43 + [Char]32 + [Char]32 + [Char]46 + [Char]10 + [Char]35 + [Char]35 + [Char]35 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]58 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]46 + [Char]32 + [Char]58 + [Char]46 + [Char]32 + [Char]46 + [Char]95 + [Char]95 + [Char]95 + [Char]45 + [Char]45 + [Char]45 + [Char]45 + [Char]45 +

**Expected:** [Char]35 + [Char]35 + [Char]35 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32
 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char
]46 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]43 + [Char]32 + [Char]32 + [Char]46 + [Char]10 + [C
har]35 + [Char]35 + [Char]35 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]58 +
 [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]32 + [Char]32 + [Char]32 + [Char]32 + [Char]46 + [Char]46 + [Char]32 + [Char]58 + [Char]46 + [Char]3
2 + [Char]46 + [Char]95 + [Char]95 + [Char]95 + [Char]45 + [Char]45 + [Char]45 + [Char]45 + [Char]45 + [Char]45 + [Char]45 + [Char

### flag_recovery: FLAG

Perform the documented FLAG step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `jon-brandy/hackthebox`
- Path: `Categories/Forensics/Artifact Of Dangerous Sighting/README.md`
- Commit: `cb653705b9b2151d2446632c9c22f19e97d2ae29`
- URL: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Forensics/Artifact%20Of%20Dangerous%20Sighting/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

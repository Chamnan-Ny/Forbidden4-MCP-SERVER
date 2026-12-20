# CA CTF 2022: Reflective DLL injection detection - Reflection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-355EB7B8618C8374`
> Repository: url/www-hackthebox-com-3e48a8828a
> Original path: https://www.hackthebox.com/blog/reflection-ca-ctf-2022-forensics-writeup
> Source: https://www.hackthebox.com/blog/reflection-ca-ctf-2022-forensics-writeup
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Reflection Ca CTF 2022 Forensics Writeup.html
**Difficulty:** 

## Description

You and Miyuki have succeeded in dis-empowering Draeger's army in every possible way. Stopped their fuel-supply plan, arrested their ransomware gang, prevented massive phishing campaigns, and understood their tactics and techniques in depth. Now it is the time for the final blow. The final preparations are completed. Everyone is in their stations waiting for the signal. This mission can only be successful if you use the element of surprise. Thus, the signal must remain a secret until the end of the operation. During some last-minute checks, you notice some weird behavior in Miyuki's PC. You must find out if someone managed to gain access to her PC before it's too late. If so, the signal must change. Time is limited, and there is no room for errors.

## Concept

You and Miyuki have succeeded in dis-empowering Draeger's army in every possible way. Stopped their fuel-supply plan, arrested their ransomware gang, prevented massive phishing campaigns, and understood their tactics and techniques in depth. Now it is the time for the final blow. The final preparations are completed. Everyone is in their stations waiting for the signal. This mission can only be successful if you use the element of surprise. Thus, the signal must remain a secret until the end of the operation. During some last-minute checks, you notice some weird behavior in Miyuki's PC. You must find out if someone managed to gain access to her PC before it's too late. If so, the signal must change. Time is limited, and there is no room for errors.

## Objective

Reproduce the documented solution for CA CTF 2022: Reflective DLL injection detection - Reflection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Now that we know the DLL's address in the notepad process, we can try to dump it using the dlldump plugin. This plugin extracts a DLL from a process, given a specific process ID an
- bash
- python2 volatility/vol.py -f memory.raw --profile=Win7SP1x86_23418 dlldump -p 3244 -b 0xb0000 -D dumps
- Volatility cannot validate the DLL's header and it stops the procedure.
- To bypass this anti-forensics technique, we need to edit volatility's source code to skip the header check.
- By commenting out this line, we can make the plugin work.
- python
- def get_nt_header(self):

## Tools

python, file, binwalk, foremost, volatility, ghidra

## Phases

### analysis: Volatility Profile

For this challenge, we are given a memory dump. Usually, when dealing with a memory forensics challenge, our tool of choice is volatility. Firstly, we need to determine the proper profile for volatility to analyse the sample. The command imageinfo can identify the OS, architecture, and more. The profile is: Win7SP1x86_23418.

```bash
python2 volatility/vol.py -f memory.raw imageinfo
```

### enumeration: Enumeration

A good first step is to enumerate the running processes when analysing a memory dump. The command pstree can print the process list as a tree. From the command's output, we can notice that the interesting processes here are: Powershell.exe notepad.exe Since PowerShell is running, we can try to see if we can retrieve the command history by using the consoles plugin. This plugin extracts the command history by scanning for the _CONSOLE_INFORMATION structure. The attacker executed the script named

```bash
python2 volatility/vol.py -f memory.raw --profile=Win7SP1x86_23418 pstree
```

**Expected:** output, we can notice that the interesting processes here are: Powershell.

### enumeration: Enumeration (command 2)

A good first step is to enumerate the running processes when analysing a memory dump. The command pstree can print the process list as a tree. From the command's output, we can notice that the interesting processes here are: Powershell.exe notepad.exe Since PowerShell is running, we can try to see if we can retrieve the command history by using the consoles plugin. This plugin extracts the command history by scanning for the _CONSOLE_INFORMATION structure. The attacker executed the script named

```bash
python2 volatility/vol.py -f memory.raw --profile=Win7SP1x86_23418 consoles
```

**Expected:** output, we can notice that the interesting processes here are: Powershell.

### enumeration: Enumeration (command 3)

A good first step is to enumerate the running processes when analysing a memory dump. The command pstree can print the process list as a tree. From the command's output, we can notice that the interesting processes here are: Powershell.exe notepad.exe Since PowerShell is running, we can try to see if we can retrieve the command history by using the consoles plugin. This plugin extracts the command history by scanning for the _CONSOLE_INFORMATION structure. The attacker executed the script named

```bash
python2 volatility/vol.py -f memory.raw --profile=Win7SP1x86_23418 filescan |grep "update.ps1"
```

**Expected:** output, we can notice that the interesting processes here are: Powershell.

### analysis: Find the weakest link ⛓️

Reading the list mentioned above, we understand that enumerating the loaded DLLs in notepad, using the dlllist plugin, will not work. The reason is that the plugin enumerates DLLs by walking the load order list. The weakest link here is step 5. The memory permissions must be RWX for the DLL to be executed. Malfind plugin works exactly this way. It searches for hidden and/or injected code in processes. Examining the output, we can see that this memory section has only null bytes with a couple of

```bash
python2 volatility/vol.py -f memory.raw --profile=Win7SP1x86_23418 malfind -p 3244
```

**Expected:** output, we can see that this memory section has only null bytes with a couple of exceptions.

### analysis: Find the weakest link ⛓️ (command 2)

Reading the list mentioned above, we understand that enumerating the loaded DLLs in notepad, using the dlllist plugin, will not work. The reason is that the plugin enumerates DLLs by walking the load order list. The weakest link here is step 5. The memory permissions must be RWX for the DLL to be executed. Malfind plugin works exactly this way. It searches for hidden and/or injected code in processes. Examining the output, we can see that this memory section has only null bytes with a couple of

```bash
python2 volatility/vol.py -f memory.raw --profile=Win7SP1x86_23418 volshell -p 3244
```

**Expected:** output, we can see that this memory section has only null bytes with a couple of exceptions.

### exploitation: Bypass Anti-Forensics Techniques

Now that we know the DLL's address in the notepad process, we can try to dump it using the dlldump plugin. This plugin extracts a DLL from a process, given a specific process ID and offset. Volatility cannot validate the DLL's header and it stops the procedure. To bypass this anti-forensics technique, we need to edit volatility's source code to skip the header check. By commenting out this line, we can make the plugin work. We can create a valid file by replacing the first two bytes with a valid

```bash
python2 volatility/vol.py -f memory.raw --profile=Win7SP1x86_23418 dlldump -p 3244 -b 0xb0000 -D dumps
```

### exploitation: Bypass Anti-Forensics Techniques (command 2)

Now that we know the DLL's address in the notepad process, we can try to dump it using the dlldump plugin. This plugin extracts a DLL from a process, given a specific process ID and offset. Volatility cannot validate the DLL's header and it stops the procedure. To bypass this anti-forensics technique, we need to edit volatility's source code to skip the header check. By commenting out this line, we can make the plugin work. We can create a valid file by replacing the first two bytes with a valid

```python
def get_nt_header(self):
        """Get the NT header"""

        if self.e_magic != 0x5a4d:
            raise ValueError('e_magic {0:04X} is not a valid DOS signature.'.format(self.e_magic))
```

### analysis: Reverse-Engineering

As described by the Invoke-ReflectivePEInjection script's documentation, the injected DLL must have this function: void VoidFunc(). This is the function that will be called after the DLL is loaded. By opening the DLL in ghidra we can easily see some exported functions, and finally, the wanted one. And as we can see, there is another function being called, with this array as a parameter. By decrypting the hex array, we get the flag. 🏴

```c
(*_DAT_000b2000)(&local_7c,0);
```

## Source

- Repository: `url/www-hackthebox-com-3e48a8828a`
- Path: `https://www.hackthebox.com/blog/reflection-ca-ctf-2022-forensics-writeup`
- Commit: ``
- URL: https://www.hackthebox.com/blog/reflection-ca-ctf-2022-forensics-writeup

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

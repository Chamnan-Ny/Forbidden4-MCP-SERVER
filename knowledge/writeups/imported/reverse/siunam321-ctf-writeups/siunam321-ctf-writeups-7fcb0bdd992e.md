# Gacha Simulator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1FCB2CDDE97CE9FE`
> Repository: siunam321/CTF-Writeups
> Original path: HKCERT-CTF-2023/reverse/Gacha-Simulator/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2023/reverse/Gacha-Simulator/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** HKCERT CTF 2023
**Difficulty:** 

## Description

82 solves / 250 points Author: ozetta Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

82 solves / 250 points Author: ozetta Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Gacha Simulator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What Is This PowerPoint File?
- Remove VBA Project Password
- Remove VBA Project Password (command 2)
- Remove VBA Project Password (command 3)

## Tools

file

## Phases

### analysis: What Is This PowerPoint File?

In this challenge, we can download a file: After researching, PPTM file is a Microsoft PowerPoint macro-enabled presentation file. With that said, let's open it up on a Windows machine: In this PowerPoint file, we have to enable Macro and view in "Slide Show" to play the gacha simulator: Upon viewing, a new window appeared. Initially, we have 10 Gacha Tickets. Let's draw 1 by clicking the "Draw a Card" button: Hmm... I got a 1 Star card. We can also see the gacha probability by clicking the "Gac

```bash
┌[siunam♥Mercury]-(~/ctf/HKCERT-CTF-2023/reverse/Gacha-Simulator)-[2023.11.13|14:37:30(HKT)]
└> file gacha-simulator_f18a9511d47a6f789577536c3781ea3d.zip
gacha-simulator_f18a9511d47a6f789577536c3781ea3d.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
┌[siunam♥Mercury]-(~/ctf/HKCERT-CTF-2023/reverse/Gacha-Simulator)-[2023.11.13|14:37:33(HKT)]
└> unzip gacha-simulator_f18a9511d47a6f789577536c3781ea3d.zip
Archive:  gacha-simulator_f18a9511d47a6f789577536c3781ea3d.zip
  inflating: Gacha_Simulator.pptm
┌[siunam♥Mercury]-(~/ctf/HKCERT-CTF-2023/reverse/Gacha-Simulator)-[2023.11.13|14:37:36(HKT)]
└> file Gacha_Simulator.pptm
Gacha_Simulator.pptm: Microsoft PowerPoint 2007+
```

**Expected:** Show" to play the gacha simulator: Upon viewing, a new window appeared.

### analysis: Remove VBA Project Password

Eventually, I found this StackOverflow post that talking about cracking the password on an Excel VBA Project. Therefore, to remove the password on the VBA project, we need to: Open the file(s) that contain your locked VBA Projects (Gacha_Simulator.pptm): Create a new file with the same extension as the above (.pptm) and store the following VBA code in Module1: Create a new PowerPoint file: Save as .pptm extension: Insert Module1 in VBA project: Note: If you didn't see the "Developer" tab, you ca

Documented artifact:
Option Explicit

Private Const PAGE_EXECUTE_READWRITE = &H40

Private Declare PtrSafe Sub MoveMemory Lib "kernel32" Alias "RtlMoveMemory" _
(Destination As LongPtr, Source As LongPtr, ByVal Length As LongPtr)

Private Declare PtrSafe Function VirtualProtect Lib "kernel32" (lpAddress As LongPtr, _
ByVal dwSize As LongPtr, ByVal flNewProtect As LongPtr, lpflOldProtect As LongPtr) As LongPtr

Private Declare PtrSafe Function GetModuleHandleA Lib "kernel32" (ByVal lpModuleName As String) As LongPtr

Private Declare PtrSafe Function GetProcAddress Lib "kernel32" (ByVal hModule As LongPtr, _
ByVal lpProcName As String) As LongPtr

Private Declare PtrSafe Function DialogBoxParam Lib "user32" Alias "DialogBoxParamA" (ByVal hInstance As LongPtr, _
ByVal pTemplateName As LongPtr, ByVal hWndParent As LongPtr, _
ByVal lpDialogFunc As LongPtr, ByVal dwInitParam As LongPtr) As Integer

Dim HookBytes(0 To 11) As Byte
Dim OriginBytes(0 To 11) As Byte
Dim pFunc As LongPtr
Dim Fla

**Expected:** show-the-developer-tab-e1192344-5e56-4d45-931b-e5fd9bea2d45 to enable it.

### analysis: Remove VBA Project Password (command 2)

Eventually, I found this StackOverflow post that talking about cracking the password on an Excel VBA Project. Therefore, to remove the password on the VBA project, we need to: Open the file(s) that contain your locked VBA Projects (Gacha_Simulator.pptm): Create a new file with the same extension as the above (.pptm) and store the following VBA code in Module1: Create a new PowerPoint file: Save as .pptm extension: Insert Module1 in VBA project: Note: If you didn't see the "Developer" tab, you ca

Documented artifact:
Sub unprotected()
    If Hook Then
        MsgBox "VBA Project is unprotected!", vbInformation, "*****"
    End If
End Sub

**Expected:** show-the-developer-tab-e1192344-5e56-4d45-931b-e5fd9bea2d45 to enable it.

### analysis: Remove VBA Project Password (command 3)

Eventually, I found this StackOverflow post that talking about cracking the password on an Excel VBA Project. Therefore, to remove the password on the VBA project, we need to: Open the file(s) that contain your locked VBA Projects (Gacha_Simulator.pptm): Create a new file with the same extension as the above (.pptm) and store the following VBA code in Module1: Create a new PowerPoint file: Save as .pptm extension: Insert Module1 in VBA project: Note: If you didn't see the "Developer" tab, you ca

Documented artifact:
Sub OnSlideShowPageChange()
    Module2.Init
End Sub

Private Sub CommandButton1_Click()
    Module2.Init
End Sub

**Expected:** show-the-developer-tab-e1192344-5e56-4d45-931b-e5fd9bea2d45 to enable it.

### exploitation: Decrypt the URL

Hmm... Wait a minute... Why CardURL is decrypted?? Let's look at the Module1 code: As you can see, the Decrypt function is using base64 and AES (Advanced Encryption Standard) CBC (Cipher Block Chaining) mode to decode and decrypt the cipher text. In the above Decrypt function, we can see that the IV (Initialization Vector) is actually hard-coded (ILikeHardcodedIV). In order to decrypt the CardURL, we can use the hard-coded IV value to decrypt the cipher text. Or, if you wanna go with an easier r

**Expected:** [...]
Function B64Decode(b64Str)
    On Error Resume Next
    Set b64Dec = CreateObject("System.Security.Cryptography.FromBase64Transform")
    Set utf8 = CreateObject("System.Text.UTF8Encoding")
    bytes = utf8.GetBytes_4(b64Str)
    B64Decode = b64Dec.TransformFinalBlock((bytes), 0, LenB(bytes))
End Function
[...]
Function Decrypt(ciphertext, aesKey)
    On Error Resume Next
    Set aes = CreateObject("System.Security.Cryptography.RijndaelManaged")
    Set utf8 = CreateObject("System.Text.UTF8Encoding")
    aesKeyBytes = B64Decode(aesKey)
    ivBytes = utf8.GetBytes_4("ILikeHardcodedIV")
    cipherBytes = B64Decode(ciphertext)
    Set aesDec = aes.CreateDecryptor_2((aesKeyBytes), (ivBytes))
    plainBytes = aesDec.TransformFinalBlock((cipherBytes), 0, LenB(cipherBytes))
    Decrypt = utf8.GetString((plainBytes))
End Function
...
Sub Init()
    [...]
        ReDim Preserve CardURL(i)
        CardURL(i) = Module1.Decrypt(Row(3), Row(2))
        
        MsgBox CardURL(i)
    Next
    'UserForm1.Show
End Sub

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HKCERT-CTF-2023/reverse/Gacha-Simulator/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HKCERT-CTF-2023/reverse/Gacha-Simulator/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

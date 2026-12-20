# defcon invitation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8CE51B73E6355FAC`
> Repository: project-sekai-ctf/sekaictf-2023
> Original path: forensics/defcon-invitation/solution/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/forensics/defcon-invitation/solution/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** Sekaictf 2023
**Difficulty:** 

## Description

While we didn't make it to Defcon finals, the results were pretty satisfying as a first-year merger team. I then thought of making this beginner friendly challenge as a tribute to that, also responding to the meme post event :)

## Concept

The challenge is very straightforward. Follow the instructions, and do some APT analysis. Nothing guessy at all. We are provided with an attachment DEFCON Finals Invitation.eml, a typical email file. Let's just safely open it in Outlook and see what it looks like: Checking plain text and the image, there seems to be a few intersting things and we can check them. There's no steg or weird cipher thing. The social medias point to https://twitter.com/ProjectSekaiCTF, https://linkedin.com/company/project-sekai-ctf, and https://sekai.team, which are just our self-promotions. Official DEF CON website points to https://defcon.org/ which is again valid. The only suspicious thing remains to be the dc3

## Objective

Reproduce the documented solution for defcon invitation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- VBS Analysis
- VBS Analysis (command 2)
- VBS Analysis (command 3)

## Tools

curl, file, cyberchef

## Phases

### analysis: VBS Analysis

Now let's download this vbs file in VM and analyze it. You could dynamically analyze the malware sample with tools such as ANY.RUN. But since it's meant to be a beginner challenge, directly analyzing the code is easy enough. First of all, if you directly run the vbs, it pops up a lot of windows warning you get hacked and ask you for bitcoin transfer. This is just a distraction. After popping up the bitcoin window, shortly it pops up another window on event completion. If we use some network inte

Documented artifact:
Function OwOwO(h)
  Dim a : a = Split(h)
  Dim i
  For i = 0 To UBound(a)
      a(i) = Chr("&H" & a(i))
  Next
  OwOwO = Join(a, "")
End Function

**Expected:** shows you your personal data is "leaked" (it is actually reading your registry and printing on screen its MD5 value) and asks for BTC transfer.

### analysis: VBS Analysis (command 2)

Now let's download this vbs file in VM and analyze it. You could dynamically analyze the malware sample with tools such as ANY.RUN. But since it's meant to be a beginner challenge, directly analyzing the code is easy enough. First of all, if you directly run the vbs, it pops up a lot of windows warning you get hacked and ask you for bitcoin transfer. This is just a distraction. After popping up the bitcoin window, shortly it pops up another window on event completion. If we use some network inte

Documented artifact:
Function Nautilus(ByVal sBase64EncodedText, ByVal fIsUtf16LE)
    Dim sTextEncoding
    if fIsUtf16LE Then sTextEncoding = "utf-16le" Else sTextEncoding = "utf-8"
    With CreateObject("Msxml2.DOMDocument").CreateElement("aux")
        .DataType = "bin.base64"
        .Text = sBase64EncodedText
        Nautilus = BUtil(.NodeTypedValue, sTextEncoding)
    End With
End Function

**Expected:** shows you your personal data is "leaked" (it is actually reading your registry and printing on screen its MD5 value) and asks for BTC transfer.

### analysis: VBS Analysis (command 3)

Now let's download this vbs file in VM and analyze it. You could dynamically analyze the malware sample with tools such as ANY.RUN. But since it's meant to be a beginner challenge, directly analyzing the code is easy enough. First of all, if you directly run the vbs, it pops up a lot of windows warning you get hacked and ask you for bitcoin transfer. This is just a distraction. After popping up the bitcoin window, shortly it pops up another window on event completion. If we use some network inte

Documented artifact:
function BUtil(ByVal byteArray, ByVal sTextEncoding)
    If LCase(sTextEncoding) = "utf-16le" then
        BUtil = CStr(byteArray)
    Else
        With CreateObject("ADODB.Stream")
            .Type = 1
            .Open
            .Write byteArray
            .Position = 0
            .Type = 2
            .CharSet = sTextEncoding
            BUtil = .ReadText
            .Close
        End With
    End If
end function

**Expected:** shows you your personal data is "leaked" (it is actually reading your registry and printing on screen its MD5 value) and asks for BTC transfer.

## Source

- Repository: `project-sekai-ctf/sekaictf-2023`
- Path: `forensics/defcon-invitation/solution/README.md`
- Commit: `4dc0f1fb2836c64b3a502e2538ba32530996b8c9`
- URL: https://github.com/project-sekai-ctf/sekaictf-2023/blob/4dc0f1fb2836c64b3a502e2538ba32530996b8c9/forensics/defcon-invitation/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

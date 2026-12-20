# guess again

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F9C5D6C0E751EBA6`
> Repository: TJCSec/tjctf-2025-challenges
> Original path: rev/guess-again/solve.md
> Source: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/rev/guess-again/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Tjctf 2025 Challenges
**Difficulty:** 

## Description

We can see that the code checks for the correct wrapper: *<REDACTED_FLAG>

## Concept

We can see that the code checks for the correct wrapper: *<REDACTED_FLAG>

## Objective

Reproduce the documented solution for guess again and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
olevba chall.xlsm
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Sub CheckFlag()
    Dim guess As String
    guess = ActiveSheet.Shapes("TextBox 1").TextFrame2.TextRange.Text

    If Len(guess)  "<REDACTED_FLAG>" Then
        MsgBox "Flag must start with <REDACTED_FLAG>"
        Exit Sub
    End If

    Dim inner As String
    inner = Mid(guess, 7, Len(guess) - 7)

    Dim expectedCodes As Variant
    expectedCodes = Array(98, 117, 116, 95, 99, 52, 110, 95, 49, 116, 95, 114, 117, 110, 95, 100, 48, 48, 109)
    Dim i As Long
    If Len(inner) <> (UBound(expectedCodes) - LBound(expectedCodes) + 1) Then
        MsgBox "Incorrect"
        Exit Sub
    End If
    For i = 1 To Len(inner)
        If Asc(Mid(inner, i, 1)) <> expectedCodes(i - 1) Then
            MsgBox "Incorrect"
            Exit Sub
        End If
    Next i

    MsgBox "Flag correct!"
End Sub

## Source

- Repository: `TJCSec/tjctf-2025-challenges`
- Path: `rev/guess-again/solve.md`
- Commit: `1dac2f95c76973c01d6931753334cbc63e2aeaef`
- URL: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/rev/guess-again/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

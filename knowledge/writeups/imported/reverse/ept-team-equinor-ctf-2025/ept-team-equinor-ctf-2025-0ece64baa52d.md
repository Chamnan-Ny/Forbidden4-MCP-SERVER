# BaneNOR

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4A742AF016F9D2C`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/reversing/FlagChecker/BaneNOR/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/reversing/FlagChecker/BaneNOR/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

In the main function we see the following code snippet: We can clean it up by replacing variable names to make it more readable: The program flow is: 1. Takes user input 2. Encodes the input using the encode function 3. Compares the encoded output with a hardcoded ENC_FLAG value 4. Prints "CORRECT!" if they match

## Concept

In the main function we see the following code snippet: We can clean it up by replacing variable names to make it more readable: The program flow is: 1. Takes user input 2. Encodes the input using the encode function 3. Compares the encoded output with a hardcoded ENC_FLAG value 4. Prints "CORRECT!" if they match

## Objective

Reproduce the documented solution for BaneNOR and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Main Function Analysis
- Main Function Analysis (command 2)
- Encode Function Analysis
- Encode Function Analysis (command 2)

## Tools

python, file, ghidra

## Phases

### analysis: Main Function Analysis

In the main function we see the following code snippet: We can clean it up by replacing variable names to make it more readable: The program flow is: 1. Takes user input 2. Encodes the input using the encode function 3. Compares the encoded output with a hardcoded ENC_FLAG value 4. Prints "CORRECT!" if they match

```c
printf("Please enter your flag:\n> ");
__isoc99_scanf("%[^\n]s",&local_28);
sVar2 = strlen((char *)&local_28);
encode(&local_28,local_48,sVar2 & 0xffffffff);
iVar1 = strcmp(local_48,ENC_FLAG);
if (iVar1 == 0) {
  puts("CORRECT!");
}
else {
  puts("WRONG!");
}
return 0;
```

**Expected:** we see the following code snippet: We can clean it up by replacing variable names to make it more readable: The program flow is: 1.

### analysis: Main Function Analysis (command 2)

In the main function we see the following code snippet: We can clean it up by replacing variable names to make it more readable: The program flow is: 1. Takes user input 2. Encodes the input using the encode function 3. Compares the encoded output with a hardcoded ENC_FLAG value 4. Prints "CORRECT!" if they match

```c
printf("Please enter your flag:\n> ");
__isoc99_scanf("%[^\n]s",&userInput);
userInput_len = strlen((char *)&userInput);
encode(&userInput, encodedOutput, userInput_len & 0xffffffff);
result = strcmp(encodedOutput, ENC_FLAG);
if (result == 0) {
  puts("CORRECT!");
}
else {
  puts("WRONG!");
}
return 0;
```

**Expected:** we see the following code snippet: We can clean it up by replacing variable names to make it more readable: The program flow is: 1.

### analysis: Encode Function Analysis

Looking into the encode function: After cleaning up and understanding the logic: Encoding Logic: Non-uppercase letters (anything not A-Z) are copied unchanged For uppercase letters (A-Z): Add the position index i to the character value Subtract 48 (0x30) Take modulo 26 to wrap around the alphabet Add 'A' to convert back to a character This is essentially a position-dependent Caesar cipher - each character is shifted by a different amount based on its position in the string.

```c
void encode(long param_1, long param_2, int param_3)
{
  int iVar1;
  undefined4 i;
  
  for (i = 0; i < param_3; i = i + 1) {
    if ((*(char *)(param_1 + i) < 'A') || ('Z' < *(char *)(param_1 + i))) {
      *(undefined1 *)(param_2 + i) = *(undefined1 *)(param_1 + i);
    }
    else {
      iVar1 = i + *(char *)(param_1 + i) + -0x30;
      *(char *)(param_2 + i) = (char)iVar1 + (char)(iVar1 / 0x1a) * -0x1a + 'A';
    }
  }
  return;
}
```

### analysis: Encode Function Analysis (command 2)

Looking into the encode function: After cleaning up and understanding the logic: Encoding Logic: Non-uppercase letters (anything not A-Z) are copied unchanged For uppercase letters (A-Z): Add the position index i to the character value Subtract 48 (0x30) Take modulo 26 to wrap around the alphabet Add 'A' to convert back to a character This is essentially a position-dependent Caesar cipher - each character is shifted by a different amount based on its position in the string.

```c
void encode(char *input, char *output, int length)
{
  for (int i = 0; i  'Z')) {
      // Non-uppercase letters remain unchanged
      output[i] = input[i];
    }
    else {
      // For uppercase letters A-Z
      int shifted = i + input[i] - 0x30;  // -0x30 is -48
      output[i] = (shifted % 26) + 'A';
    }
  }
}
```

### exploitation: Creating the Decoder

To reverse this encoding, we need to work backwards: Flag: <REDACTED_FLAG>

```python
def decode(encoded_text):
    decoded = []
    
    for position, char in enumerate(encoded_text):
        if not char.isupper():
            decoded.append(char)
            continue
        
        encoded_value = ord(char) - ord('A')  # Convert to 0-25 range
        
        for letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
            test_encoding = (position + ord(letter) - 48) % 26
            if test_encoding == encoded_value:
                decoded.append(letter)
                break
    return ''.join(decoded)

ENC_FLAG = "<REDACTED_FLAG>"
flag = decode(ENC_FLAG)
print(f"Flag: {flag}")
```

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/reversing/FlagChecker/BaneNOR/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/reversing/FlagChecker/BaneNOR/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

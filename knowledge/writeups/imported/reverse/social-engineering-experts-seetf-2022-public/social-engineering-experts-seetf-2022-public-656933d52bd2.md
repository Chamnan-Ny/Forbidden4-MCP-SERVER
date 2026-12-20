# BestSoftware - Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A5A7B9451C2AB8C9`
> Repository: Social-Engineering-Experts/SEETF-2022-Public
> Original path: reversing/bestsoftware/solve/solve.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/reversing/bestsoftware/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** SEETF 2022 Public
**Difficulty:** 

## Description

Opening the .exe with dotPeek, we can find a function is called Main. Inside the function, we can see that the flag is actually SEE{"License Key"}. Next, we take a look at this function called CheckLicenseKey. Inside the function, we can see that the license key is generated using name + 1_l0v3_CSh4rp + email followed by a SHA256 hashing function.

## Concept

Opening the .exe with dotPeek, we can find a function is called Main. Inside the function, we can see that the flag is actually SEE{"License Key"}. Next, we take a look at this function called CheckLicenseKey. Inside the function, we can see that the license key is generated using name + 1_l0v3_CSh4rp + email followed by a SHA256 hashing function.

## Objective

Reproduce the documented solution for BestSoftware - Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- JetBrains dotPeek
- JetBrains dotPeek (command 2)
- Solution

## Phases

### analysis: JetBrains dotPeek

Opening the .exe with dotPeek, we can find a function is called Main. Inside the function, we can see that the flag is actually SEE{"License Key"}. Next, we take a look at this function called CheckLicenseKey. Inside the function, we can see that the license key is generated using name + 1_l0v3_CSh4rp + email followed by a SHA256 hashing function.

Documented artifact:
string licenseKey = str2;
if (Program.CheckLicenseKey(name, email, licenseKey))
{
Console.WriteLine("> Activated BestSoftware license...");
Console.WriteLine("> The flag is SEE{" + str2 + "}...");
}

### analysis: JetBrains dotPeek (command 2)

Opening the .exe with dotPeek, we can find a function is called Main. Inside the function, we can see that the flag is actually SEE{"License Key"}. Next, we take a look at this function called CheckLicenseKey. Inside the function, we can see that the license key is generated using name + 1_l0v3_CSh4rp + email followed by a SHA256 hashing function.

Documented artifact:
public static bool CheckLicenseKey(string name, string email, string licenseKey)
{
    string shA256 = Program.CalculateSHA256(name + "1_l0v3_CSh4rp" + email);
    return licenseKey.Equals(shA256);
}

### exploitation: Solution

To solve this, we can simply either create a simple keygen, or use an online SHA256 generator. Since the name and email has been provided in the challenge description, we can just plug the values right in. We should get the output of 28F313A48C1282DF95E07BCEF466D19517587BCAB4F7A78532FA54AC6708444E. Simply run BestSoftware.exe and plug in the name as seetf, email as seetf@seetf.sg and the license key as 28F313A48C1282DF95E07BCEF466D19517587BCAB4F7A78532FA54AC6708444E. The program should give an o

Documented artifact:
public static void Main(string[] args)
{
    Console.WriteLine(CalculateSHA256("seetf1_l0v3_CSh4rpseetf@seetf.sg"));
    Console.ReadKey();
}

public static string CalculateSHA256(string inputString)
{
    using (SHA256 sha256 = SHA256.Create())
    {
        byte[] sha256Bytes = sha256.ComputeHash(Encoding.UTF8.GetBytes(inputString));

        StringBuilder builder = new StringBuilder();
        for (int currentIndex = 0; currentIndex < sha256Bytes.Length; currentIndex++)
        {
            builder.Append(sha256Bytes[currentIndex].ToString("X2"));
        }

        return builder.ToString();
    }
}

**Expected:** output of 28F313A48C1282DF95E07BCEF466D19517587BCAB4F7A78532FA54AC6708444E.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2022-Public`
- Path: `reversing/bestsoftware/solve/solve.md`
- Commit: `68714374f3d316a6cb89357e8149f85a89c2c78c`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2022-Public/blob/68714374f3d316a6cb89357e8149f85a89c2c78c/reversing/bestsoftware/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Babel (malware, 403 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7C8A3287B69CFB66`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_huntress_ct/misc_babel/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_huntress_ct/misc_babel/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2023 Huntress Ct
**Difficulty:** 

## Description

The file is c# code very obfuscated. It took a lot of time to get the code de-obfuscated using copy and paste. This challenge has two parts, de-obfuscate the initial code then de-obfuscate the resulting code. Here is the code after the first round of de-obfuscating. I installed Wine on my Kali VM and tried to run the file. The result was more errors. Used strings on the file and found the flag.

## Concept

The file is c# code very obfuscated. It took a lot of time to get the code de-obfuscated using copy and paste. This challenge has two parts, de-obfuscate the initial code then de-obfuscate the resulting code. Here is the code after the first round of de-obfuscating. I installed Wine on my Kali VM and tried to run the file. The result was more errors. Used strings on the file and found the flag.

## Objective

Reproduce the documented solution for Babel (malware, 403 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

strings, file, cyberchef

## Phases

### exploitation: Solution

The file is c# code very obfuscated. It took a lot of time to get the code de-obfuscated using copy and paste. This challenge has two parts, de-obfuscate the initial code then de-obfuscate the resulting code. Here is the code after the first round of de-obfuscating. I installed Wine on my Kali VM and tried to run the file. The result was more errors. Used strings on the file and found the flag.

```text
using System;
using System.Collections.Generic;
using System.Text;
using System.IO;
using System.Reflection;
using System.Linq;
namespace RAKSVwqLMTDsnB {
  class pcuMyzvAxeBhINN {
    private static string zcfZIEShfvKnnsZ(string t, string k) {
      string bnugMUJGJayaT = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
      string WgUWdaUGBFwgN = "";
      Dictionary  OrnBLfjI = new Dictionary  ();
      for (int i = 0; i = 'A' && t[i] = 'a' && t[i] <= 'z')) {
          WgUWdaUGBFwgN += OrnBLfjI[t[i]];
        } else {
          WgUWdaUGBFwgN += t[i];
        }
      }
      return WgUWdaUGBFwgN;
    }
    static void Main() {
      string pTIxJTjYJE = "looooong string of giberish here"
	  string YKyumnAOcgLjvK = "lQwSYRxgfBHqNucMsVonkpaTiteDhbXzLPyEWImKAdjZFCOvJGrU";
      Assembly smlpjtpFegEH = Assembly.Load(Convert.FromBase64String(zcfZIEShfvKnnsZ(pTIxJTjYJE, YKyumnAOcgLjvK)));
      MethodInfo nxLTRAWINyst = smlpjtpFegEH.EntryPoint;
      nxLTRAWINyst.Invoke(smlpjtpFegEH.CreateInstance(nxLTRAWINyst.Name), null);
    }
  }
}
```

### exploitation: Solution (command 2)

The file is c# code very obfuscated. It took a lot of time to get the code de-obfuscated using copy and paste. This challenge has two parts, de-obfuscate the initial code then de-obfuscate the resulting code. Here is the code after the first round of de-obfuscating. I installed Wine on my Kali VM and tried to run the file. The result was more errors. Used strings on the file and found the flag.

```text
using System;
using System.Collections.Generic;
using System.Text;
using System.IO;
using System.Reflection;
using System.Linq;
namespace RAKSVwqLMTDsnB {
  class Program {
    private static string Decode(string encodedText, string key) 
    {
      string alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
      string decodedText = "";
      Dictionary  charMap = new Dictionary  ();
      for (int i = 0; i = 'A' && encodedText[i] = 'a' && encodedText[i] <= 'z')) {
          decodedText += charMap[encodedText[i]];
        } else {
          decodedText += encodedText[i];
        }
      }
      return decodedText;
    }
    static void Main() 
    {
      string base64EncodedAssembly = "long string of gibberish here"
	  string decryptionKey = "lQwSYRxgfBHqNucMsVonkpaTiteDhbXzLPyEWImKAdjZFCOvJGrU";

      Console.WriteLine(Decode(base64EncodedAssembly, decryptionKey));
      
    }
  }
}
```

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_huntress_ct/misc_babel/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_huntress_ct/misc_babel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

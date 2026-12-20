# Google CTF 2025 - Fluffy (RE)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D21B92AD76BAF0DC`
> Repository: google/google-ctf
> Original path: 2025/quals/rev-fluffy/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/rev-fluffy/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** 2025
**Difficulty:** 

## Description

I don’t trust anyone anymore... I have written my own App to protect my secrets.* I also used my own encryption algorithm, because I believe security by obscurity truly works.* But, I didn’t have time to implement the decryption functionality yet.* My friend (who lives in Switzerland) told me to not bother myself with it as he was able to recover my secrets in less than 20 minutes...* How is this even possible? I’m sure he does not have hundreds of cores at home...*

## Concept

I don’t trust anyone anymore... I have written my own App to protect my secrets.* I also used my own encryption algorithm, because I believe security by obscurity truly works.* But, I didn’t have time to implement the decryption functionality yet.* My friend (who lives in Switzerland) told me to not bother myself with it as he was able to recover my secrets in less than 20 minutes...* How is this even possible? I’m sure he does not have hundreds of cores at home...*

## Objective

Reproduce the documented solution for Google CTF 2025 - Fluffy (RE) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Encryption Algorithm
- Encryption Algorithm (command 2)
- Encryption Algorithm (command 3)

## Tools

python, z3

## Phases

### exploitation: Solution

This is a flutter reverse engineering challenge. Players get an App (written in flutter) that can encrypt messages using a PIN and a random token. The decryption functionality is missing. The goal is to recover the 3 secrets which contain the flag. The actual encryption algorithm is rather simple. The hard parts are to locate where the algorithm is in the libapp.so and then optimize the bruteforce. Let’s start with the app: Now let’s see the secrets. We can click on any of them and then press th

**Expected:** fmMf7mIMbHcPoQmLGx1CO0XVGBmhjTaYhB0
5O6WRgCajs3QSTyohnu2hldds18mjkx
fgv99dOvazsvEESh7DPKbb3k0I3RW

### analysis: Encryption Algorithm

Let’s start first with the token generation (code is written in Dart): The result is converted into a custom Base62 string (just like Base64 but without the + and the /): Then we have the encryption algorithm which is also fairly simple: The interesting part is the use of the PIN. We have PIN rounds (i.e., the bigger the PIN, the more time it takes to encrypt). On each round we modify all bytes from the secret by adding bytes from the token to it. At the end, the elements of both the token and t

Documented artifact:
// Generates a random token based on the current timestamp (in seconds).
// This means we only have 86400 possible token per day.
//
// The token is computed as follows:
//    Base62(SHA1('gctf25_' + current_timestamp.seconds)[:8])
String generateToken() {
  final String timestamp = (DateTime.now().millisecondsSinceEpoch ~/ 1000).toString();
  final List seed = utf8.encode("gctf25_$timestamp");
  final crypto.Digest digest = crypto.sha1.convert(seed);

  // Encode the first 8 raw bytes of the digest using Base62.
  return Base62Encoder.encode(Uint8List.fromList(digest.bytes).sublist(0, 8));
}

**Expected:** The result is converted into a custom Base62 string (just like Base64 but without the + and the /): Then we have the encryption algorithm which is also fairly simple: The interesting part is the use of the PIN.

### analysis: Encryption Algorithm (command 2)

Let’s start first with the token generation (code is written in Dart): The result is converted into a custom Base62 string (just like Base64 but without the + and the /): Then we have the encryption algorithm which is also fairly simple: The interesting part is the use of the PIN. We have PIN rounds (i.e., the bigger the PIN, the more time it takes to encrypt). On each round we modify all bytes from the secret by adding bytes from the token to it. At the end, the elements of both the token and t

```dart
// A custom Base62 encoder.
class Base62Encoder {
  static const String _alphabet = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz';
  static const int _base = 62;

  // Encodes a list of bytes into a Base62 string.
  static String encode(Uint8List bytes) {
    if (bytes.isEmpty) {
      return "";
    }

    // Convert bytes to a BigInt.
    BigInt number = BigInt.from(0);
    for (int i = 0; i  BigInt.zero) {
      final remainder = number % BigInt.from(_base);
      sb.write(_alphabet[remainder.toInt()]);
      number = number ~/ BigInt.from(_base);
    }

    // The result is reversed, so we need to return the reversed string.
    return sb.toString().split('').reversed.join('');
  }
```

**Expected:** The result is converted into a custom Base62 string (just like Base64 but without the + and the /): Then we have the encryption algorithm which is also fairly simple: The interesting part is the use of the PIN.

### analysis: Encryption Algorithm (command 3)

Let’s start first with the token generation (code is written in Dart): The result is converted into a custom Base62 string (just like Base64 but without the + and the /): Then we have the encryption algorithm which is also fairly simple: The interesting part is the use of the PIN. We have PIN rounds (i.e., the bigger the PIN, the more time it takes to encrypt). On each round we modify all bytes from the secret by adding bytes from the token to it. At the end, the elements of both the token and t

```dart
// My custom encryption class for encrypting secrets.
class CustomEncrypt {
  final String token;
  final int pin;

  CustomEncrypt(this.token, this.pin);

  String encrypt(String secret) {
      List dynToken = Base62Encoder.decode(token);
      List encrSecret = secret.codeUnits.toList();

      for (int i = 0; i  nextEncrSecret = [];
        for (int j = 0; j  ror8(d, (pin ^ ((i & 3) + 1) % 8))).toList();
      }

      return Base62Encoder.encode(Uint8List.fromList(encrSecret));
    }
}
```

**Expected:** The result is converted into a custom Base62 string (just like Base64 but without the + and the /): Then we have the encryption algorithm which is also fairly simple: The interesting part is the use of the PIN.

### analysis: Cracking the Secrets

The goal of this challenge is to decrypt the secrets. However we do not have neither the PIN nor the token. If we look at generateToken() we can see that the random token is based on the current timestamp. If we knew the current timestamp, then we would find the exact token. However, we (almost) have this is we look at the timestamps of the secrets. The first secret was stored on 04/08/2023 13:37, so we can derive the token that was used for the encryption. We still do not know in which second t

```python
def find_all_token_patterns(token):
    """Finds all possible patterns that can be generated from a given token.

    Since the dynamic token repeats every 16 rounds, we need to collect all possible
    dynamic tokens that could be generated during encryption. Because the dynamic tokens
    depend on the actual PIN, we will have more than 16. 

    We also log the PIN (modulo 8) that was used to generate each pattern. You will see
    later in `crack()` function why we need this.
    """
    tok_patterns = {}

    for pin_mod in range(8):  # PIN used for bit rotations so max value can be 7.
        dyn_token = list(base62_decode(token.decode('utf8')))
    
        for i in range(16):  # Dynamic token repeats after 16 iterations at most.
            dyn_token = dyn_token[1:] + [dyn_token[0]]
            dyn_token = [ror8(d, (pin_mod ^ ((i & 3) + 1)) % 8) for d in dyn_token]

            _, pm = tok_patterns.get(str(dyn_token), ('', []))  # Get previous pin_mod (if any).
            tok_patterns[str(dyn_token)] = (dyn_token, pm + [pin_mod])

    # The vast majority of the times, there are at most 40 tokens.
    return tok_patterns.values()
```

**Expected:** def crack(tok_patterns, encr_secret, max_pin=10000):
    """Cracks an encrypted secret using a series of token patterns.

    The trivial solution would be to call `decrypt()` with all possible pins. However this
    would be extremely slow because for each PIN we have to make PIN iterations. That
    is in total we have to make (1 + 2 + 3 + .... + 99999) = 49.995.000 = ~50M iterations.

    But we can do better, if we exploit the fact that the dynamic token repeats every 16
    rounds. Let P be the PIN that used to encrypt message. Let also T be the dynamic token
    that is used at the last round (P). If we know T, we can then work backwards until we
    hit the plaintext. The max value for P is 99.999 so we can do up to 99.999 iterations.
    But to work backwards we still need to know P % 8, because dynamic tokens depend on the
    PIN.
 
    The problem is that we neither know T nor P % 8. However, there can be up to 40
    different T and (obviously) 8 P % 8. So we can try all of
...
$ time ./crack.py '4/8/2023 13:37' fmMf7mIMbHcPoQmLGx1CO0XVGBmhjTaYhB0
[+] Fluffy crack started.
[+] Trying #0/60 second using token:b'9HMkg0Ihg5k' ...
.....
[+] Trying #27/60 second using token:

## Source

- Repository: `google/google-ctf`
- Path: `2025/quals/rev-fluffy/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/rev-fluffy/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

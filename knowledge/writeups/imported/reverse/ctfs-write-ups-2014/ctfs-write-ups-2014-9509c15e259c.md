# Plaid CTF 2014: g++

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-309881D439245294`
> Repository: ctfs/write-ups-2014
> Original path: plaid-ctf-2014/g/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/g/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Plaid CTF 2014
**Difficulty:** 

## Description

_This write-up is made by Xor0X of HacknamStyle._ In the Makefile a key can be configured. Using a simple script the key is converted to the header file key.h. The character at index i with ASCII value v is encoded as K(i, v). So the password test becomes: In solveme.cpp this key is then stored using template specialization: Hence using key::r will return the key at position i (or 0 when the index is out of range). The code in solveme.cpp continues to use C++ template metaprogramming to verify this password at compile time. At runtime it checks the result of the compile time operation, and says if they key was correct or not: From this we can tell the key is 16 characters long. Now we have t

## Concept

_This write-up is made by Xor0X of HacknamStyle._ In the Makefile a key can be configured. Using a simple script the key is converted to the header file key.h. The character at index i with ASCII value v is encoded as K(i, v). So the password test becomes: In solveme.cpp this key is then stored using template specialization: Hence using key::r will return the key at position i (or 0 when the index is out of range). The code in solveme.cpp continues to use C++ template metaprogramming to verify this password at compile time. At runtime it checks the result of the compile time operation, and says if they key was correct or not: From this we can tell the key is 16 characters long. Now we have t

## Objective

Reproduce the documented solution for Plaid CTF 2014: g++ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)
- Reversing Results

## Tools

python, file

## Phases

### analysis: Write-up

_This write-up is made by Xor0X of HacknamStyle._ In the Makefile a key can be configured. Using a simple script the key is converted to the header file key.h. The character at index i with ASCII value v is encoded as K(i, v). So the password test becomes: In solveme.cpp this key is then stored using template specialization: Hence using key::r will return the key at position i (or 0 when the index is out of range). The code in solveme.cpp continues to use C++ template metaprogramming to verify t

Documented artifact:
K(0,116) // 't'
K(1,101) // 'e'
K(2,115) // 's'
K(3,116) // 't'

**Expected:** return the key at position i (or 0 when the index is out of range).

### analysis: Write-up (command 2)

_This write-up is made by Xor0X of HacknamStyle._ In the Makefile a key can be configured. Using a simple script the key is converted to the header file key.h. The character at index i with ASCII value v is encoded as K(i, v). So the password test becomes: In solveme.cpp this key is then stored using template specialization: Hence using key::r will return the key at position i (or 0 when the index is out of range). The code in solveme.cpp continues to use C++ template metaprogramming to verify t

```cpp
template  struct key { S r = 0; };
#define K(i,v) template<> struct key { S r = v; };
```

**Expected:** return the key at position i (or 0 when the index is out of range).

### analysis: Write-up (command 3)

_This write-up is made by Xor0X of HacknamStyle._ In the Makefile a key can be configured. Using a simple script the key is converted to the header file key.h. The character at index i with ASCII value v is encoded as K(i, v). So the password test becomes: In solveme.cpp this key is then stored using template specialization: Hence using key::r will return the key at position i (or 0 when the index is out of range). The code in solveme.cpp continues to use C++ template metaprogramming to verify t

```cpp
int main() {
  if (!vv::r)
    // print 16 characters (aka the key)
  else
    std::cout << "Wrong\n";
  return 0;
}
```

**Expected:** return the key at position i (or 0 when the index is out of range).

### analysis: Reversing Results

Reversing the #defines is left as an exercise for the reader (they are boring to read about anyway). In the end the definition of gg becomes: We can see that both operands of the subtraction must be zero for the key to be valid. Furthermore, makefilekey depends on the key supplied in the Makefile, while hiddenkey only depends on data present in solveme.cpp. We don’t need to know how hiddenkey is calculated, we simply extract the values for all n. Now we want to find a key so that gg::r is zero f

```cpp
// 0  struct gg {
  static const int r = (((hiddenkey::r)) % 257) - makefilekey>2),((n)&3)>::rr;
};
```

### analysis: Reversing Results (command 2)

Reversing the #defines is left as an exercise for the reader (they are boring to read about anyway). In the end the definition of gg becomes: We can see that both operands of the subtraction must be zero for the key to be valid. Furthermore, makefilekey depends on the key supplied in the Makefile, while hiddenkey only depends on data present in solveme.cpp. We don’t need to know how hiddenkey is calculated, we simply extract the values for all n. Now we want to find a key so that gg::r is zero f

```cpp
template  struct makefilekey
{
  static const int rr = (lookup::r * key::r
                      + lookup::r * key::r
                      + lookup::r * key::r
                      + lookup::r * key::r) % 257;
};
```

### exploitation: Solution

This solution bruteforces the keys in groups of four bytes: The solution is C++_m0re_lyk_C--.

```cpp
#include 

static const int hiddenkey_table[] = {
  15, 25, 172, 31, 100, 17, 225, 137,
  162, 71, 187, 191, 11, 105, 176, 94
};

static const int lookup_table[] = {
  13, 68, 87, 202, 29, 244, 71, 122,
  173, 228, 247, 42, 125, 148, 39, 90
};

static int calc_makefilekey(const char *password, int n) {
  int a = n / 4;
  int b = n % 4;

  return (lookup_table[a*4] * password[b] + lookup_table[a*4+1] * password[b+4]
    + lookup_table[a*4+2] * password[b+8] + lookup_table[a*4+3] * password[b+12]) % 257;
}

int main() {
  char crackedpw[20] = {0};

  // Crack key in groups of 4 chars at once
  for (int off = 0; off < 4; ++off) {
    bool found = false;
    printf("Cracking at offset %d...\n", off);

    for (int c1 = ' '; !found && c1 <= '~'; ++c1) {
      crackedpw[off] = c1;
      for (int c2 = ' '; !found && c2 <= '~'; ++c2) {
        crackedpw[off+4] = c2;
        for (int c3 = ' '; !found && c3 <= '~'; ++c3) {
          crackedpw[off+8] = c3;
          for (int c4 = ' '; !found && c4 <= '~'; ++c4) {
            crackedpw[off+12] = c4;

            if (
              calc_makefilekey(crackedpw, off) == hiddenkey_table[off]
              && calc_makefilekey(crackedpw, off+4) == hiddenkey_table[off+4]
              && calc_makefilekey(crackedpw, off+8) == hiddenkey_table[off+8]
              && calc_makefilekey(crackedpw, off+12) == hiddenkey_table[off+12]
            ) {
              found = true;
            }
          }
        }
      }
    }
  }

  printf("Cracked password: %s\n", crackedpw);
}
```

### analysis: Comments

You can also solve this by constructing and solving the linear equations (with the key bytes as unknowns). For example, for the key bytes at position 0, 4, 8, and 12 we have the linear equations: Using the gaussJordan.py file found here we can solve this system using Python: These characters match the solution of our bruteforce attack. Note that the Python files required to run this have been mirrored in the directory of this write-up.

Documented artifact:
( 13 * k0 +  68 * k4 +  87 * k8 + 202 * k12) Mod 257 =  15
( 29 * k0 + 244 * k4 +  71 * k8 + 122 * k12) Mod 257 = 100
(173 * k0 + 228 * k4 + 247 * k8 +  42 * k12) Mod 257 = 162
(125 * k0 + 148 * k4 +  39 * k8 +  90 * k12) Mod 257 =  11

**Expected:** >>> import guassJordan as gj
>>> A = [[13, 68, 87, 202, 15],
     [29, 244, 71, 122, 100],
     [173, 228, 247, 42, 162],
     [125, 148, 39, 90, 11]]
>>> t = gj.matConvert(A, gj.ZMod(257))
>>> gj.gauss_jordanExactField(t)
True
>>> t
[[Mod(1, 257), Mod(0, 257), Mod(0, 257), Mod(0, 257), Mod(67, 257)],
 [Mod(0, 257), Mod(1, 257), Mod(0, 257), Mod(0, 257), Mod(109, 257)],
 [Mod(0, 257), Mod(0, 257), Mod(1, 257), Mod(0, 257), Mod(95, 257)],
 [Mod(0, 257), Mod(0, 257), Mod(0, 257), Mod(1, 257), Mod(95, 257)]]
>>> chr(67), chr(109), chr(95), chr(95)
('C', 'm', '_', '_')

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `plaid-ctf-2014/g/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/g/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

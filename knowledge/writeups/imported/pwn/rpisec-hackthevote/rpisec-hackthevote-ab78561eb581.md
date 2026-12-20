# A writeup of sorts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7C1F72E5EB1CEFC`
> Repository: RPISEC/HackTheVote
> Original path: 2020/pwn/pycry/README.md
> Source: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2020/pwn/pycry/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** 2020
**Difficulty:** 

## Description

The point of this challenge is to exploit a bug in pycrypto and pwn the python2 interpreter. This bug was discovered completely by accident. note that pycrypto is very end of life and unmaintained, just like python2, very sad... The challenge lets you give arbitrary inputs to the isPrime function provided by pycrypto, which should've acted as a clear indication of where to look.

## Concept

The point of this challenge is to exploit a bug in pycrypto and pwn the python2 interpreter. This bug was discovered completely by accident. note that pycrypto is very end of life and unmaintained, just like python2, very sad... The challenge lets you give arbitrary inputs to the isPrime function provided by pycrypto, which should've acted as a clear indication of where to look.

## Objective

Reproduce the documented solution for A writeup of sorts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Bug
- Bug (command 2)
- Pwn

## Tools

python, strings, file

## Phases

### analysis: Bug

The inputs to isPrime are described in the docstring: sequence of strings. A little digging will show that isPrime calls out to a function of the same name in the _fastmath library, defined here. This function ends up calling rabinMillerTest, defined here. Here are some relevant code snippets: The argument rounds to rabinMillerTest is an int, and therefore the comparison at [1] is signed. At [2] however, rounds is explicitly casted to an unsigned long, meaning the comparison is unsigned. If we c

Documented artifact:
isPrime(N:long, false_positive_prob:float, randfunc:callable):bool
    Return true if N is prime.

    The optional false_positive_prob is the statistical probability
    that true is returned even though it is not (pseudo-prime).
    It defaults to 1e-6 (less than 1:1000000).
    Note that the real probability of a false-positive is far less. This is
    just the mathematically provable limit.

    If randfunc is omitted, then Random.new().read is used.

**Expected:** show that isPrime calls out to a function of the same name in the _fastmath library, defined here.

### analysis: Bug (command 2)

The inputs to isPrime are described in the docstring: sequence of strings. A little digging will show that isPrime calls out to a function of the same name in the _fastmath library, defined here. This function ends up calling rabinMillerTest, defined here. Here are some relevant code snippets: The argument rounds to rabinMillerTest is an int, and therefore the comparison at [1] is signed. At [2] however, rounds is explicitly casted to an unsigned long, meaning the comparison is unsigned. If we c

```c
static PyObject *
isPrime (PyObject * self, PyObject * args, PyObject * kwargs)
{
    unsigned int rounds;
    ...
    rounds = (unsigned int)ceil (-log (false_positive_prob) / log (4));
    result = rabinMillerTest(n, rounds, randfunc);
    ...
}

static int
rabinMillerTest (mpz_t n, int rounds, PyObject *randfunc)
{
    mpz_t a;
    mpz_t tested[MAX_RABIN_MILLER_ROUNDS];

    if (rounds > MAX_RABIN_MILLER_ROUNDS) // [1]
    {
        PyErr_Warn(PyExc_RuntimeWarning,
                      "rounds to Rabin-Miller-Test exceeds maximum. "
                      "rounds will be set to the maximum.\n"
                      "Go complain to the devs about it if you like.");
        rounds = MAX_RABIN_MILLER_ROUNDS;
    }
    
    ...

    for (i = 0; i < (unsigned long)rounds; ++i) // [2]
    {
        // populate 'a' from randfunc
        ...

        mpz_init_set (tested[i], a);

        ...
    }

    ...
}
```

**Expected:** show that isPrime calls out to a function of the same name in the _fastmath library, defined here.

### analysis: Pwn

We'll need a bit more understanding before getting a useful primitive. The array that we can overflow (tested) is an array of mpz_t structures, which are defined here: The first two fields are sizes, and _mp_d is just a pointer to the raw bytes representing the integer's value. The raw bytes are fully under our control, they are obtained from randfunc. This gives us a primitive of corrupting something on the stack with a pointer to controlled data. Overwriting the return address with a pointer t

```c
typedef struct
{
  int _mp_alloc;        /* Number of *limbs* allocated and pointed
                   to by the _mp_d field.  */
  int _mp_size;         /* abs(_mp_size) is the number of limbs the
                   last field points to.  If _mp_size is
                   negative this is a negative number.  */
  mp_limb_t *_mp_d;     /* Pointer to the limbs.  */
} __mpz_struct;

typedef __mpz_struct mpz_t[1];
```

**Expected:** gives us a primitive of corrupting something on the stack with a pointer to controlled data.

## Source

- Repository: `RPISEC/HackTheVote`
- Path: `2020/pwn/pycry/README.md`
- Commit: `266fab23b441169435aa9fbaa8814cf33250b293`
- URL: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2020/pwn/pycry/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-18F0CFC42AB41D67`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: crypto/dual-mersenne-twister-deterministic-random-bit-generator/solution/solver.py
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/crypto/dual-mersenne-twister-deterministic-random-bit-generator/solution/solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

# this implementation is based on Wikipedia's implementation accessed 07-07-2025 # with small modifications to make it consistent with python's implementation

## Concept

# this implementation is based on Wikipedia's implementation accessed 07-07-2025 # with small modifications to make it consistent with python's implementation

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- crypto
- Python

## Tools

python, pwntools, radare2, numpy

## Phases

### analysis: Review the documented script

# this implementation is based on Wikipedia's implementation accessed 07-07-2025 # with small modifications to make it consistent with python's implementation

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
import numpy as np
import ast
import f2_solve as f2
import sys
from pwn import *

class MT19937:
    w, n, m, r = 32, 624, 397, 31
    a = 0x9908B0DF
    u, d = 11, 0xFFFFFFFF
    s, b = 7, 0x9D2C5680
    t, c = 15, 0xEFC60000
    l = 18
    LMASK = (0xFFFFFFFF >> (w-r)) & 0xFFFFFFFF
    UMASK = (0xFFFFFFFF = MT19937.n:
            j -= MT19937.n
        x = (self.state_array[self.k] & MT19937.UMASK) | (self.state_array[j] & MT19937.LMASK)
        x_a = x >> 1
        if x & 1:
            x_a = x_a ^ MT19937.a
        j = self.k + MT19937.m
        if j >= MT19937.n:
            j -= MT19937.n

        x = (self.state_array[j] ^ x_a) & MT19937.d
        self.state_array[self.k] = x

        self.k += 1
        if self.k >= MT19937.n:
            self.k = 0
        
        y = x ^ (x >> MT19937.u)
        y = y ^ ((y > MT19937.l)) & MT19937.d

class AlgebraicMersenneTwisterCracker:
    def __init__(self, MT):
        self.known_val = []
        self.known_pos = []
        self.ctr = 0
        self.MT = MT
        self.UMASK_VEC = self.mask_to_vec(self.MT.UMASK, self.MT.w)
        self.LMASK_VEC = self.mask_to_vec(self.MT.LMASK, self.MT.w)
        self.RS1_TARGET_MASK_VEC, self.RS1_MASK_VEC = self.right_shift_to_vec(1, self.MT.w)
        self.A_MASK_VEC = self.mask_to_vec(self.MT.a, self.MT.w)
        self.RSU_TARGET_MASK_VEC, self.RSU_MASK_VEC = self.right_shift_to_vec(self.MT.u, self.MT.w)
        self.LSS_MB_TARGET_MASK_VEC, self.LSS_MB_MASK_VEC = self.left_shift_to_vec(self.MT.s, self.MT.w)
        # apply mask to shift
        self.LSS_MB_TARGET_MASK_VEC &= self.mask_to_vec(self.MT.b, self.MT.w)
        self.LSS_MB_MASK_VEC &= self.mask_to_vec(self.MT.b >> self.MT.s, self.MT.w)

        self.LST_MC_TARGET_MASK_VEC, self.LST_MC_MASK_VEC = self.left_shift_to_vec(self.MT.t, self.MT.w)
         # apply mask to shift
        self.LST_MC_TARGET_MASK_VEC &= self.mask_to_vec(self.MT.c, self.MT.w)
        self.LST_MC_MASK_VEC &= self.mask_to_vec(self.MT.c >> self.MT.t, self.MT.w)

        self.RSL_TARGET_MASK_VEC, self.RSL_MASK_VEC = self.right_shift_to_vec(self.MT.l, self.MT.w)
    
    def mask_to_vec(self, mask, bit_length):
        """ returns boolean vector representation of a mask
        """
        return np.array([(mask >> i) & 1 for i in range(bit_length)], dtype=bool)
    
    def right_shift_to_vec(self, shift, bit_length):
        """ returns boolean vector representation of a right shift
        """
        t = np.ones(bit_length, dtype=bool)
        v = np.ones(bit_length, dtype=bool)
        for i in range(shift):
            v[i] = 0
            t[-1-i] = 0
        return t, v

    
    def left_shift_to_vec(self, shift, bit_length):
        """ returns boolean vector representation of a left shift
        """
        v, t = self.right_shift_to_vec(shift, bit_length)
        return t, v

    def conditional_sum(self, x0, num_bits):
        """ represents (x & 1) ? mask : 0 in GF(2)
        """
        z = np.zeros((self.MT.w, num_bits), dtype=bool)
        z[self.A_MASK_VEC] = x0
        return z

    def submit(self, bin_str):
        """ Submit a partial leak from a mersenne twister. Word alignment must be maintained.
        Args:
            bin_str: string consisting of {0,1,?} with length MT.w with least significant bit last
        """
        assert len(bin_str) == self.MT.w
        for c in reversed(bin_str):
            assert c in ("0", "1", "?")
            if c != "?":
                self.known_val.append(int(c))
                self.known_pos.append(self.ctr)
            self.ctr += 1
    
    def solve(self, check_unique=False, save_target_matrix=False, track_progress=True):
        """ Solve for the initial and final state of the mersenne twister. Runs in O(n^3) time due the solving a system of linear equations.

        Args:
            check_unique: whether to check the solution is unique (try this if you are getting mismatches), it requires computing kernel of matrix which also takes O(n^3) time.
            save_target_matrix: saves target_matrix to self.target_matrix
            track_progress: prints progress status
        
        Returns True if legal solution found (may or may not be unique) when check_unique is False. 
        If check_unique is True, it returns True iff legal solution is unique, False if legal solution is non unique.
        Fails if no solution can be found.
        """
        num_bits = self.MT.w * self.MT.n
        assert len(self.known_val) >= num_bits
        assert self.ctr % self.MT.w == 0
        # large state matrix
        state_matrix = np.eye(num_bits, dtype=bool)
        target_matrix = np.zeros((len(self.known_pos), num_bits * 2), dtype=bool)
        pos = 0
        print_if_track_progress = lambda x : print(x) if track_progress else None
        print_if_track_progress("Determining system of linear equations:")
        words = self.ctr // self.MT.w
        if track_progress:
            from tqdm import tqdm
        else:
            tqdm = lambda x : x
        for i in tqdm(range(words)):
            curr_end = (i + 1) * self.MT.w
            k = i % self.MT.n

            j = k + 1
            if j >= self.MT.n:
                j -= self.MT.n
            
            x = np.zeros((self.MT.w, num_bits), dtype=bool)
            x[self.UMASK_VEC] = state_matrix[k*self.MT.w:(k+1)*self.MT.w][self.UMASK_VEC]
            x[self.LMASK_VEC] = state_matrix[j*self.MT.w:(j+1)*self.MT.w][self.LMASK_VEC]

            x_a = self.conditional_sum(x[0], num_bits)
            x_a[self.RS1_TARGET_MASK_VEC] ^= x[self.RS1_MASK_VEC]

            j = k + self.MT.m
            if j >= self.MT.n:
                j -= self.MT.n

            x = (state_matrix[j*self.MT.w:(j+1)*self.MT.w] ^ x_a)
            state_matrix[k*self.MT.w:(k+1)*self.MT.w, :] = x
            if pos >1)&1) + str(v&1))
    solver.solve()
    recovered_state1, recovered_k1, recovered_state2, recovered_k2 = solver.get_final_state()
    r1 = MT19937(recovered_state1, recovered_k1)
    r2 = MT19937(recovered_state2, recovered_k2)
    for i in range(624):
        io.recvuntil(b'v1=')
        v1 = r1.next_uint32()
        print(v1)
        io.sendline(str(v1).encode())
    for i in range(624):
        io.recvuntil(b'v2=')
        v2 = r2.next_uint32()
        io.sendline(str(v2).encode())
    print(io.recvall())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `crypto/dual-mersenne-twister-deterministic-random-bit-generator/solution/solver.py`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/crypto/dual-mersenne-twister-deterministic-random-bit-generator/solution/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

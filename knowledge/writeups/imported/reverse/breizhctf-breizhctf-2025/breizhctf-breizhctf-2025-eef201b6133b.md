# bigdecimal128

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B079198679093272`
> Repository: BreizhCTF/breizhctf-2025
> Original path: reverse/near-automata/src/bigdecimal128.c
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/reverse/near-automata/src/bigdecimal128.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

Copyright 2023 SZIGETI János

    This file is part of biguint library (Big Unsigned Integers).

    Biguint is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    Biguint is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see .

## Concept

Copyright 2023 SZIGETI János

    This file is part of biguint library (Big Unsigned Integers).

    Biguint is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    Biguint is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see .

## Objective

Use the documented bigdecimal128 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- bigdecimal128
- reverse_engineering
- biguint128
- intio
- uint

## Tools

file

## Phases

### analysis: Review the documented script

Copyright 2023 SZIGETI János

    This file is part of biguint library (Big Unsigned Integers).

    Biguint is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    Biguint is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see .

**Expected:** The script's inputs and assumptions match the target.

### exploitation: bigdecimal128

Run the documented bigdecimal128 script with challenge-specific values.

```c
/*****************************************************************************

    Copyright 2023 SZIGETI János

    This file is part of biguint library (Big Unsigned Integers).

    Biguint is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    Biguint is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see .

*****************************************************************************/
#include 
#include "bigdecimal128.h"
#include "intio.h"

#define MINUS_SIGN '-'
#define PLUS_SIGN '+'
#ifndef DEC_DOT
#define DEC_DOT '.'
#endif

// INTERNAL TYPES
/**
 Auxiliary type for internal functions
 */
typedef struct {
 BigDecimal128 a;
 BigDecimal128 b;
 UInt prec;
} BigDecimalCommon128;

// STATIC FUNCTION DECLARATIONS
static inline BigDecimalCommon128 gen_common_prec_(const BigDecimal128 *a, const BigDecimal128 *b);
static inline buint_bool gen_common_xprec_safe_(UInt *aprec, UInt *bprec, UInt trg_prec, BigUInt128 *aval, BigUInt128 *bval, buint_bool *has_remainder);
static inline buint_bool gen_common_hiprec_safe_(UInt *aprec, UInt *bprec, BigUInt128 *aval, BigUInt128 *bval);
static inline buint_bool gen_common_loprec_safe_(UInt *aprec, UInt *bprec, BigUInt128 *aval, BigUInt128 *bval, buint_bool *has_remainder);
static inline UInt oom_estimation_(UInt base, UInt corr_step, UInt prec, const BigUInt128 *val);
static inline UInt oom_lb_(UInt prec, const BigUInt128 *val);
static inline UInt oom_ub_(UInt prec, const BigUInt128 *val);
static buint_bool tune_prec_(BigUInt128 *a, UInt *aprec, UInt trg_prec, buint_bool *has_remainder);
static buint_bool compare_(const BigDecimal128 *a, const BigDecimal128 *b, buint_bool lt);
static inline buint_bool addsub_safe_(BigDecimal128 *dest, const BigDecimal128 *a, const BigDecimal128 *b, buint_bool add);

// IMPLEMENTATION
// internal functions
static inline BigDecimalCommon128 gen_common_prec_(const BigDecimal128 *a, const BigDecimal128 *b) {
 UInt prec_hi = a->prec prec ? b->prec : a->prec;
 return (BigDecimalCommon128) {
  bigdecimal128_ctor_prec(a, prec_hi),
  bigdecimal128_ctor_prec(b, prec_hi),
  prec_hi
 };
}

static inline buint_bool gen_common_xprec_safe_(UInt *aprec, UInt *bprec, UInt trg_prec, BigUInt128 *aval, BigUInt128 *bval, buint_bool *has_remainder) {
 buint_bool res_a = tune_prec_(aval, aprec, trg_prec, has_remainder);
 buint_bool res_b = tune_prec_(bval, bprec, trg_prec, has_remainder);
 return res_a && res_b;
}

static inline buint_bool gen_common_hiprec_safe_(UInt *aprec, UInt *bprec, BigUInt128 *aval, BigUInt128 *bval) {
 return gen_common_xprec_safe_(aprec, bprec, *aprec prec - a->prec;

 // check #0: a and b are of the same precision
 if (pdiff == 0) {
  return lt ? bigint128_lt(&a->val, &b->val) : biguint128_eq(&a->val, &b->val);
 }

 // check #1: sign
 buint_bool aeqz = biguint128_eqz(&a->val);
 buint_bool beqz = biguint128_eqz(&b->val);
 buint_bool altz = bigint128_ltz(&a->val);
 buint_bool bltz = bigint128_ltz(&b->val);
 // math is as follows:
 // !xltz: (-inf,-1] -> 0; [0,inf) -> 1
 // !xeqz: (-inf,-1] -> 1; 0 -> 0; [1,inf) -> 1
 // !xeqz + 2 * !xltz: (-inf,-1]-> 1; 0 -> 2; [1,inf) -> 3
 if (!aeqz + 2 * !altz val, NULL);
 BigUInt128 bv = bigint128_abs(&b->val, NULL);

 UInt ooma_lo = oom_lb_(a->prec, &av);
 UInt ooma_hi = oom_ub_(a->prec, &av);
 UInt oomb_lo = oom_lb_(b->prec, &bv);
 UInt oomb_hi = oom_ub_(b->prec, &bv);
 if (ooma_hi prec;
 UInt bprec = b->prec;
 buint_bool hiprec_ok = gen_common_hiprec_safe_(&aprec, &bprec, &av, &bv);
 if (hiprec_ok) {
  return lt ? biguint128_lt(&av, &bv) != altz : biguint128_eq(&av, &bv);
 }

 // check #4: division by 10 with remainder check
 buint_bool has_remainder = 0;
 gen_common_loprec_safe_(&aprec, &bprec, &av, &bv, &has_remainder);

 return !lt ? biguint128_eq(&av, &bv) && !has_remainder :
   biguint128_lt(&av, &bv) ? !altz :
   biguint128_lt(&bv, &av) ? altz :
   has_remainder && // at this point we know that av == bv. Still, a lt b is possible if the truncated digits were not zero
   ((!altz && a->prec == aprec) || // either b was truncated and became less - for positive values this means a lt b,
   (altz && b->prec == bprec)); // or a was truncated and for negative values this means that a became greater, thus originally a lt b.
}

static inline buint_bool addsub_safe_(BigDecimal128 *dest, const BigDecimal128 *a, const BigDecimal128 *b, buint_bool add) {
 buint_bool carry = 0;
 buint_bool retv = 1;
 static void (*fun[])(BigUInt128 *dest, const BigUInt128 *a, const BigUInt128 *b, buint_bool * carry) = {
  biguint128_adc_replace,
  biguint128_sbc_replace
 };
 if (a->prec == b->prec) {
  fun[!add](&dest->val, &a->val, &b->val, &carry);
  dest->prec = a->prec;
 } else {
  buint_bool altz;
  buint_bool bltz;
  BigDecimal128 av = {bigint128_abs(&a->val, &altz),a->prec};
  BigDecimal128 bv = {bigint128_abs(&b->val, &bltz),b->prec};

  retv = gen_common_hiprec_safe_(&av.prec, &bv.prec, &av.val, &bv.val);
  fun[!add != (altz != bltz)](&dest->val, &av.val, &bv.val, &carry);
  if (altz) {
   bigint128_negate_assign(&dest->val);
  }
  dest->prec = av.prec;
 }
 return retv;
}

// interface functions
BigDecimal128 bigdecimal128_ctor_default() {
 return (BigDecimal128){biguint128_ctor_default(), 0};
}

BigDecimal128 bigdecimal128_ctor_prec(const BigDecimal128 *a, UInt prec) {
 BigDecimal128 retv = *a;
 while (retv.prec != prec) {
  int precdiff = (((int)retv.prec - (int)prec) % 3 + 3) % 3;	// FIXME: dirty code..
  if (precdiff || retv.prec val = bigint128_abs(&a->val, &altz);
 dest->prec = a->prec;
 buint_bool retv = tune_prec_(&dest->val, &dest->prec, prec, NULL);
 if (altz) {
  bigint128_negate_assign(&dest->val);
 }
 return retv;
}

BigUIntPair128 bigdecimal128_trunc(const BigDecimal128 *a) {
 buint_bool altz;
 BigUIntTinyPair128 atmp = {bigint128_abs(&a->val, &altz), 0};
 BigUInt128 afrac = biguint128_ctor_default();
 BigUInt128 m10i = biguint128_ctor_unit();
 UInt pi = a->prec;
 while (pi) {
  atmp = biguint128_div10(&atmp.first);
  BigUInt128 ifrac = biguint128_value_of_uint(atmp.second);
  ifrac = biguint128_mul(&ifrac, &m10i);
  biguint128_add_assign(&afrac, &ifrac);
  --pi;
  m10i = biguint128_mul10(&m10i);
 }
 if (altz) {
  bigint128_negate_assign(&atmp.first);
  bigint128_negate_assign(&afrac);
 }
 return (BigUIntPair128){atmp.first, afrac};
}

BigDecimal128 bigdecimal128_add(const BigDecimal128 *a, const BigDecimal128 *b) {
 BigDecimalCommon128 cp = gen_common_prec_(a,b);

 return (BigDecimal128){biguint128_add(&cp.a.val, &cp.b.val), cp.prec};
}

buint_bool bigdecimal128_add_safe(BigDecimal128 *dest, const BigDecimal128 *a, const BigDecimal128 *b) {
 return addsub_safe_(dest, a, b, 1);
}

BigDecimal128 bigdecimal128_sub(const BigDecimal128 *a, const BigDecimal128 *b) {
 BigDecimalCommon128 cp = gen_common_prec_(a,b);

 return (BigDecimal128){biguint128_sub(&cp.a.val, &cp.b.val), cp.prec};
}

buint_bool bigdecimal128_sub_safe(BigDecimal128 *dest, const BigDecimal128 *a, const BigDecimal128 *b) {
 return addsub_safe_(dest, a, b, 0);
}

BigDecimal128 bigdecimal128_mul(const BigDecimal128 *a, const BigDecimal128 *b) {
 return (BigDecimal128){biguint128_mul(&a->val, &b->val), a->prec + b->prec};
}

buint_bool bigdecimal128_mul_safe(BigDecimal128 *dest, const BigDecimal128 *a, const BigDecimal128 *b) {
 buint_bool inv[2];
 BigUInt128 par[] = {bigint128_abs(&a->val, &inv[0]),bigint128_abs(&b->val, &inv[1])};
 BigUIntPair128 dmul = biguint128_dmul(&par[0], &par[1]);
 buint_bool valid = biguint128_eqz(&dmul.second);
 if (!!inv[0] != !!inv[1]) { // result should be not positive
  bigint128_negate_assign(&dmul.first);
  valid &= bigint128_ltz(&dmul.first) || biguint128_eqz(&dmul.first);
 } else {
  valid &= !bigint128_ltz(&dmul.first);
 }
 dest->val = dmul.first;
 dest->prec = a->prec + b->prec;
 return valid;
}

BigDecimal128 bigdecimal128_div_fast(const BigDecimal128 *a, const BigDecimal128 *b, UInt prec) {
 UInt ac_prec = a->prec + b->prec + prec;
 BigDecimal128 ac = bigdecimal128_ctor_prec(a, ac_prec);
 BigDecimal128 qc = {bigint128_div(&ac.val, &b->val).first, ac_prec - b->prec};
 return bigdecimal128_ctor_prec(&qc, prec);
}

BigDecimal128 bigdecimal128_div(const BigDecimal128 *a, const BigDecimal128 *b, UInt prec) {
 BigDecimalCommon128 cp = gen_common_prec_(a,b);

 BigUInt128 aa = cp.a.val;
 BigUInt128 bb = cp.b.val;
 BigDecimal128 retv = {biguint128_ctor_default(), 0};
 UInt curprec = 0;
 while (1) {
  BigUIntPair128 qq = bigint128_div(&aa, &bb);
  biguint128_add_assign(&retv.val, &qq.first);
  aa = qq.second;
  if (curprec == prec) break;
  ++curprec;
  retv.val = biguint128_mul10(&retv.val);
  aa = biguint128_mul10(&aa);
 }
 retv.prec = curprec;
 return retv;
}

buint_bool bigdecimal128_div_safe(BigDecimal128 *dest, const BigDecimal128 *a, const BigDecimal128 *b, UInt prec) {
 static buint_bool first = 1;
 static BigUInt128 max;
 if (first) {
  BigUInt128 minusone = bigint128_value_of_uint(-1);
  BigUInt128 maxx = biguint128_div5(&minusone).first;
  max = biguint128_shr(&maxx, 2);
 first = 0;
 }
 buint_bool ainv, binv;
 BigUInt128 av = bigint128_abs(&a->val, &ainv);
 BigUInt128 bv = bigint128_abs(&b->val, &binv);

 // div.prec = a.prec - b.prec
 // mul10 iterations: prec - div.prec = prec + b.prec - a.prec
 // 10 / 0.3 = 33 -- a.prec=0, b.prec=1
 // 100.00 / 3 = 33(.33) -- a.prec=2, b.prec=0
 if (a->prec prec) {
  UInt i = a->prec;
  dest->val = biguint128_ctor_default();
  while (1) {
   BigUIntPair128 qq = biguint128_div(&av, &bv);
   biguint128_add_assign(&dest->val, &qq.first);
   av = qq.second;
   if (i == prec + b->prec) break;
   ++i;
   if (biguint128_lt(&max, &dest->val)) return 0;
   dest->val = biguint128_mul10(&dest->val);
   av = biguint128_mul10(&av);
  }
  for (UInt i = a->prec; i prec; ++i) {

  }
 } else {
  for (UInt i = prec + b->prec; i prec; ++i) {
   av = biguint128_div10(&av).first;
  }
  dest->val = biguint128_div(&av, &bv).first;
 }
 dest->prec = prec;
 if (ainv != binv) {
  bigint128_negate_assign(&dest->val);
 }
 return 1;
}

// I/O

BigDecimal128 bigdecimal128_ctor_cstream(const char *dec_digits, buint_size_t len) {
 BigDecimal128 retv;
 retv.val = biguint128_ctor_default();

 // find sign
 buint_size_t zpos = 0U;
 if (dec_digits[0] == MINUS_SIGN || dec_digits[0] == PLUS_SIGN) {
  ++zpos;
 }
 buint_bool neg = zpos && (dec_digits[0] == MINUS_SIGN);

 // find decimal point
 buint_bool has_decdot = 0U;
 buint_size_t dpos = 0U;
 for (buint_size_t i = zpos; !has_decdot && i val, buf, buf_len);
 buint_size_t abpos = (aepos && buf[0] == MINUS_SIGN) ? 1 : 0;
 buint_size_t alen = aepos - abpos;
 if (alen == 0) return 0;
 if (a->prec != 0) { // decimal dot must be inserted
  if (alen prec) { // leading 0s must be inserted
   buint_size_t ashift = a->prec - alen + 1;
   if (buf_len prec; ++i) {	// shift
   buf[aepos - i] = buf[aepos - 1 - i];
  }
  buf[aepos - a->prec]= DEC_DOT;	// insert
  ++aepos;
 }
 return aepos;
}

buint_bool bigdecimal128_lt(const BigDecimal128 *a, const BigDecimal128 *b) {
 return compare_(a,b,1);
}

buint_bool bigdecimal128_eq(const BigDecimal128 *a, const BigDecimal128 *b) {
 return compare_(a,b,0);
}

#ifndef WITHOUT_PASS_BY_VALUE_FUNCTIONS
BigDecimal128 bigdecimal128_ctor_precv(const BigDecimal128 a, UInt prec) {
 return bigdecimal128_ctor_prec(&a, prec);
}
BigDecimal128 bigdecimal128_addv(const BigDecimal128 a, const BigDecimal128 b) {
 return bigdecimal128_add(&a, &b);
}
BigDecimal128 bigdecimal128_subv(const BigDecimal128 a, const BigDecimal128 b) {
 return bigdecimal128_sub(&a, &b);
}
BigDecimal128 bigdecimal128_mulv(const BigDecimal128 a, const BigDecimal128 b) {
 return bigdecimal128_mul(&a, &b);
}
BigDecimal128 bigdecimal128_divv(const BigDecimal128 a, const BigDecimal128 b, UInt prec) {
 return bigdecimal128_div(&a, &b, prec);
}

BigDecimal128 bigdecimal128_absv(const BigDecimal128 a, buint_bool *result_inv) {
 return (BigDecimal128){bigint128_absv(a.val, result_inv), a.prec};
}

buint_bool bigdecimal128_ltv(const BigDecimal128 a, const BigDecimal128 b) {
 return bigdecimal128_lt(&a, &b);
}
buint_bool bigdecimal128_eqv(const BigDecimal128 a, const BigDecimal128 b) {
 return bigdecimal128_eq(&a, &b);
}
buint_size_t bigdecimal128_printv(const BigDecimal128 a, char *buf, buint_size_t buf_len) {
 return bigdecimal128_print(&a, buf, buf_len);
}
#endif
```

**Expected:** The script produces the documented output or exploit result.

### analysis: Review the documented script

Copyright 2020 SZIGETI János

    This file is part of biguint library (Big Unsigned Integers).

    Biguint is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    Biguint is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see .

**Expected:** The script's inputs and assumptions match the target.

### exploitation: biguint128

Run the documented biguint128 script with challenge-specific values.

```c
/*****************************************************************************

    Copyright 2020 SZIGETI János

    This file is part of biguint library (Big Unsigned Integers).

    Biguint is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    Biguint is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see .

*****************************************************************************/
#include "biguint128.h"
#include "intio.h"
#include "string.h"
#include "uint.h"

// Local definitions
#define FORRANGE(i, LO, HI) for (buint_size_t i=(LO); idat, 0, BIGUINT128_CELLS * UINT_BYTES);
 return a;
}

/**
 * The fast division algorithms have two phases.
 * The second phase is invoked when the dividend fits into UInt.
 * @param res res->first contains the dividend and the quotient is written there. res->second will store the remainder.
 * @param divisor
 */
static inline void fast_div_phase2_(BigUIntPair128 *res, UInt divisor) {
 UInt d = res->second.dat[0] / divisor;
 UInt m = res->second.dat[0] % divisor;
 biguint128_add_tiny(&res->first, d);
 res->second = biguint128_value_of_uint(m);
}

/**
 * Performs division on the maximal BigUInt128 number.
 * Only the quotient is returned, i.e., we do not store the remainder.
 * @param divisor
 * @return Quotient.
 */
static inline BigUInt128 divmax_tiny_(UInt divisor) {
 BigUInt128 max = biguint128_ctor_default();
 biguint128_dec(&max);
 BigUInt128 d = biguint128_value_of_uint(divisor);
 return biguint128_div(&max, &d).first;
}

/**
 * If we know the modular multiplicative inverse number (inv_a) of a certain number a,
 * the division with a can be carried out as multiplication with inv_a.
 * In order to do multiplication with mod mul inv. value,
 *  we have to define some values (and store them in BigUInt128DivAsMul struct).
 * This method finds the mod mul inv value for numbers that are divisors of the
 * maximal BigUInt128 value (e.g., 3, 5, 15, etc.).
 * @param divisor
 * @param a Mod mul inv and other useful values are written here.
 */
static inline void init_divasmul_(UInt divisor, BigUInt128DivAsMul *a) {
 a->val = biguint128_value_of_uint(divisor);
 a->invpre = divmax_tiny_(divisor);
 a->inv = bigint128_negate(&a->invpre);
 a->ready = 1;
}

/**
 * Division carried out as multiplication with the mod mul inv value does
 * not give the quotient and the remainder directly.
 * This method transforms the result of the multiplication into quotient and remainder.
 * @param res Subject of operation. res->first contains the raw result,
 * res->second should be the initial remainder (0).
 * As output, res->first will contain the quotient, wherease res->second will contain the remainder.
 * @param a Mod mul inv values and others.
 */
static inline void tune_remainder_(BigUIntTinyPair128 *res, const BigUInt128DivAsMul *a) {
 while (biguint128_lt(&a->invpre, &res->first)) {
  ++res->second;
  biguint128_sub_assign(&res->first, &a->inv);
 }
}

/**
 * Accelerated search for most significant set bit.
 * We assume that all the bits above last are 0.
 * @param a Subject of operation.
 * @param last begin bit of search.
 * @return MSB not hiher than last.
 */
static inline buint_size_t msbnxt_(const BigUInt128 *a, buint_size_t last) {
 for (buint_size_t i = last; 0 dat[i], shift);
  if (0 dat[i - 1] |= x.second;
  a->dat[i] = x.first;
 }
 return a;
}

/**
 * Shift right in a range of bits.
 * This function works as SHR_TINY if the bits outside the range are all 0.
 * @param a Subject of operation
 * @param shift Amount of shifting (less than UINT_BITS).
 * @param lsb Lower bound of bit range (inclusive).
 * @param msb Upper bound of bit range (inclusive!).
 * @return a.
 */
static BigUInt128 *shr_tiny_brng_(BigUInt128 *a, buint_size_t shift, buint_size_t lsb, buint_size_t msb) {
 buint_size_t clo = bitpos_(lsb).byte_sel;
 buint_size_t chi = bitpos_(msb).byte_sel + 1;
 return shr_tiny_crng_(a, shift, clo, chi);
}

/**
 * Subtraction with carry in a cell range.
 * @param a Subject of the operation.
 * @param b This number will be (partially) subtracted from a.
 * @param clo Lower bound of cell range (inclusive).
 * @param chi Upper bound of cell range (exclusive).
 * @param carry carry flag (input/output)
 * @return a.
 */
static inline BigUInt128 *sbc_crng_(BigUInt128 *a, const BigUInt128 *b, buint_size_t clo, buint_size_t chi, buint_bool *carry){
 FORRANGE(i, clo, chi) {
  uint_sub_assign(&a->dat[i], b->dat[i], carry);
 }
 return a;
}

/**
 * Optionally decrement a BigUInt128 value beginning at a given cell.
 * @param a Subject of operation.
 * @param clo Decrement this cell (if carry flag is active), and cascade to higher cells if required.
 * @param carry carry flag (input/output).
 * @return a.
 */
static inline BigUInt128 *sub_carry_crng_(BigUInt128 *a, buint_size_t clo, buint_bool *carry) {
 FORRANGECOND(i, clo, BIGUINT128_CELLS, *carry) {
  a->dat[i]= uint_sub(a->dat[i], 0u, carry);
 }
 return a;
}

/**
 * Performs subtraction with assignment in a given bit range.
 * This functions gives the same result as biguint128_sub_assign
 * if the bits of b are 0 outside the interval [lsb, msb].
 * @param a
 * @param b
 * @param lsb Lower bound of bit range (inclusive).
 * @param msb Upper bound of bit range (inclusive).
 * @return a.
 */
static BigUInt128 *sub_assign_brng_(BigUInt128 *a, const BigUInt128 *b, buint_size_t lsb, buint_size_t msb){
 buint_size_t clo = bitpos_(lsb).byte_sel;
 buint_size_t chi = bitpos_(msb).byte_sel + 1;
 buint_bool carry = 0;

 sbc_crng_(a,b,clo,chi,&carry);
 return sub_carry_crng_(a,chi,&carry);
}

/**
 * Constrainted ``less than'' check.
 * It assumes that a end b equal at bits higher than msb.
 * @param a Reference to left hand side argument of the operator.
 * @param b Reference to right hand side argument of the operator.
 * @param msb MSB to check.
 * @return *a is less than *b in bit range [0,msb].
 */
static buint_bool lt_brng_(const BigUInt128 *a, const BigUInt128 *b, buint_size_t msb) {
 FORRANGEREV(j, msb / UINT_BITS+1) {
  if (a->dat[j] dat[j]) return 1;
  if (b->dat[j] dat[j]) return 0;
 }
 return 0;
}

/**
 * Returns the highest power of 10 that can be represented in UInt type.
 * @param val Output: the highest power of 10.
 * @param pow Output: the power itself.
 */
static void max_uint_10pow_(UInt *val, buint_size_t *pow) {
 // some constants
 static const UInt m10 = 10U;
 static UInt limit = ((UInt)-1) / m10;
 // init
 *val = 1;
 *pow = 0;
 // iterate
 while (1) {
  *val*= m10;
  ++*pow;
  if (limit dat);
}

BigUInt128 biguint128_ctor_hexcstream(const char *hex_digits, buint_size_t len) {
 BigUInt128 retv=biguint128_ctor_default();
 buint_bool ready = 0;
 for (buint_size_t i = 0; !ready && i dat, src, BIGUINT128_CELLS * UINT_BYTES);
 return BIGUINT128_CELLS * UINT_BYTES;
}

///////////////
// BEGIN ADD //

BigUInt128 biguint128_add(const BigUInt128 *a, const BigUInt128 *b) {
 BigUInt128 retv;
 biguint128_add_replace(&retv, a, b);
 return retv;
}

BigUInt128 *biguint128_add_assign(BigUInt128 *a, const BigUInt128 *b) {
 buint_bool carry = 0;
 FOREACHCELL(i) {
  uint_add_assign(&a->dat[i], b->dat[i], &carry);
 }
 return a;
}

/**
 * Adds *a and *b and stores the result in *dest.
 * @param dest
 * @param a
 * @param b
 */
void biguint128_add_replace(BigUInt128 *dest, const BigUInt128 *a, const BigUInt128 *b) {
 buint_bool carry = 0;
 biguint128_adc_replace(dest, a, b, &carry);
}

/**
 * Adds *a *b and *carry, and stores the result in *dest and *carry.
 * @param dest
 * @param a
 * @param b
 * @param carry input/output overflow.
 */
void biguint128_adc_replace(BigUInt128 *dest, const BigUInt128 *a, const BigUInt128 *b, buint_bool *carry) {
 FOREACHCELL(i) {
  dest->dat[i] = uint_add(a->dat[i], b->dat[i], carry);
 }
}

// END ADD   //
///////////////

///////////////
// BEGIN SUB //

BigUInt128 biguint128_sub(const BigUInt128 *a, const BigUInt128 *b) {
 BigUInt128 retv;
 biguint128_sub_replace(&retv, a, b);
 return retv;
}

BigUInt128 *biguint128_sub_assign(BigUInt128 *a, const BigUInt128 *b) {
 buint_bool carry = 0;
 return sbc_crng_(a,b,0,BIGUINT128_CELLS,&carry);
}

/**
 * Subtracts *b from *a and stores the result in *dest.
 * @param dest
 * @param a
 * @param b
 */
void biguint128_sub_replace(BigUInt128 *dest, const BigUInt128 *a, const BigUInt128 *b) {
 buint_bool carry = 0;
 biguint128_sbc_replace(dest, a, b, &carry);
}

/**
 * Subtracts *b and *carry from *a, and stores the result in *dest and *carry.
 * @param dest
 * @param a
 * @param b
 * @param carry input/output underflow.
 */
void biguint128_sbc_replace(BigUInt128 *dest, const BigUInt128 *a, const BigUInt128 *b, buint_bool *carry) {
 FOREACHCELL(i) {
  dest->dat[i] = uint_sub(a->dat[i], b->dat[i], carry);
 }
}

/**
 * Negates a signed value.
 * @param a Subject of operation.
 * @return a.
 */

BigUInt128 *bigint128_negate_assign(BigUInt128 *a) {
 biguint128_dec(a);
 biguint128_not_assign(a);
 return a;
}

BigUInt128 bigint128_negate(const BigUInt128 *a) {
 BigUInt128 retv = biguint128_ctor_copy(a);
 bigint128_negate_assign(&retv);
 return retv;
}

BigUInt128 bigint128_abs(const BigUInt128 *a, buint_bool *result_inv) {
 buint_bool inv = bigint128_ltz(a);
 if (result_inv != NULL) {
  *result_inv = inv;
 }
 return inv ? bigint128_negate(a) : *a;
}

BigUInt128 *bigint128_abs_assign(BigUInt128 *a, buint_bool *result_inv) {
 buint_bool inv = bigint128_ltz(a);
 if (result_inv != NULL) {
  *result_inv = inv;
 }
 if (inv) {
  bigint128_negate_assign(a);
 }
 return a;
}

// END SUB   //
///////////////

// Tiny ADD/SUB
BigUInt128 *biguint128_add_tiny(BigUInt128 *a, const UInt b) {
 buint_bool carry= 0U;
 a->dat[0]= uint_add(a->dat[0], b, &carry);
 FORRANGECOND(i,1,BIGUINT128_CELLS, carry) {
  a->dat[i]= uint_add(a->dat[i], 0u, &carry);
 }
 return a;
}

BigUInt128 *biguint128_sub_tiny(BigUInt128 *a, const UInt b) {
 buint_bool carry= 0U;
 a->dat[0]= uint_sub(a->dat[0], b, &carry);
 return sub_carry_crng_(a,1,&carry);
}

// #### Subsection INC / DEC
BigUInt128 *biguint128_inc(BigUInt128 *a) {
 biguint128_add_tiny(a, 1U);
 return a;
}

BigUInt128 *biguint128_dec(BigUInt128 *a) {
 biguint128_sub_tiny(a, 1U);
 return a;
}

// ### Section SHIFT / ROTATE
BigUInt128 biguint128_shl(const BigUInt128 *a, const buint_size_t shift) {
 BigUInt128 retv = biguint128_ctor_default();
 return *biguint128_shl_or(&retv, a, shift);;
}

/**
 * Shift left operator, result put into dest with OR operation.
 * dest and a must not point to the same structure.
 * @param dest Reference to result.
 * @param a Subject of the function.
 * @param shift Amount of shift.
 * @return dest.
 */
BigUInt128 *biguint128_shl_or(BigUInt128 *restrict dest, const BigUInt128 *restrict a, const buint_size_t shift) {
 buint_size_p shift_p = bitpos_(shift);

 FOREACHCELL(i) {
  UIntPair x = uint_split(a->dat[i], UINT_BITS - shift_p.bit_sel);
  if (i dat[i + shift_p.byte_sel]|= x.second dat[i + shift_p.byte_sel + 1]|= x.first >> (UINT_BITS - shift_p.bit_sel);
   }
  }
 }
 return dest;
}

BigUInt128 *biguint128_shl_tiny(BigUInt128 *a, const buint_size_t shift) {
 buint_size_t bitshift = UINT_BITS - bitpos_(shift).bit_sel;

 FOREACHCELL(i) {
  UIntPair x = uint_split_shift(a->dat[BIGUINT128_CELLS - 1 - i], bitshift);
  if (0 dat[BIGUINT128_CELLS - i] |= x.first;
  a->dat[BIGUINT128_CELLS - 1 - i] = x.second;
 }
 return a;
}

BigUInt128 biguint128_shr(const BigUInt128 *a, const buint_size_t shift) {
 BigUInt128 retv = biguint128_ctor_default();
 buint_size_p shift_p = bitpos_(shift);

 FOREACHCELL(i) {
  UIntPair x = uint_split(a->dat[i], shift_p.bit_sel);
  if (shift_p.byte_sel > shift_p.bit_sel;
   if (shift_p.byte_sel + 1 dat[shift_p.byte_sel],shift_p.bit_sel).first;

 // There are 2 ranges in the produced a->dat:
 //  [0, BIGUINT128_CELLS-shift_p.byte_sel]: these values are derived from equal and higher indexed a->dat entries;
 //  [BIGUINT128_CELLS-shift_p.byte_sel, BIGUINT128_CELLS): these values are cleared
 // the special entry is dat[BIGUINT128_CELLS-shift_p.byte_sel]: low part is copied, high part is cleared.
 FOREACHCELL(i) {
  if (shift_p.byte_sel + i + 1 dat[shift_p.byte_sel + 1 + i], shift_p.bit_sel);
   a->dat[i]= x.second | carry;
   carry= x.first;
  } else {
    a->dat[i]= carry;
    carry= 0;
  }
 }
 return a;
}

BigUInt128 *biguint128_shr_tiny(BigUInt128 *a, const buint_size_t shift) {
 buint_size_p shift_p = bitpos_(shift);
 return shr_tiny_crng_(a, shift_p.bit_sel, 0, BIGUINT128_CELLS);
}

BigUInt128 biguint128_ror(const BigUInt128 *a, const buint_size_t shift) {
 BigUInt128 retv = biguint128_ctor_default();
 BigUInt128 *dest = &retv;
 buint_size_p shift_p = bitpos_(shift);

 FOREACHCELL(i) {
  UIntPair x = uint_split_shift(a->dat[i], shift_p.bit_sel);
  dest->dat[(i - shift_p.byte_sel) % BIGUINT128_CELLS]|= x.first;
  dest->dat[(i - shift_p.byte_sel - 1) % BIGUINT128_CELLS]|= x.second;
 }
 return retv;
}

BigUInt128 biguint128_rol(const BigUInt128 *a, const buint_size_t shift) {
 return biguint128_ror(a, 128u - shift);
}

// ### Section Bitwise Logic
// AND
BigUInt128 biguint128_and(const BigUInt128 *a, const BigUInt128 *b) {
 BigUInt128 retv;
 FOREACHCELL(i) {
  retv.dat[i] = a->dat[i] & b->dat[i];
 }
 return retv;
}

BigUInt128 *biguint128_and_assign(BigUInt128 *a, const BigUInt128 *b) {
 FOREACHCELL(i) {
  a->dat[i] &= b->dat[i];
 }
 return a;
}

// OR
BigUInt128 biguint128_or(const BigUInt128 *a, const BigUInt128 *b) {
 BigUInt128 retv;
 FOREACHCELL(i) {
  retv.dat[i] = a->dat[i] | b->dat[i];
 }
 return retv;
}

BigUInt128 *biguint128_or_assign(BigUInt128 *a, const BigUInt128 *b) {
 FOREACHCELL(i) {
  a->dat[i] |= b->dat[i];
 }
 return a;
}

// NOT
BigUInt128 biguint128_not(const BigUInt128 *a) {
 BigUInt128 retv;
 FOREACHCELL(i) {
  retv.dat[i] = ~a->dat[i];
 }
 return retv;
}

BigUInt128 *biguint128_not_assign(BigUInt128 *a) {
 FOREACHCELL(i) {
  a->dat[i] = ~a->dat[i];
 }
 return a;
}

// XOR
BigUInt128 biguint128_xor(const BigUInt128 *a, const BigUInt128 *b) {
 BigUInt128 retv;
 FOREACHCELL(i) {
  retv.dat[i] = a->dat[i] ^ b->dat[i];
 }
 return retv;
}

BigUInt128 *biguint128_xor_assign(BigUInt128 *a, const BigUInt128 *b) {
 FOREACHCELL(i) {
  a->dat[i] ^= b->dat[i];
 }
 return a;
}

// ### Section MUL/DIV
BigUInt128 biguint128_mul(const BigUInt128 *a, const BigUInt128 *b) {
 BigUInt128 retv = biguint128_ctor_default();
 BigUInt128 carry = biguint128_ctor_default();
 buint_size_t lzca = biguint128_lzc(a);
 buint_size_t lzcb = biguint128_lzc(b);
 FORRANGE(i, 0, lzca) {
  FORRANGE(j, 0, lzcb) {
   buint_size_t k = i + j;
   if (k dat[i], b->dat[j]);
    buint_bool cx0 = 0;
    buint_bool cx1 = 0;
    retv.dat[k] = uint_add(retv.dat[k], kmul.second, &cx0);
    if (k + 1 dat[i], b->dat[j]);
   buint_bool cx0 = 0;
   res[k] = uint_add(res[k], kmul.second, &cx0);
   if (k + 1 dat;
 BigUInt128 retv = biguint128_ctor_default();
 nUInt *retvptr = (nUInt*) retv.dat;
 wUInt frame;
 nUInt *frameptr = (nUInt*) (&frame);
 wUInt d;
 nUInt *dptr = (nUInt*) (&d);
 wUInt m;
 nUInt *mptr = (nUInt*) (&m);
 frameptr[1] = 0;
 for (unsigned int i = 0; i dat[j]dat[j]) return 1;
  if (b->dat[j]dat[j]) return 0;
 }
 return 0;
}

buint_bool bigint128_ltz(const BigUInt128 *a) {
 return is_bigint_negative_(a);
}

buint_bool bigint128_lt(const BigUInt128 *a, const BigUInt128 *b) {
 buint_bool neg_a = is_bigint_negative_(a);
 buint_bool neg_b = is_bigint_negative_(b);
 return (!!neg_a == !!neg_b) ?
  biguint128_lt(a,b): // compare them in the usual way
  neg_a; // if only one of them is negative, a must be negative to be lower than b.
}

buint_bool biguint128_eq(const BigUInt128 *a, const BigUInt128 *b) {
 FOREACHCELL(i) {
  if (a->dat[i]!=b->dat[i]) return 0;
 }
 return 1;
}

buint_bool biguint128_eqz(const BigUInt128 *a) {
 FOREACHCELL(i) {
  if (a->dat[i]!=0) return 0;
 }
 return 1;
}

// ### Section BIT level
buint_size_t biguint128_msb(const BigUInt128 *a) {
 buint_size_t j;
 buint_bool found = 0;
 FOREACHCELL(i) {
  j = BIGUINT128_CELLS - i - 1;
  if (0 dat[j]) {
   found = 1;
   break;
  }
 }
 if (!found) {
  return 0;
 }
 return j * UINT_BITS + uint_msb(a->dat[j]);
}

buint_size_t biguint128_lzc(const BigUInt128 *a) {
 FOREACHCELLREV(i) {
  if (a->dat[i] != 0) {
   return i + 1;
  }
 }
 return 0;
}

buint_size_t biguint128_lzb(const BigUInt128 *a) {
 buint_size_t lzc = biguint128_lzc(a);
 return lzc?
  (lzc-1)*UINT_BITS + uint_msb(a->dat[lzc-1]) + 1:
  0U;
}

void biguint128_sbit(BigUInt128 *a, buint_size_t bit) {
 buint_size_p bit_p = bitpos_(bit);
 a->dat[bit_p.byte_sel]|= (UInt)1 dat[bit_p.byte_sel]&= ~((UInt)1 dat[bit_p.byte_sel] & ((UInt)1 dat[i]>>8*j & 0xFF);
   } else {
    set_hexdigit(buf + retv - offset - 1, a->dat[i]>>8*j & 0xF);
   }
  }
 }
 return retv;
}

buint_size_t biguint128_print_dec(const BigUInt128 *a, char *buf, buint_size_t buf_len) {
 buint_size_t offset;
 buint_size_t size = print_dec_anywhere_(a, buf, buf_len, &offset);
 for (buint_size_t i = 0; i dat, BIGUINT128_CELLS * UINT_BYTES);
 return BIGUINT128_CELLS * UINT_BYTES;
}

#ifndef WITHOUT_PASS_BY_VALUE_FUNCTIONS

BigUInt128 biguint128_addv(const BigUInt128 a, const BigUInt128 b) {
 return biguint128_add(&a, &b);
}

BigUInt128 biguint128_subv(const BigUInt128 a, const BigUInt128 b) {
 return biguint128_sub(&a, &b);
}

BigUInt128 biguint128_mulv(const BigUInt128 a, const BigUInt128 b) {
 return biguint128_mul(&a, &b);
}

BigUIntPair128 biguint128_divv(const BigUInt128 a, const BigUInt128 b) {
 return biguint128_div(&a, &b);
}

BigUIntPair128 bigint128_divv(const BigUInt128 a, const BigUInt128 b) {
 return bigint128_div(&a, &b);
}

BigUInt128 bigint128_absv(const BigUInt128 a, buint_bool *b) {
 return bigint128_abs(&a, b);
}

BigUInt128 biguint128_andv(const BigUInt128 a, const BigUInt128 b) {
 return biguint128_and(&a, &b);
}

BigUInt128 biguint128_orv(const BigUInt128 a, const BigUInt128 b) {
 return biguint128_or(&a, &b);
}

BigUInt128 biguint128_xorv(const BigUInt128 a, const BigUInt128 b) {
 return biguint128_xor(&a, &b);
}

BigUInt128 biguint128_notv(const BigUInt128 a) {
 return biguint128_not(&a);
}

BigUInt128 biguint128_shrv(const BigUInt128 a, const buint_size_t b) {
 return biguint128_shr(&a, b);
}

BigUInt128 biguint128_shlv(const BigUInt128 a, const buint_size_t b) {
 return biguint128_shl(&a, b);
}

BigUInt128 biguint128_rorv(const BigUInt128 a, const buint_size_t b) {
 return biguint128_ror(&a, b);
}

BigUInt128 biguint128_rolv(const BigUInt128 a, const buint_size_t b) {
 return biguint128_rol(&a, b);
}

buint_bool biguint128_ltv(const BigUInt128 a, const BigUInt128 b) {
 return biguint128_lt(&a, &b);
}

buint_bool bigint128_ltv(const BigUInt128 a, const BigUInt128 b) {
 return bigint128_lt(&a, &b);
}

buint_bool biguint128_eqv(const BigUInt128 a, const BigUInt128 b) {
 return biguint128_eq(&a, &b);
}

buint_bool bigint128_ltzv(const BigUInt128 a) {
 return bigint128_ltz(&a);
}

buint_bool biguint128_eqzv(const BigUInt128 a) {
 return biguint128_eqz(&a);
}

buint_size_t biguint128_print_hexv(const BigUInt128 a, char *buf, buint_size_t buf_len) {
 return biguint128_print_hex(&a, buf, buf_len);
}

buint_size_t biguint128_print_decv(const BigUInt128 a, char *buf, buint_size_t buf_len) {
 return biguint128_print_dec(&a, buf, buf_len);
}

buint_size_t bigint128_print_decv(const BigUInt128 a, char *buf, buint_size_t buf_len) {
 return bigint128_print_dec(&a, buf, buf_len);
}

buint_size_t biguint128_exportv(const BigUInt128 a, char *dest) {
 return biguint128_export(&a, dest);
}
#endif

// ### Section special DIV/MUL
// #### Subsection MUL as combined SHL/ADD
BigUInt128 biguint128_mul3(const BigUInt128 *a) {
 BigUInt128 a1 = biguint128_shl(a,1);
 biguint128_add_assign(&a1, a);
 return a1;
}

BigUInt128 biguint128_mul10(const BigUInt128 *a) {
 BigUInt128 a3 = biguint128_shl(a,3);
 BigUInt128 a1 = biguint128_shl(a,1);
 biguint128_add_assign(&a3, &a1);
 return a3;
}

BigUInt128 biguint128_mul100(const BigUInt128 *a) {
 BigUInt128 a6 = biguint128_shl(a,6);
 BigUInt128 ax = biguint128_shl(a,2);
 biguint128_add_assign(&a6, &ax);
 biguint128_shl_tiny(&ax,3);
 biguint128_add_assign(&a6, &ax);
 return a6;
}

BigUInt128 biguint128_mul1000(const BigUInt128 *a) {
 BigUInt128 a10 = biguint128_shl(a,10);
 BigUInt128 ax = biguint128_shl(a,3);
 biguint128_sub_assign(&a10, &ax);
 biguint128_shl_tiny(&ax,1);
 biguint128_sub_assign(&a10, &ax);
 return a10;
}

// #### Subsection DIV as SHR / MOD as AND
BigUIntTinyPair128 biguint128_div32(const BigUInt128 *a) {
 BigUIntTinyPair128 retv;
 retv.first= biguint128_shr(a, 5);
 retv.second= (a->dat[0]) & (UInt)0x1F;
 return retv;
}

BigUIntTinyPair128 biguint128_div1024(const BigUInt128 *a) {
 BigUIntTinyPair128 retv;
 retv.first= biguint128_shr(a, 10);
 retv.second= (a->dat[0]) & (UInt)0x3FF;
 return retv;
}

// #### Subsection DIV with divisor close to 2^n.
BigUIntPair128 biguint128_div1000(const BigUInt128 *a) {
 // The procedure goes like this:
 // We have to containers (retv.first, retv.second), and at the end
 // these will store the quotient and the remainder, respectively.
 // Initially, retv.first is empty and retv.second stores the whole amount of a.
 // Step-by-step retv.first is increased while retv.second is decreased.
 // Note that 1000 * retv.first + retv.second = *a remains invariant
 // during the whole process.
 // In phase #1 we exploit that
 // a = 1024*b + c = (1000*b) + (24*b+c)
 // and reduce retv.second iteratively until it gets small enough.
 // In phase #2 we just do a simple UInt division.
 static const UInt DIVISOR = 1000U;
 static const BigUInt128 PH1LIMIT = {{-1}};

 BigUIntPair128 retv= {biguint128_ctor_default(), biguint128_ctor_copy(a)};
 // Phase 1:
 while (biguint128_lt(&PH1LIMIT, &retv.second)) {
  BigUIntTinyPair128 x= biguint128_div1024(&retv.second);
  biguint128_add_assign(&retv.first, &x.first);
  biguint128_shl_tiny(&x.first, 3);
  BigUInt128 d_mul16= biguint128_shl(&x.first, 1);
  retv.second = biguint128_add(&x.first, &d_mul16);
  biguint128_add_tiny(&retv.second, x.second);
 }
 // Phase 2:
 fast_div_phase2_(&retv, DIVISOR);
 return retv;
}

BigUIntPair128 bigint128_div1000(const BigUInt128 *a) {
 if (is_bigint_negative_(a)) {
  BigUInt128 ac = *a;
  bigint128_negate_assign(&ac);
  BigUIntPair128 retv = biguint128_div1000(&ac);
  bigint128_negate_assign(&retv.first);
  bigint128_negate_assign(&retv.second);
  return retv;
 } else {
  return biguint128_div1000(a);
 }
}

BigUIntPair128 biguint128_div30(const BigUInt128 *a) {
 // In phase #1 we exploit that
 // a = 32*b + c = (30*b) + (2*b+c)
 // and reduce retv.second iteratively until it gets small enough.
 // In phase #2 we just do a simple UInt division.
 static const UInt DIVISOR = 30U;
 static const BigUInt128 PH1LIMIT = {{-1}};

 BigUIntTinyPair128 x={biguint128_ctor_copy(a),0U};
 BigUIntPair128 div = {biguint128_ctor_default(),biguint128_ctor_default()};
 while (biguint128_lt(&PH1LIMIT, &x.first)) {
  x= biguint128_div32(&x.first);
  biguint128_add_assign(&div.first, &x.first);
  biguint128_shl_tiny(&x.first, 1);
  biguint128_add_tiny(&x.first, x.second);
 }
 div.second = x.first;
 // Phase 2:
// fast_div_phase2_(&retv, DIVISOR);
 fast_div_phase2_(&div, DIVISOR);
 return div;
}

// #### Subsection DIV as MUL with mod mul inv
BigUIntTinyPair128 biguint128_div3(const BigUInt128 *a) {
 return div_special_tiny_(a, 3);
}

BigUIntTinyPair128 biguint128_div5(const BigUInt128 *a) {
 return div_special_tiny_(a, 5);
}

BigUIntTinyPair128 biguint128_div10(const BigUInt128 *a) {
 BigUIntTinyPair128 retv = biguint128_div5(a);
 if (retv.first.dat[0]&1) {
  retv.second+=5;
 }
 biguint128_shr_tiny(&retv.first, 1);
 return retv;
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: intio

Run the documented intio script with challenge-specific values.

```c
/*****************************************************************************

    Copyright 2020 SZIGETI János

    This file is part of biguint library (Big Unsigned Integers).

    Biguint is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    Biguint is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see .

*****************************************************************************/
#include "intio.h"

#define CHR_NUM_FIRST '0'
#define CHR_NUM_LAST '9'
#define CHR_ALPHA_FIRST_UC 'A'
#define CHR_ALPHA_LAST_UC 'Z'
#define CHR_ALPHA_FIRST_LC 'a'
#define CHR_ALPHA_LAST_LC 'z'
#define OFFSET_ALPHA 10

/**
 Interprets a single character as digit in the number system.
 \param a Character to interpret.
 \param base Number system base.
 \param result Pointer to write the result to.
 \return Error code.
*/
IntIoError get_digit(char a, unsigned char base, unsigned char *result) {
 if (CHR_NUM_FIRST >4);
 set_hexdigit(a+1, value&0x0F);
}

void set_decdigit(char *a, unsigned char value) {
 set_hexdigit(a, value);
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: uint

Run the documented uint script with challenge-specific values.

```c
/*****************************************************************************

    Copyright 2020 SZIGETI János

    This file is part of biguint library (Big Unsigned Integers).

    Biguint is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    Biguint is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see .

*****************************************************************************/
#include "uint.h"

UIntPair uint_mul(UInt a, UInt b) {
 UIntPair retv;
 buint_size_t uint_mbits = 4*sizeof(UInt);

 // split
 UIntPair ap = uint_split(a, uint_mbits);
 ap.first>>=uint_mbits;
 UIntPair bp = uint_split(b, uint_mbits);
 bp.first>>=uint_mbits;

 // calculating the products
 retv.first = ap.first * bp.first;
 retv.second = ap.second * bp.second;

 UInt c = ap.first * bp.second;
 UInt d = ap.second * bp.first;
 UIntPair cp = uint_split(c, uint_mbits);
 cp.first>>=uint_mbits;
 cp.second>=uint_mbits;
 dp.second<<=uint_mbits;

 // summing
 // Note: retv.first will not overflow,
 // thus no need to check the carry bit.
 UInt retv_lo0 = retv.second + cp.second;
 if (retv_lo0 < retv.second) {
  ++retv.first;
 }
 retv.second = retv_lo0 + dp.second;
 if (retv.second < retv_lo0) {
  ++retv.first;
 }
 retv.first+=cp.first;
 retv.first+=dp.first;
 return retv;
}

buint_size_t uint_msb(UInt a) {
 // kind of binary search..
 buint_size_t n = 4 * sizeof(UInt);
 buint_size_t inf = 0;
 for (buint_size_t s = n / 2; 0 < s; s/=2) {
  if (a < (UInt)1 << n) {
   n-=s;    // same as n=inf+s
  } else {
   inf = n;
   n+=s;
  }
 }
 return a < (UInt)1 << n ? inf : n;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `reverse/near-automata/src/bigdecimal128.c`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/reverse/near-automata/src/bigdecimal128.c
- Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/reverse/near-automata/src/biguint128.c
- Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/reverse/near-automata/src/intio.c
- Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/reverse/near-automata/src/uint.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

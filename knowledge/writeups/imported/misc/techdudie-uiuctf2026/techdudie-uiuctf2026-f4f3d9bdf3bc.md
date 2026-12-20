# AxiomNat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92CFDBAEF6C858CC`
> Repository: TechDudie/uiuctf2026
> Original path: Proof/local/AxiomNat.c
> Source: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/Proof/local/AxiomNat.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Uiuctf 2026
**Difficulty:** 

## Description

include  if defined(__clang__) pragma clang diagnostic ignored "-Wunused-parameter" pragma clang diagnostic ignored "-Wunused-label" elif defined(__GNUC__) && !defined(__CLANG__) pragma GCC diagnostic ignored "-Wunused-parameter" pragma GCC diagnostic ignored "-Wunused-label" pragma GCC diagnostic ignored "-Wunused-but-set-variable" endif ifdef __cplusplus endif

## Concept

include  if defined(__clang__) pragma clang diagnostic ignored "-Wunused-parameter" pragma clang diagnostic ignored "-Wunused-label" elif defined(__GNUC__) && !defined(__CLANG__) pragma GCC diagnostic ignored "-Wunused-parameter" pragma GCC diagnostic ignored "-Wunused-label" pragma GCC diagnostic ignored "-Wunused-but-set-variable" endif ifdef __cplusplus endif

## Objective

Use the documented NotationSubmission script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- AxiomNat
- miscellaneous
- Basic
- NotationSubmission
- Submission

## Phases

### analysis: Review the documented script

include  if defined(__clang__) pragma clang diagnostic ignored "-Wunused-parameter" pragma clang diagnostic ignored "-Wunused-label" elif defined(__GNUC__) && !defined(__CLANG__) pragma GCC diagnostic ignored "-Wunused-parameter" pragma GCC diagnostic ignored "-Wunused-label" pragma GCC diagnostic ignored "-Wunused-but-set-variable" endif ifdef __cplusplus endif

**Expected:** The script's inputs and assumptions match the target.

### exploitation: AxiomNat

Run the documented AxiomNat script with challenge-specific values.

```c
// Lean compiler output
// Module: Proof.local.AxiomNat
// Imports: public import Init
#include 
#if defined(__clang__)
#pragma clang diagnostic ignored "-Wunused-parameter"
#pragma clang diagnostic ignored "-Wunused-label"
#elif defined(__GNUC__) && !defined(__CLANG__)
#pragma GCC diagnostic ignored "-Wunused-parameter"
#pragma GCC diagnostic ignored "-Wunused-label"
#pragma GCC diagnostic ignored "-Wunused-but-set-variable"
#endif
#ifdef __cplusplus
extern "C" {
#endif
LEAN_EXPORT lean_object* l_entry(lean_object*);
LEAN_EXPORT lean_object* l_entry___boxed(lean_object*);
LEAN_EXPORT lean_object* l_entry(lean_object* x_1) {
_start:
{
lean_internal_panic_unreachable();
}
}
LEAN_EXPORT lean_object* l_entry___boxed(lean_object* x_1) {
_start:
{
lean_object* x_2; 
x_2 = l_entry(x_1);
lean_dec(x_1);
return x_2;
}
}
lean_object* initialize_Init(uint8_t builtin);
static bool _G_initialized = false;
LEAN_EXPORT lean_object* initialize_Proof_local_AxiomNat(uint8_t builtin) {
lean_object * res;
if (_G_initialized) return lean_io_result_mk_ok(lean_box(0));
_G_initialized = true;
res = initialize_Init(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
return lean_io_result_mk_ok(lean_box(0));
}
#ifdef __cplusplus
}
#endif
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: Basic

Run the documented Basic script with challenge-specific values.

```c
// Lean compiler output
// Module: Proof.local.Basic
// Imports: public import Init
#include 
#if defined(__clang__)
#pragma clang diagnostic ignored "-Wunused-parameter"
#pragma clang diagnostic ignored "-Wunused-label"
#elif defined(__GNUC__) && !defined(__CLANG__)
#pragma GCC diagnostic ignored "-Wunused-parameter"
#pragma GCC diagnostic ignored "-Wunused-label"
#pragma GCC diagnostic ignored "-Wunused-but-set-variable"
#endif
#ifdef __cplusplus
extern "C" {
#endif
LEAN_EXPORT lean_object* l_entry(lean_object*);
LEAN_EXPORT lean_object* l_entry___boxed(lean_object*);
LEAN_EXPORT lean_object* l_entry(lean_object* x_1) {
_start:
{
lean_inc(x_1);
return x_1;
}
}
LEAN_EXPORT lean_object* l_entry___boxed(lean_object* x_1) {
_start:
{
lean_object* x_2; 
x_2 = l_entry(x_1);
lean_dec(x_1);
return x_2;
}
}
lean_object* initialize_Init(uint8_t builtin);
static bool _G_initialized = false;
LEAN_EXPORT lean_object* initialize_Proof_local_Basic(uint8_t builtin) {
lean_object * res;
if (_G_initialized) return lean_io_result_mk_ok(lean_box(0));
_G_initialized = true;
res = initialize_Init(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
return lean_io_result_mk_ok(lean_box(0));
}
#ifdef __cplusplus
}
#endif
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: NotationSubmission

Run the documented NotationSubmission script with challenge-specific values.

```c
// Lean compiler output
// Module: NotationSubmission
// Imports: public import Init
#include 
#if defined(__clang__)
#pragma clang diagnostic ignored "-Wunused-parameter"
#pragma clang diagnostic ignored "-Wunused-label"
#elif defined(__GNUC__) && !defined(__CLANG__)
#pragma GCC diagnostic ignored "-Wunused-parameter"
#pragma GCC diagnostic ignored "-Wunused-label"
#pragma GCC diagnostic ignored "-Wunused-but-set-variable"
#endif
#ifdef __cplusplus
extern "C" {
#endif
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__0;
static lean_object* l_termIO_x2eprintln___closed__1;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__21;
static lean_object* l_termIO_x2eprintln___closed__0;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__11;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__38;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__33;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__28;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__5;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__34;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__9;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__26;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__39;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__14;
uint8_t l_Lean_Syntax_isOfKind(lean_object*, lean_object*);
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__16;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__31;
lean_object* l_Array_mkArray0(lean_object*);
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__20;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__13;
static lean_object* l_termIO_x2eprintln___closed__4;
lean_object* l_Lean_SourceInfo_fromRef(lean_object*, uint8_t);
LEAN_EXPORT lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1(lean_object*, lean_object*, lean_object*);
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__1;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__22;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__25;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__27;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__4;
lean_object* l_Lean_Syntax_node3(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__37;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__35;
lean_object* l_Lean_addMacroScope(lean_object*, lean_object*, lean_object*);
static lean_object* l_termIO_x2eprintln___closed__3;
lean_object* l_Lean_Syntax_node2(lean_object*, lean_object*, lean_object*, lean_object*);
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__2;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__36;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__30;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__32;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__19;
lean_object* l_String_toRawSubstring_x27(lean_object*);
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__8;
lean_object* l_Lean_Syntax_node4(lean_object*, lean_object*, lean_object*, lean_object*, lean_object*, lean_object*);
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__29;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__3;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__10;
LEAN_EXPORT lean_object* l_termIO_x2eprintln;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__17;
lean_object* l_Lean_Name_mkStr2(lean_object*, lean_object*);
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__7;
lean_object* l_Lean_Syntax_node1(lean_object*, lean_object*, lean_object*);
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__18;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__15;
static lean_object* l_termIO_x2eprintln___closed__2;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__23;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__24;
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__6;
lean_object* l_Lean_Name_mkStr1(lean_object*);
lean_object* l_Lean_Name_mkStr4(lean_object*, lean_object*, lean_object*, lean_object*);
static lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__12;
static lean_object* _init_l_termIO_x2eprintln___closed__0() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("termIO.println", 14, 14);
return x_1;
}
}
static lean_object* _init_l_termIO_x2eprintln___closed__1() {
_start:
{
lean_object* x_1; lean_object* x_2; 
x_1 = l_termIO_x2eprintln___closed__0;
x_2 = l_Lean_Name_mkStr1(x_1);
return x_2;
}
}
static lean_object* _init_l_termIO_x2eprintln___closed__2() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("IO.println", 10, 10);
return x_1;
}
}
static lean_object* _init_l_termIO_x2eprintln___closed__3() {
_start:
{
lean_object* x_1; lean_object* x_2; 
x_1 = l_termIO_x2eprintln___closed__2;
x_2 = lean_alloc_ctor(5, 1, 0);
lean_ctor_set(x_2, 0, x_1);
return x_2;
}
}
static lean_object* _init_l_termIO_x2eprintln___closed__4() {
_start:
{
lean_object* x_1; lean_object* x_2; lean_object* x_3; lean_object* x_4; 
x_1 = l_termIO_x2eprintln___closed__3;
x_2 = lean_unsigned_to_nat(1024u);
x_3 = l_termIO_x2eprintln___closed__1;
x_4 = lean_alloc_ctor(3, 3, 0);
lean_ctor_set(x_4, 0, x_3);
lean_ctor_set(x_4, 1, x_2);
lean_ctor_set(x_4, 2, x_1);
return x_4;
}
}
static lean_object* _init_l_termIO_x2eprintln() {
_start:
{
lean_object* x_1; 
x_1 = l_termIO_x2eprintln___closed__4;
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__0() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("Lean", 4, 4);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__1() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("Parser", 6, 6);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__2() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("Term", 4, 4);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__3() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("fun", 3, 3);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__4() {
_start:
{
lean_object* x_1; lean_object* x_2; lean_object* x_3; lean_object* x_4; lean_object* x_5; 
x_1 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__3;
x_2 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__2;
x_3 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__1;
x_4 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__0;
x_5 = l_Lean_Name_mkStr4(x_4, x_3, x_2, x_1);
return x_5;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__5() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("basicFun", 8, 8);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__6() {
_start:
{
lean_object* x_1; lean_object* x_2; lean_object* x_3; lean_object* x_4; lean_object* x_5; 
x_1 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__5;
x_2 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__2;
x_3 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__1;
x_4 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__0;
x_5 = l_Lean_Name_mkStr4(x_4, x_3, x_2, x_1);
return x_5;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__7() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("null", 4, 4);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__8() {
_start:
{
lean_object* x_1; lean_object* x_2; 
x_1 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__7;
x_2 = l_Lean_Name_mkStr1(x_1);
return x_2;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__9() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("s", 1, 1);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__10() {
_start:
{
lean_object* x_1; lean_object* x_2; 
x_1 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__9;
x_2 = l_String_toRawSubstring_x27(x_1);
return x_2;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__11() {
_start:
{
lean_object* x_1; lean_object* x_2; 
x_1 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__9;
x_2 = l_Lean_Name_mkStr1(x_1);
return x_2;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__12() {
_start:
{
lean_object* x_1; 
x_1 = l_Array_mkArray0(lean_box(0));
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__13() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("=>", 2, 2);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__14() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("app", 3, 3);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__15() {
_start:
{
lean_object* x_1; lean_object* x_2; lean_object* x_3; lean_object* x_4; lean_object* x_5; 
x_1 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__14;
x_2 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__2;
x_3 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__1;
x_4 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__0;
x_5 = l_Lean_Name_mkStr4(x_4, x_3, x_2, x_1);
return x_5;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__16() {
_start:
{
lean_object* x_1; lean_object* x_2; 
x_1 = l_termIO_x2eprintln___closed__2;
x_2 = l_String_toRawSubstring_x27(x_1);
return x_2;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__17() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("IO", 2, 2);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__18() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("println", 7, 7);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__19() {
_start:
{
lean_object* x_1; lean_object* x_2; lean_object* x_3; 
x_1 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__18;
x_2 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__17;
x_3 = l_Lean_Name_mkStr2(x_2, x_1);
return x_3;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__20() {
_start:
{
lean_object* x_1; lean_object* x_2; lean_object* x_3; 
x_1 = lean_box(0);
x_2 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__19;
x_3 = lean_alloc_ctor(1, 2, 0);
lean_ctor_set(x_3, 0, x_2);
lean_ctor_set(x_3, 1, x_1);
return x_3;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__21() {
_start:
{
lean_object* x_1; lean_object* x_2; lean_object* x_3; 
x_1 = lean_box(0);
x_2 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__20;
x_3 = lean_alloc_ctor(1, 2, 0);
lean_ctor_set(x_3, 0, x_2);
lean_ctor_set(x_3, 1, x_1);
return x_3;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__22() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("paren", 5, 5);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__23() {
_start:
{
lean_object* x_1; lean_object* x_2; lean_object* x_3; lean_object* x_4; lean_object* x_5; 
x_1 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__22;
x_2 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__2;
x_3 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__1;
x_4 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__0;
x_5 = l_Lean_Name_mkStr4(x_4, x_3, x_2, x_1);
return x_5;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__24() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("hygienicLParen", 14, 14);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__25() {
_start:
{
lean_object* x_1; lean_object* x_2; lean_object* x_3; lean_object* x_4; lean_object* x_5; 
x_1 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__24;
x_2 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__2;
x_3 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__1;
x_4 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__0;
x_5 = l_Lean_Name_mkStr4(x_4, x_3, x_2, x_1);
return x_5;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__26() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("(", 1, 1);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__27() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("hygieneInfo", 11, 11);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__28() {
_start:
{
lean_object* x_1; lean_object* x_2; 
x_1 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__27;
x_2 = l_Lean_Name_mkStr1(x_1);
return x_2;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__29() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("", 0, 0);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__30() {
_start:
{
lean_object* x_1; lean_object* x_2; 
x_1 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__29;
x_2 = l_String_toRawSubstring_x27(x_1);
return x_2;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__31() {
_start:
{
lean_object* x_1; lean_object* x_2; 
x_1 = lean_box(0);
x_2 = lean_alloc_ctor(0, 1, 0);
lean_ctor_set(x_2, 0, x_1);
return x_2;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__32() {
_start:
{
lean_object* x_1; lean_object* x_2; lean_object* x_3; 
x_1 = lean_box(0);
x_2 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__31;
x_3 = lean_alloc_ctor(1, 2, 0);
lean_ctor_set(x_3, 0, x_2);
lean_ctor_set(x_3, 1, x_1);
return x_3;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__33() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("term_++_", 8, 8);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__34() {
_start:
{
lean_object* x_1; lean_object* x_2; 
x_1 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__33;
x_2 = l_Lean_Name_mkStr1(x_1);
return x_2;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__35() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("str", 3, 3);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__36() {
_start:
{
lean_object* x_1; lean_object* x_2; 
x_1 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__35;
x_2 = l_Lean_Name_mkStr1(x_1);
return x_2;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__37() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("\"X:\"", 4, 4);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__38() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked("++", 2, 2);
return x_1;
}
}
static lean_object* _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__39() {
_start:
{
lean_object* x_1; 
x_1 = lean_mk_string_unchecked(")", 1, 1);
return x_1;
}
}
LEAN_EXPORT lean_object* l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1(lean_object* x_1, lean_object* x_2, lean_object* x_3) {
_start:
{
lean_object* x_4; uint8_t x_5; 
x_4 = l_termIO_x2eprintln___closed__1;
x_5 = l_Lean_Syntax_isOfKind(x_1, x_4);
if (x_5 == 0)
{
lean_object* x_6; lean_object* x_7; 
lean_dec_ref(x_2);
x_6 = lean_box(1);
x_7 = lean_alloc_ctor(1, 2, 0);
lean_ctor_set(x_7, 0, x_6);
lean_ctor_set(x_7, 1, x_3);
return x_7;
}
else
{
lean_object* x_8; lean_object* x_9; lean_object* x_10; uint8_t x_11; lean_object* x_12; lean_object* x_13; lean_object* x_14; lean_object* x_15; lean_object* x_16; lean_object* x_17; lean_object* x_18; lean_object* x_19; lean_object* x_20; lean_object* x_21; lean_object* x_22; lean_object* x_23; lean_object* x_24; lean_object* x_25; lean_object* x_26; lean_object* x_27; lean_object* x_28; lean_object* x_29; lean_object* x_30; lean_object* x_31; lean_object* x_32; lean_object* x_33; lean_object* x_34; lean_object* x_35; lean_object* x_36; lean_object* x_37; lean_object* x_38; lean_object* x_39; lean_object* x_40; lean_object* x_41; lean_object* x_42; lean_object* x_43; lean_object* x_44; lean_object* x_45; lean_object* x_46; lean_object* x_47; lean_object* x_48; lean_object* x_49; lean_object* x_50; lean_object* x_51; lean_object* x_52; lean_object* x_53; lean_object* x_54; lean_object* x_55; lean_object* x_56; lean_object* x_57; lean_object* x_58; lean_object* x_59; lean_object* x_60; lean_object* x_61; 
x_8 = lean_ctor_get(x_2, 1);
lean_inc(x_8);
x_9 = lean_ctor_get(x_2, 2);
lean_inc(x_9);
x_10 = lean_ctor_get(x_2, 5);
lean_inc(x_10);
lean_dec_ref(x_2);
x_11 = 0;
x_12 = l_Lean_SourceInfo_fromRef(x_10, x_11);
lean_dec(x_10);
x_13 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__3;
x_14 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__4;
lean_inc(x_12);
x_15 = lean_alloc_ctor(2, 2, 0);
lean_ctor_set(x_15, 0, x_12);
lean_ctor_set(x_15, 1, x_13);
x_16 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__6;
x_17 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__8;
x_18 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__10;
x_19 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__11;
lean_inc(x_9);
lean_inc(x_8);
x_20 = l_Lean_addMacroScope(x_8, x_19, x_9);
x_21 = lean_box(0);
lean_inc(x_12);
x_22 = lean_alloc_ctor(3, 4, 0);
lean_ctor_set(x_22, 0, x_12);
lean_ctor_set(x_22, 1, x_18);
lean_ctor_set(x_22, 2, x_20);
lean_ctor_set(x_22, 3, x_21);
lean_inc_ref(x_22);
lean_inc(x_12);
x_23 = l_Lean_Syntax_node1(x_12, x_17, x_22);
x_24 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__12;
lean_inc(x_12);
x_25 = lean_alloc_ctor(1, 3, 0);
lean_ctor_set(x_25, 0, x_12);
lean_ctor_set(x_25, 1, x_17);
lean_ctor_set(x_25, 2, x_24);
x_26 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__13;
lean_inc(x_12);
x_27 = lean_alloc_ctor(2, 2, 0);
lean_ctor_set(x_27, 0, x_12);
lean_ctor_set(x_27, 1, x_26);
x_28 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__15;
x_29 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__16;
x_30 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__19;
lean_inc(x_9);
lean_inc(x_8);
x_31 = l_Lean_addMacroScope(x_8, x_30, x_9);
x_32 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__21;
lean_inc(x_12);
x_33 = lean_alloc_ctor(3, 4, 0);
lean_ctor_set(x_33, 0, x_12);
lean_ctor_set(x_33, 1, x_29);
lean_ctor_set(x_33, 2, x_31);
lean_ctor_set(x_33, 3, x_32);
x_34 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__23;
x_35 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__25;
x_36 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__26;
lean_inc(x_12);
x_37 = lean_alloc_ctor(2, 2, 0);
lean_ctor_set(x_37, 0, x_12);
lean_ctor_set(x_37, 1, x_36);
x_38 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__28;
x_39 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__30;
x_40 = lean_box(0);
x_41 = l_Lean_addMacroScope(x_8, x_40, x_9);
x_42 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__32;
lean_inc(x_12);
x_43 = lean_alloc_ctor(3, 4, 0);
lean_ctor_set(x_43, 0, x_12);
lean_ctor_set(x_43, 1, x_39);
lean_ctor_set(x_43, 2, x_41);
lean_ctor_set(x_43, 3, x_42);
lean_inc(x_12);
x_44 = l_Lean_Syntax_node1(x_12, x_38, x_43);
lean_inc(x_12);
x_45 = l_Lean_Syntax_node2(x_12, x_35, x_37, x_44);
x_46 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__34;
x_47 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__36;
x_48 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__37;
lean_inc(x_12);
x_49 = lean_alloc_ctor(2, 2, 0);
lean_ctor_set(x_49, 0, x_12);
lean_ctor_set(x_49, 1, x_48);
lean_inc(x_12);
x_50 = l_Lean_Syntax_node1(x_12, x_47, x_49);
x_51 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__38;
lean_inc(x_12);
x_52 = lean_alloc_ctor(2, 2, 0);
lean_ctor_set(x_52, 0, x_12);
lean_ctor_set(x_52, 1, x_51);
lean_inc(x_12);
x_53 = l_Lean_Syntax_node3(x_12, x_46, x_50, x_52, x_22);
x_54 = l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__39;
lean_inc(x_12);
x_55 = lean_alloc_ctor(2, 2, 0);
lean_ctor_set(x_55, 0, x_12);
lean_ctor_set(x_55, 1, x_54);
lean_inc(x_12);
x_56 = l_Lean_Syntax_node3(x_12, x_34, x_45, x_53, x_55);
lean_inc(x_12);
x_57 = l_Lean_Syntax_node1(x_12, x_17, x_56);
lean_inc(x_12);
x_58 = l_Lean_Syntax_node2(x_12, x_28, x_33, x_57);
lean_inc(x_12);
x_59 = l_Lean_Syntax_node4(x_12, x_16, x_23, x_25, x_27, x_58);
x_60 = l_Lean_Syntax_node2(x_12, x_14, x_15, x_59);
x_61 = lean_alloc_ctor(0, 2, 0);
lean_ctor_set(x_61, 0, x_60);
lean_ctor_set(x_61, 1, x_3);
return x_61;
}
}
}
lean_object* initialize_Init(uint8_t builtin);
static bool _G_initialized = false;
LEAN_EXPORT lean_object* initialize_NotationSubmission(uint8_t builtin) {
lean_object * res;
if (_G_initialized) return lean_io_result_mk_ok(lean_box(0));
_G_initialized = true;
res = initialize_Init(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
l_termIO_x2eprintln___closed__0 = _init_l_termIO_x2eprintln___closed__0();
lean_mark_persistent(l_termIO_x2eprintln___closed__0);
l_termIO_x2eprintln___closed__1 = _init_l_termIO_x2eprintln___closed__1();
lean_mark_persistent(l_termIO_x2eprintln___closed__1);
l_termIO_x2eprintln___closed__2 = _init_l_termIO_x2eprintln___closed__2();
lean_mark_persistent(l_termIO_x2eprintln___closed__2);
l_termIO_x2eprintln___closed__3 = _init_l_termIO_x2eprintln___closed__3();
lean_mark_persistent(l_termIO_x2eprintln___closed__3);
l_termIO_x2eprintln___closed__4 = _init_l_termIO_x2eprintln___closed__4();
lean_mark_persistent(l_termIO_x2eprintln___closed__4);
l_termIO_x2eprintln = _init_l_termIO_x2eprintln();
lean_mark_persistent(l_termIO_x2eprintln);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__0 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__0();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__0);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__1 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__1();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__1);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__2 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__2();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__2);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__3 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__3();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__3);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__4 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__4();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__4);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__5 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__5();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__5);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__6 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__6();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__6);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__7 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__7();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__7);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__8 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__8();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__8);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__9 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__9();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__9);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__10 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__10();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__10);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__11 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__11();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__11);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__12 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__12();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__12);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__13 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__13();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__13);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__14 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__14();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__14);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__15 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__15();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__15);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__16 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__16();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__16);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__17 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__17();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__17);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__18 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__18();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__18);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__19 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__19();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__19);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__20 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__20();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__20);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__21 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__21();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__21);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__22 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__22();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__22);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__23 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__23();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__23);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__24 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__24();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__24);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__25 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__25();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__25);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__26 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__26();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__26);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__27 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__27();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__27);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__28 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__28();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__28);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__29 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__29();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__29);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__30 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__30();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__30);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__31 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__31();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__31);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__32 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__32();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__32);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__33 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__33();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__33);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__34 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__34();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__34);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__35 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__35();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__35);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__36 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__36();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__36);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__37 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__37();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__37);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__38 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__38();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__38);
l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__39 = _init_l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__39();
lean_mark_persistent(l___aux__NotationSubmission______macroRules__termIO_x2eprintln__1___closed__39);
return lean_io_result_mk_ok(lean_box(0));
}
#ifdef __cplusplus
}
#endif
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: Submission

Run the documented Submission script with challenge-specific values.

```c
// Lean compiler output
// Module: Proof.local.Submission
// Imports: public import Init
#include 
#if defined(__clang__)
#pragma clang diagnostic ignored "-Wunused-parameter"
#pragma clang diagnostic ignored "-Wunused-label"
#elif defined(__GNUC__) && !defined(__CLANG__)
#pragma GCC diagnostic ignored "-Wunused-parameter"
#pragma GCC diagnostic ignored "-Wunused-label"
#pragma GCC diagnostic ignored "-Wunused-but-set-variable"
#endif
#ifdef __cplusplus
extern "C" {
#endif
LEAN_EXPORT lean_object* l_entry(lean_object*);
LEAN_EXPORT lean_object* l_entry___boxed(lean_object*);
LEAN_EXPORT lean_object* l_entry(lean_object* x_1) {
_start:
{
lean_inc(x_1);
return x_1;
}
}
LEAN_EXPORT lean_object* l_entry___boxed(lean_object* x_1) {
_start:
{
lean_object* x_2; 
x_2 = l_entry(x_1);
lean_dec(x_1);
return x_2;
}
}
lean_object* initialize_Init(uint8_t builtin);
static bool _G_initialized = false;
LEAN_EXPORT lean_object* initialize_Proof_local_Submission(uint8_t builtin) {
lean_object * res;
if (_G_initialized) return lean_io_result_mk_ok(lean_box(0));
_G_initialized = true;
res = initialize_Init(builtin);
if (lean_io_result_is_error(res)) return res;
lean_dec_ref(res);
return lean_io_result_mk_ok(lean_box(0));
}
#ifdef __cplusplus
}
#endif
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TechDudie/uiuctf2026`
- Path: `Proof/local/AxiomNat.c`
- Commit: `af34dbc732bb0be0c27423b05f05b39b716808c6`
- URL: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/Proof/local/AxiomNat.c
- Source: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/Proof/local/Basic.c
- Source: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/Proof/local/NotationSubmission.c
- Source: https://github.com/TechDudie/uiuctf2026/blob/af34dbc732bb0be0c27423b05f05b39b716808c6/Proof/local/Submission.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

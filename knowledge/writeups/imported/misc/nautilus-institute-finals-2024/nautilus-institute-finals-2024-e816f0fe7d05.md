# c module

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-454830F21A138A82`
> Repository: Nautilus-Institute/finals-2024
> Original path: cloud_cache/quickjs-2019-07-09/c_module.c
> Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/cloud_cache/quickjs-2019-07-09/c_module.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Finals 2024
**Difficulty:** 

## Description

File generated automatically by the QuickJS compiler.

## Concept

File generated automatically by the QuickJS compiler.

## Objective

Use the documented c module script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- c module
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

File generated automatically by the QuickJS compiler.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: c module

Run the documented c module script with challenge-specific values.

```c
/* File generated automatically by the QuickJS compiler. */

#include "quickjs-libc.h"

const uint32_t c_module_size = 152;

const uint8_t c_module[152] = {
 0x01, 0x07, 0x28, 0x65, 0x78, 0x61, 0x6d, 0x70,
 0x6c, 0x65, 0x73, 0x2f, 0x63, 0x5f, 0x6d, 0x6f,
 0x64, 0x75, 0x6c, 0x65, 0x2e, 0x6a, 0x73, 0x10,
 0x2e, 0x2f, 0x66, 0x69, 0x62, 0x2e, 0x73, 0x6f,
 0x06, 0x66, 0x69, 0x62, 0x0e, 0x63, 0x6f, 0x6e,
 0x73, 0x6f, 0x6c, 0x65, 0x06, 0x6c, 0x6f, 0x67,
 0x16, 0x48, 0x65, 0x6c, 0x6c, 0x6f, 0x20, 0x57,
 0x6f, 0x72, 0x6c, 0x64, 0x10, 0x66, 0x69, 0x62,
 0x28, 0x31, 0x30, 0x29, 0x3d, 0x0e, 0x88, 0x03,
 0x01, 0x8a, 0x03, 0x00, 0x00, 0x01, 0x00, 0x8c,
 0x03, 0x00, 0x0d, 0x00, 0x02, 0x01, 0x9e, 0x01,
 0x00, 0x00, 0x00, 0x05, 0x01, 0x00, 0x2c, 0x00,
 0x8c, 0x03, 0x00, 0x0c, 0x38, 0xc7, 0x00, 0x00,
 0x00, 0x42, 0xc8, 0x00, 0x00, 0x00, 0x04, 0xc9,
 0x00, 0x00, 0x00, 0x27, 0x01, 0x00, 0x11, 0x38,
 0xc7, 0x00, 0x00, 0x00, 0x42, 0xc8, 0x00, 0x00,
 0x00, 0x04, 0xca, 0x00, 0x00, 0x00, 0x61, 0x00,
 0x00, 0xc2, 0x0a, 0xf4, 0x27, 0x02, 0x00, 0x2c,
 0x88, 0x03, 0x01, 0x04, 0x00, 0x00, 0x08, 0x62,
};

int main(int argc, char **argv)
{
  JSRuntime *rt;
  JSContext *ctx;
  rt = JS_NewRuntime();
  ctx = JS_NewContextRaw(rt);
  JS_AddIntrinsicBaseObjects(ctx);
  JS_AddIntrinsicEval(ctx);
  JS_AddIntrinsicStringNormalize(ctx);
  JS_AddIntrinsicRegExp(ctx);
  JS_AddIntrinsicJSON(ctx);
  JS_AddIntrinsicProxy(ctx);
  JS_AddIntrinsicMapSet(ctx);
  JS_AddIntrinsicTypedArrays(ctx);
  JS_AddIntrinsicPromise(ctx);
  js_std_add_helpers(ctx, argc, argv);
  {
    extern JSModuleDef *js_init_module_fib(JSContext *ctx, const char *name);
    js_init_module_fib(ctx, "examples/fib.so");
  }
  js_std_eval_binary(ctx, c_module, c_module_size, 0);
  js_std_loop(ctx);
  JS_FreeContext(ctx);
  JS_FreeRuntime(rt);
  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/finals-2024`
- Path: `cloud_cache/quickjs-2019-07-09/c_module.c`
- Commit: `f17456fed4ff40e6f4f1237ed4b82c242e52ec67`
- URL: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/cloud_cache/quickjs-2019-07-09/c_module.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

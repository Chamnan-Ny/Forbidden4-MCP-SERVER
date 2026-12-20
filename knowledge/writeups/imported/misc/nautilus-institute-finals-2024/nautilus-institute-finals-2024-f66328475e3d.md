# lzio

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB0B67287501FE08`
> Repository: Nautilus-Institute/finals-2024
> Original path: lazelle/src/lua/lua-5.3.5/src/lzio.c
> Source: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/lazelle/src/lua/lua-5.3.5/src/lzio.c
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Finals 2024
**Difficulty:** 

## Description

** $Id: lzio.c,v {target_ip} 2017/04/19 17:20:42 roberto Exp $
** Buffered streams
** See Copyright Notice in lua.h

## Concept

** $Id: lzio.c,v {target_ip} 2017/04/19 17:20:42 roberto Exp $
** Buffered streams
** See Copyright Notice in lua.h

## Objective

Use the documented lzio script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- lzio
- miscellaneous

## Phases

### analysis: Review the documented script

** $Id: lzio.c,v {target_ip} 2017/04/19 17:20:42 roberto Exp $
** Buffered streams
** See Copyright Notice in lua.h

**Expected:** The script's inputs and assumptions match the target.

### exploitation: lzio

Run the documented lzio script with challenge-specific values.

```c
/*
** $Id: lzio.c,v {target_ip} 2017/04/19 17:20:42 roberto Exp $
** Buffered streams
** See Copyright Notice in lua.h
*/

#define lzio_c
#define LUA_CORE

#include "lprefix.h"

#include 

#include "lua.h"

#include "llimits.h"
#include "lmem.h"
#include "lstate.h"
#include "lzio.h"

int luaZ_fill (ZIO *z) {
  size_t size;
  lua_State *L = z->L;
  const char *buff;
  lua_unlock(L);
  buff = z->reader(L, z->data, &size);
  lua_lock(L);
  if (buff == NULL || size == 0)
    return EOZ;
  z->n = size - 1;  /* discount char being returned */
  z->p = buff;
  return cast_uchar(*(z->p++));
}

void luaZ_init (lua_State *L, ZIO *z, lua_Reader reader, void *data) {
  z->L = L;
  z->reader = reader;
  z->data = data;
  z->n = 0;
  z->p = NULL;
}

/* --------------------------------------------------------------- read --- */
size_t luaZ_read (ZIO *z, void *b, size_t n) {
  while (n) {
    size_t m;
    if (z->n == 0) {  /* no bytes in buffer? */
      if (luaZ_fill(z) == EOZ)  /* try to read more */
        return n;  /* no more input; return number of missing bytes */
      else {
        z->n++;  /* luaZ_fill consumed first byte; put it back */
        z->p--;
      }
    }
    m = (n n) ? n : z->n;  /* min. between n and z->n */
    memcpy(b, z->p, m);
    z->n -= m;
    z->p += m;
    b = (char *)b + m;
    n -= m;
  }
  return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/finals-2024`
- Path: `lazelle/src/lua/lua-5.3.5/src/lzio.c`
- Commit: `f17456fed4ff40e6f4f1237ed4b82c242e52ec67`
- URL: https://github.com/Nautilus-Institute/finals-2024/blob/f17456fed4ff40e6f4f1237ed4b82c242e52ec67/lazelle/src/lua/lua-5.3.5/src/lzio.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

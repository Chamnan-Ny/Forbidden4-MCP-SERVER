# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F494F01C6A5F60E`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: rev/babyrev/src/chall.c
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/rev/babyrev/src/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

include  include  include  include  include  include  define MAX 64

## Concept

include  include  include  include  include  include  define MAX 64

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  define MAX 64

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

#define MAX 64

// Note: lowercase letters are all remapped via a fixed substitution cipher.
char flag[MAX] = "<REDACTED_FLAG>";
char input[MAX];

// A full lowercase substitution: a->q, b->w, c->e, d->r, e->t, f->y, g->u,
// h->i, i->o, j->p, k->a, l->s, m->d, n->f, o->g, p->h, q->j, r->k,
// s->l, t->z, u->x, v->c, w->v, x->b, y->n, z->m
char remap[128];

void init_remap() {
    for (int i = 0; i < 128; i++) remap[i] = i;
    // apply full lowercase mapping
    remap['a'] = 'q'; remap['b'] = 'w'; remap['c'] = 'e'; remap['d'] = 'r';
    remap['e'] = 't'; remap['f'] = 'y'; remap['g'] = 'u'; remap['h'] = 'i';
    remap['i'] = 'o'; remap['j'] = 'p'; remap['k'] = 'a'; remap['l'] = 's';
    remap['m'] = 'd'; remap['n'] = 'f'; remap['o'] = 'g'; remap['p'] = 'h';
    remap['q'] = 'j'; remap['r'] = 'k'; remap['s'] = 'l'; remap['t'] = 'z';
    remap['u'] = 'x'; remap['v'] = 'c'; remap['w'] = 'v'; remap['x'] = 'b';
    remap['y'] = 'n'; remap['z'] = 'm';
}

void sigint_handler(int sig) {
    // On Ctrl-C, reshuffle two lowercase mappings at random
    char a = 'a' + (rand() % 26);
    char b = 'a' + (rand() % 26);
    char t = remap[a]; remap[a] = remap[b]; remap[b] = t;
    write(1, "[interrupt remap]\n", 17);
}

int main() {
    srand(time(NULL));
    init_remap();
    signal(SIGINT, sigint_handler);

    printf("Enter flag: ");
    fflush(stdout);
    fgets(input, MAX, stdin);
    for (int i = 0; input[i]; i++) {
        unsigned char c = input[i];
        if (c < 128)
            input[i] = remap[c];
    }

    if (!strncmp(input, flag, strlen(flag))) {
        puts("YEEY!");
    } else {
        puts("YEET!");
    }
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `rev/babyrev/src/chall.c`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/rev/babyrev/src/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

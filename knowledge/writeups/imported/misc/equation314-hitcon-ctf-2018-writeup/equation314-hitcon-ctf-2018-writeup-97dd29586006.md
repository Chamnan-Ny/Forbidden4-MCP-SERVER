# party

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AC77AADAE8F9DAB5`
> Repository: equation314/hitcon-ctf-2018-writeup
> Original path: party/README.md
> Source: https://github.com/equation314/hitcon-ctf-2018-writeup/blob/5d82f8c3c85492cacc39663ddc2a357767ca94cb/party/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

It can be seen that there is a structure named Person created in the function 0x4014b0 test() with size 0x28, it seems to has 5 pointer members. so we can use IDA to define a structure: change some variables' type, and there seems to have some doubly linked list operations. A part of the function 0x4019a0 party() is: The first glance at the code reminds me of the dancing links, which most people may feel unfamiliar, but I have used it once to solve the Sudoku puzzles. The dancing links implement the Algorithm X to determine if there is a solution to the exact cover problem, and that's what the function 0x4019a0 party() does. Now, we can recognize the function 0x4014b0 test() as creator of da

## Concept

It can be seen that there is a structure named Person created in the function 0x4014b0 test() with size 0x28, it seems to has 5 pointer members. so we can use IDA to define a structure: change some variables' type, and there seems to have some doubly linked list operations. A part of the function 0x4019a0 party() is: The first glance at the code reminds me of the dancing links, which most people may feel unfamiliar, but I have used it once to solve the Sudoku puzzles. The dancing links implement the Algorithm X to determine if there is a solution to the exact cover problem, and that's what the function 0x4019a0 party() does. Now, we can recognize the function 0x4014b0 test() as creator of da

## Objective

Reproduce the documented solution for party and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Understand the program
- Understand the program (command 2)
- Determine the size and order of the set
- Determine the size and order of the set (command 2)

## Tools

python, pwntools

## Phases

### analysis: Understand the program

It can be seen that there is a structure named Person created in the function 0x4014b0 test() with size 0x28, it seems to has 5 pointer members. so we can use IDA to define a structure: change some variables' type, and there seems to have some doubly linked list operations. A part of the function 0x4019a0 party() is: The first glance at the code reminds me of the dancing links, which most people may feel unfamiliar, but I have used it once to solve the Sudoku puzzles. The dancing links implement

Documented artifact:
00000000 Person          struc ; (sizeof=0x28, mappedto_16)
00000000 u               dq ?                    ; offset
00000008 d               dq ?                    ; offset
00000010 l               dq ?                    ; offset
00000018 r               dq ?                    ; offset
00000020 ptr             dq ?                    ; offset
00000028 Person          ends

**Expected:** returns true.

### analysis: Understand the program (command 2)

It can be seen that there is a structure named Person created in the function 0x4014b0 test() with size 0x28, it seems to has 5 pointer members. so we can use IDA to define a structure: change some variables' type, and there seems to have some doubly linked list operations. A part of the function 0x4019a0 party() is: The first glance at the code reminds me of the dancing links, which most people may feel unfamiliar, but I have used it once to solve the Sudoku puzzles. The dancing links implement

```c
v4 = v2->d;
do
{
    if ( v3->ptr ptr )
        v4 = v3;
    v3 = v3->d;
}
while ( v3 != v2 );
v4->u->d = v4->d;
v4->d->u = v4->u;
for ( i = v4->r; i != v4; i = i->r )
{
    for ( j = i->d; j != i; j = j->d )
    {
        j->l->r = j->r;
        j->r->l = j->l;
        --j->ptr->ptr;
    }
}
v7 = v4->r;
```

**Expected:** returns true.

### analysis: Determine the size and order of the set

First let's look at function 0x4010f0 hash(). For the first step, the function does the same thing as: By dividing the value 0xf6bb10ed6 by 1, 2, 3, ..., etc., the array before compression can be restored, which is [10, 8, 3, 2, 5, 5, 6, 0, 1, 2, 2, 1, 0, 0] with length 14. The elements in this array means, for example the first element 10 indicate that there are totally 10 elements less than the first element starting from the second. From this we are able to obtain the order of the set [10, 8,

```c
signed __int64 __fastcall hash(__int64 a1)
{
  unsigned int v1; // eax
  signed __int64 v2; // rcx MAPDST
  __int64 v3; // r13
  __int64 v4; // r14
  signed __int64 v5; // rdx
  int v6; // ebp
  signed __int64 v7; // rbx
  int v8; // er12
  signed __int64 result; // rax
  signed __int64 v10; // [rsp+8h] [rbp-50h]
  signed __int64 v12; // [rsp+18h] [rbp-40h]
  signed __int64 v13; // [rsp+20h] [rbp-38h]

  v1 = std::vector>::size(a1);
  if ( v1 >::operator[](a1, v4);
        v6 += v8 > *std::vector>::operator[](a1, v7++);
      }
      while ( v3 != v7 );
    }
    result = (v2 - v4) * v13 + v6;
    ++v10;
    ++v4;
    v5 = result;
  }
  while ( v12 != v3 );
  return result;
}
```

### analysis: Determine the size and order of the set (command 2)

First let's look at function 0x4010f0 hash(). For the first step, the function does the same thing as: By dividing the value 0xf6bb10ed6 by 1, 2, 3, ..., etc., the array before compression can be restored, which is [10, 8, 3, 2, 5, 5, 6, 0, 1, 2, 2, 1, 0, 0] with length 14. The elements in this array means, for example the first element 10 indicate that there are totally 10 elements less than the first element starting from the second. From this we are able to obtain the order of the set [10, 8,

Documented artifact:
v1 = a1.size();
result = 0;
for (i = 0; i  a2[j];
    result = (v1 - i) * result + v6;
}
return result;

### exploitation: Find one solution by bruteforce

Next step is to find one set that satisfies the condition 2, though it may not satisfies the condition 3. First consider how to find a valid set with size 15 that can pass 0x401310 test(). There are totally $\binom{37}{15} \approx 9 \times 10^9$ possible sets, it's not too many. But checking if a set is valid needs to run DLX algorithm, which is time consuming. Notice that the size of valid set is 15, and all rows of the matrix have 3 elements, therefore the solution must consist of 5 rows. One

Documented artifact:
typedef unsigned long long ll;
const unsigned int P = 400000007u;
unordered_map occurred;
ll h[P];

void work_on_a_valid_set(ll vset)
{
    for (ll tmp = vset; tmp;)
    {
        ll lowbit = tmp & -tmp;
        ll core = vset - lowbit;
        tmp -= lowbit;
        if (((h[core % P] |= lowbit) | core) == (1ll << 37) - 1)
        {
            if (occurred[core])
                continue;
            occurred[core] = true;
            print_bin(core);
        }
    }
}

void product_all_valid_set()
{
    // ...
}

### analysis: Find the finally set by iteration

Now we have obtained a set satisfying condition 2, and further adjustment is required in order to make it satisfy condition 3. Consider that when a set does not satisfy condition 3, removal of any single element followed by the addition of a smaller one will still result in satisfiction of condition 2. Notice that this transform is one-way. Thus as we transform a set multiple times, it will finally reach a limit rather than come back, and then we get the set we need. The above can be achieved by

```python
from pwn import *

STR = 'oidn1be8!kasgm2q5jwplz7rhvy094xfu6t3c'
ORDER = [10, 8, 3, 2, 7, 9, 12, 0, 4, 6, 11, 5, 1, 13]

context.log_level = 'error'

def check_2(flag):
    p = process(['./party_patched', flag])
    data = p.recvall()
    p.close()
    return 'hitcon' in data

def check_3(flag):
    p = process(['./party-<REDACTED_HASH>', flag])
    data = p.recvall()
    p.close()
    if 'hitcon' in data:
        print(data)

def str2set(str):
    return [STR.find(c) for c in str]

def set2str(set):
    tmp = ''
    for j in range(37):
        if j in set:
            tmp += STR[j]
    res = ''
    for j in range(len(tmp)):
        res += tmp[ORDER[j]]
    return res

def transform(flag):
    a = str2set(flag)
    for i in range(37):
        if i in a:
            b = filter(lambda j: j != i, a)
            for j in range(i):
                if j not in a:
                    flag = set2str(b + [j])
                    if check_2(flag):
                        return flag
    return None

if __name__ == '__main__':
    flag = '645q9f3ozytrac'
    while True:
        f = transform(flag)
        print(flag, f)
        if f:
            flag = f
        else:
            check_3(flag)
            break

# <REDACTED_FLAG>
```

## Source

- Repository: `equation314/hitcon-ctf-2018-writeup`
- Path: `party/README.md`
- Commit: `5d82f8c3c85492cacc39663ddc2a357767ca94cb`
- URL: https://github.com/equation314/hitcon-ctf-2018-writeup/blob/5d82f8c3c85492cacc39663ddc2a357767ca94cb/party/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

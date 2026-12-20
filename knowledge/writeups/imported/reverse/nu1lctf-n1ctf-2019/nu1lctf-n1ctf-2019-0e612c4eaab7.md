# Lost in deep writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8A4FE35E112BBAE6`
> Repository: Nu1LCTF/n1ctf-2019
> Original path: RE/lost_in_the_deep/README.md
> Source: https://github.com/Nu1LCTF/n1ctf-2019/blob/1e6876d34a3150e5a86d47447d7ce134001dd10e/RE/lost_in_the_deep/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** N 1 CTF 2019
**Difficulty:** 

## Description

This is a challenge of Golang exe reversing. It's easy to recover symbol from a ELF file with well known golang_loader_assist.py but it doesn't work on PE files. But it's still possible to recover functions names from PE files with some tools like https://github.com/sibears/IDAGolangHelper or write one yourself. You can also solve this challenge without recovering function names, but maybe a bit painful.

## Concept

This is a challenge of Golang exe reversing. It's easy to recover symbol from a ELF file with well known golang_loader_assist.py but it doesn't work on PE files. But it's still possible to recover functions names from PE files with some tools like https://github.com/sibears/IDAGolangHelper or write one yourself. You can also solve this challenge without recovering function names, but maybe a bit painful.

## Objective

Reproduce the documented solution for Lost in deep writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Function name recovering
- dec function
- check logic
- check logic (command 2)

## Tools

python, pwntools, file

## Phases

### exploitation: Function name recovering

This article introduces how to recover symbol in go ELF binary. And the different between ELF and PE is that some segments like .gopclntab is merged into .rdata, so the script can't work directly but we can still find it manully. You can compare an ELF file to a PE file to find the difference. I wrote a simple one for this challenge:

```python
import re
st = 0x54e870 # manully find out the boundary
ed = 0x5e0900
func_st = 0x401000
func_ed = 0x4e0000
func_addr = -1
lst_func = -1
func_name = ''
func_list = []
while st  func_st and x  0x50:
            s = get_strlit_contents(st)
            if s != None and len(s) > 4 and '.' in s:
                s = re.sub('[^a-zA-Z0-9]', '_', s)
                succ = add_func(func_addr)
                print 'make function %s at 0x%x : %d' % (s, func_addr, succ)
                if not s in func_list:
                    idc.MakeName(func_addr, s)
                func_list.append(s)
                func_addr = -1
    st += 8
```

### analysis: dec function

In main_my_server, our input is passed through main_dec function, inside is a simple base64 decode with custom alphabet, where the alphabet is encrypted with rc4. You can dump the alphabet or decrypt with key This is not the key where itself is RC4ed for 1024 times before finally get used: AiHheGuklOxE5wz+WS9JLZRY7FXnyV0jCQP/Kf3d4BqTr8MmUta6NbpIov2cDgs1 After that, check function is called, you will get different response depending on return value:

**Expected:** 0: n
1: flag1
2: flag1+flag2

### analysis: check logic

More on the while loop, we can recover a struct like this: First, flags are cleared at the beginning of check: There's some checks on index number: Next, if node.flag == false, the check will fail as well. Otherwise, node.a and node.b will be added up like this: tot_a >= 1050 and tot_b <= 233 Meaning this is actually a knapsack problem on a tree where a is value and b is weight. To get the first flag, your total value just needs to reach 580, which could be done manually. You can dump those node

```go
type node struct {
	a         int
	b         int
	flag      bool
	p         *node
}
```

### analysis: check logic (command 2)

More on the while loop, we can recover a struct like this: First, flags are cleared at the beginning of check: There's some checks on index number: Next, if node.flag == false, the check will fail as well. Otherwise, node.a and node.b will be added up like this: tot_a >= 1050 and tot_b <= 233 Meaning this is actually a knapsack problem on a tree where a is value and b is weight. To get the first flag, your total value just needs to reach 580, which could be done manually. You can dump those node

```cpp
for ( i = 0i64; i flag = 0;
```

### analysis: check logic (command 3)

More on the while loop, we can recover a struct like this: First, flags are cleared at the beginning of check: There's some checks on index number: Next, if node.flag == false, the check will fail as well. Otherwise, node.a and node.b will be added up like this: tot_a >= 1050 and tot_b <= 233 Meaning this is actually a knapsack problem on a tree where a is value and b is weight. To get the first flag, your total value just needs to reach 580, which could be done manually. You can dump those node

```cpp
if ( idx == -1 || idx >= 100 || (!idx ? false : (idx <= lst_idx) ) )
    {
        fail;
    }
```

### exploitation: Solution 1

To get flag2, you can just solve the knapsack problem with dynamic programming or just brute force. Here is a example with dp:

```python
arr=[[6,82,-1],[31,46,1],[40,53,1],[10,15,1],[18,2,1],[22,51,2],[22,54,2],[16,14,2],[36,1,4],[17,43,4],[6,86,4],[8,46,4],[34,47,4],[17,99,5],[50,75,5],[41,54,6],[2,6,6],[34,30,8],[33,56,8],[11,79,8],[23,44,8],[43,26,9],[1,25,9],[48,82,9],[2,4,11],[3,16,11],[15,92,11],[32,82,12],[8,54,12],[48,71,12],[44,98,16],[2,71,17],[8,49,17],[29,19,17],[29,15,17],[50,61,17],[5,100,18],[22,65,19],[20,13,21],[27,14,22],[28,72,22],[45,46,22],[13,71,23],[39,59,23],[17,84,24],[4,26,27],[34,11,28],[17,19,28],[40,74,28],[11,36,29],[32,79,32],[50,45,32],[21,81,33],[17,7,33],[28,54,33],[28,59,33],[6,99,36],[26,4,36],[25,16,36],[3,35,36],[36,40,39],[19,35,39],[13,19,40],[34,85,41],[4,18,42],[43,31,44],[43,8,45],[22,29,46],[21,20,48],[7,12,49],[41,73,52],[34,9,54],[36,100,56],[39,86,56],[41,24,57],[27,24,57],[16,19,57],[28,84,59],[20,10,59],[37,99,61],[8,97,64],[37,49,67],[10,22,70],[46,93,70],[5,99,71],[44,45,72],[3,86,74],[24,64,75],[11,91,76],[12,86,76],[25,66,76],[15,59,77],[42,19,78],[11,20,82],[33,70,90],[34,58,91],[14,37,92],[1,82,92],[9,39,94],[25,95,94]]

cnt = len(arr)
m=233
children=[[] for i in range(cnt)]
w=[]
v=[]
root = 0
for i in range(cnt):
	l = arr[i]
	w.append(l[0])
	v.append(l[1])
	if l[2] != -1:
		children[l[2]-1].append(i)
	else:
		root = i

f = [[0 for j in range(m+1)] for i in range(cnt)]
sol = [[[] for j in range(m+1)] for i in range(cnt)]

def dfs(cur):
	for child in children[cur]:
		dfs(child)
		for j in range(m-w[cur], -1, -1):
			max_idx = -1
			val_list = []
			for k in range(j+1):
				if f[cur][j - k] + f[child][k] > f[cur][j]:
					f[cur][j] = f[cur][j - k] + f[child][k]
					sol[cur][j] = sol[cur][j - k] + sol[child][k][:]
	
	for i in range(m, w[cur]-1, -1):
		f[cur][i] = f[cur][i - w[cur]] + v[cur]
		sol[cur][i] = sol[cur][i - w[cur]][:]
		sol[cur][i].append(cur)

	for i in range(w[cur]):
		f[cur][i] = 0

dfs(root)
print f[root][m]
sol[root][m].sort()
print sol[root][m]
tot_v_ = 0
tot_w_ = 0
for i in sol[root][m]:
	tot_v_ += v[i]
	tot_w_ += w[i]
print 'v: %d w: %d'%(tot_v_, tot_w_)
```

### exploitation: Solution 2

There is also a race condition in server's logic. There's no concurrent lock in check function, and nodes' flag are modified inside it. There is also a long time interval between flags are cleaned and flags are checked when decrypting the base64 table with 1024 rounds RC4, which makes race condition easy to exploit. So we want to find a timing that in one connection, we choose an node to make its flag true and then in another connection we choose its child so that we don't need to choose itself

```python
from pwn import *
import thread
import time

context.log_level = 'debug'
addr = '127.0.0.1'
port = 30754

while 1:
    conn0 = remote(addr, port)
    conn = remote(addr, port)
    
    conn0.sendline('5h5onKKf+doEhA==') # [0,3,8,23,44,66,81,93,98,99]
    conn.sendline('5hSKHUU=') # [0,4,13,98,99]

    x = conn.recvall()
    if 'N1CTF' in x:
        print x
        exit(0)
    conn.close()
    conn0.close()
```

## Source

- Repository: `Nu1LCTF/n1ctf-2019`
- Path: `RE/lost_in_the_deep/README.md`
- Commit: `1e6876d34a3150e5a86d47447d7ce134001dd10e`
- URL: https://github.com/Nu1LCTF/n1ctf-2019/blob/1e6876d34a3150e5a86d47447d7ce134001dd10e/RE/lost_in_the_deep/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# rand 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51B128DACF6E16CB`
> Repository: p4-team/ctf
> Original path: 2016-03-12-0ctf/rand_2/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/rand_2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2016 03 12 0 CTF
**Difficulty:** 

## Description

ENG PL Page uses rand() to generate random numbers. One is printed at the start of the script. Five next is stored and only md5 hash is returned. Flag is displayed after we submit five unknown (for us numbers). The seed has only 32 bit. Given enough CPU power we can exhaust a lot of this space. It also helps to try several rand() outputs at once - we need just one correct solution. To generate seeds producing given rand() output C program is used: PL version Stronka używa funckcji rand() do generowania liczb. Pierwsza jest wypisywana przy starcie skryptu. Pięć następnych jest zapisywanych a zwracany jest tylko hasz md5. Flaga zostanie nam ujawniona gdy podamy te pięć nieznanych nam liczb. Zi

## Concept

ENG PL Page uses rand() to generate random numbers. One is printed at the start of the script. Five next is stored and only md5 hash is returned. Flag is displayed after we submit five unknown (for us numbers). The seed has only 32 bit. Given enough CPU power we can exhaust a lot of this space. It also helps to try several rand() outputs at once - we need just one correct solution. To generate seeds producing given rand() output C program is used: PL version Stronka używa funckcji rand() do generowania liczb. Pierwsza jest wypisywana przy starcie skryptu. Pięć następnych jest zapisywanych a zwracany jest tylko hasz md5. Flaga zostanie nam ujawniona gdy podamy te pięć nieznanych nam liczb. Zi

## Objective

Reproduce the documented solution for rand 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- rand2 (Web, 2p)
- rand2 (Web, 2p) (command 2)
- rand2 (Web, 2p) (command 3)

## Tools

python

## Phases

### analysis: rand2 (Web, 2p)

ENG PL Page uses rand() to generate random numbers. One is printed at the start of the script. Five next is stored and only md5 hash is returned. Flag is displayed after we submit five unknown (for us numbers). The seed has only 32 bit. Given enough CPU power we can exhaust a lot of this space. It also helps to try several rand() outputs at once - we need just one correct solution. To generate seeds producing given rand() output C program is used: PL version Stronka używa funckcji rand() do gene

```cpp
static unsigned int rnd(unsigned int seed) {
	srand(seed);
	return rand();
}

int main(int argc, char*argv[]) {
	int n[100];
	for(int i=0;i<argc-1;i++) {
		n[i]=atoi(argv[i+1]);
	}
	int skip = !!fork() + 2*(!!fork());
	for (uint32_t i=skip;i!=INT_MAX;i+=4) {
		int x = rnd(i);
		for(int j=0;j<argc-1;j++) {
			if(n[j] == x) {
				printf("%d %d\n", j, i);
				fflush(stdout);
			}
		}
	}
}
```

**Expected:** returned.

### analysis: rand2 (Web, 2p) (command 2)

ENG PL Page uses rand() to generate random numbers. One is printed at the start of the script. Five next is stored and only md5 hash is returned. Flag is displayed after we submit five unknown (for us numbers). The seed has only 32 bit. Given enough CPU power we can exhaust a lot of this space. It also helps to try several rand() outputs at once - we need just one correct solution. To generate seeds producing given rand() output C program is used: PL version Stronka używa funckcji rand() do gene

**Expected:** returned.

### analysis: rand2 (Web, 2p) (command 3)

ENG PL Page uses rand() to generate random numbers. One is printed at the start of the script. Five next is stored and only md5 hash is returned. Flag is displayed after we submit five unknown (for us numbers). The seed has only 32 bit. Given enough CPU power we can exhaust a lot of this space. It also helps to try several rand() outputs at once - we need just one correct solution. To generate seeds producing given rand() output C program is used: PL version Stronka używa funckcji rand() do gene

```python
import requests
import subprocess

url = "http://{target_ip}:8888/"
N = 8

session = [None] * N;
rands = [None] * N
hashes = [None] * N

for i in xrange(len(session)):
	session[i] = requests.session()
	p = session[i].get(url+"?go")
	md5 = p.text[len(p.text)-32:]
	r = p.text[:len(p.text)-32]
	rands[i] = r
	hashes[i] = md5
	print i, r, md5

proc = subprocess.Popen(["./a.out"]+rands, stdout=subprocess.PIPE)
for output in iter(proc.stdout.readline,''):
	print output
	i,s = output.split(" ")
	r_output = subprocess.Popen(["php", "rand.php", s], stdout=subprocess.PIPE).communicate()[0]
	g_rand,g_hash,g_d,_ = r_output.split("\n")
	print hashes[int(i)], g_hash
	if hashes[int(i)] == g_hash:
		print g_d
		print session[int(i)].get(url+"?"+g_d).text
		proc.kill()
		break
```

**Expected:** returned.

## Source

- Repository: `p4-team/ctf`
- Path: `2016-03-12-0ctf/rand_2/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/rand_2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

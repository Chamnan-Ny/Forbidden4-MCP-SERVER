# WACON 2022 randomware 풀이

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AC77810EDD740F4E`
> Repository: url/sehwa-github-io-6bbd0400ef
> Original path: https://sehwa.github.io/ctf/2023/06/13/wacon-2022-randomware-writeup.html
> Source: https://sehwa.github.io/ctf/2023/06/13/wacon-2022-randomware-writeup.html
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Wacon 2022 Randomware Writeup.html
**Difficulty:** 

## Description

암호화된 파일들과 랜섬웨어류의 바이너리 하나가 주어진다. 암호화된 파일 리스트는 아래와 같다.

## Concept

주어진 바이너리는 단순히 특정 디렉토리 내의 파일들을 모두 암호화하는 역할을 한다. 이 문제의 핵심은, 랜덤 값을 기반으로 암호화를 진행하는데 이 랜덤 값 생성 함수가 바이너리 내에 구현되어 있다. 따라서 복호화를 위해서는 우선 이 랜덤 함수를 분석하여 크랙해야 한다.

## Objective

Reproduce the documented solution for WACON 2022 randomware 풀이 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Cracking Random Function
- 1. Cracking Random Function (command 2)
- 1. Cracking Random Function (command 3)
- 2. Decrypt

## Tools

python, radare2

## Phases

### analysis: 1. Cracking Random Function

랜덤 함수는 sub_404FE0 으로, 코드는 아래와 같다. https://sehwa.github.io/assets/img/posts/2/1.jpg 먼저 이 코드의 동작을 분석해서 좀 더 보기 쉽게 코드를 재작성해보면 대략 아래와 같이 만들 수 있다. 위의 루프는 예전에 다른 CTF 들에서도 여러 번 봤던 형태로, 그냥 두 정수의 곱셈 연산이다. 따라서 더 깔끔하게 작성하면 아래와 같다. 이렇게 보면 이 랜덤 함수가 LCG 라는 것을 명확하게 알 수 있다. 즉 문제를 풀기 위해서는 우선 LCG 를 크랙해야 한다. LCG 크랙은 해본 적이 없었기 때문에 검색을 해본 결과 이 사이트를 찾을 수 있었다. 해당 사이트에서는 LCG 크랙에 대해 완벽하게 설명하고 있다. 실제로 샘플 데이터를 만들어서 테스트를 해보면 크랙이 되는 것을 볼 수 있다. 그러나 위 사이트의 내용대로 바로 크랙을 할 수는 없는데, 한 가지 문제가 있다. 우선 위 함수에서 쓰이는, LCG 에 필요한 변수들의 초기값을 설

```python
def
 
random
():

    
global
 
p
,
 
rnd1
,
 
rnd2
,
 
rnd3

    
result
 
=
 
0

    
t1
 
=
 
rnd3

    
t2
 
=
 
rnd2

    
while
 
True
:

        
if
 
(
t2
 
&
 
1
)
 
==
 
1
:

            
result
 
=
 
(
result
 
+
 
t1
)
 
%
 
p

        
t1
 
=
 
(
t1
 
*
 
2
)
 
%
 
p

        
t2
 
>>=
 
1

        
if
 
t2
 
==
 
0
:
 
break

    
rnd3
 
=
 
(
rnd1
 
+
 
result
)
 
%
 
p

    
return
 
rnd3
```

**Expected:** lcg() - 1번째 파일
lcg() - ?
lcg() - ?
lcg() - ?
lcg() - 2번째 파일
lcg() - ?
lcg() - ?
lcg() - ?
lcg() - 3번째 파일
lcg() - ?
lcg() - ?
lcg() - ?
lcg() - 4번째 파일
lcg() - ?
lcg() - ?
lcg() - ?
...
p
 
=
 
0x462e17e9d5ab3b00a46adbff9d35f73d

s0
 
=
 
0x3a82ca5851a6dd7b3eee35341dd57b88

s4
 
=
 
0x3ed6df7991dbe7886265daf32a27dc6c

s8
 
=
 
0x43c60e89bd061454e47b8d70b61f6d02

print
(
get_a
([
s0
,
 
s4
,
 
s8
],
 
p
))
...
p
 
=
 
0x462e17e9d5ab3b00a46adbff9d35f73d

m
 
=
 
0x1c10d5647739358244cf60daaff7a8d1

s0
 
=
 
0x3a82ca5851a6dd7b3eee35341dd57b88

s4
 
=
 
0x3ed6df7991dbe7886265daf32a27dc6c

s8
 
=
 
0x43c60e89bd061454e47b8d70b61f6d02

print
((
s4
 
-
 
(
s0
 
*
 
(
m
 
**
 
4
)))
 
*
 
modinv
(
m
 
**
 
3
 
+
 
m
 
**
 
2
 
+
 
m
 
+
 
1
,
 
p
)
 
%
 
p
)
...
p
 
=
 
0x462e17e9d5ab3b00a46adbff9d35f73d

m
 
=
 
0x1c10d5647739358244cf60daaff7a8d1

a
 
=
 
0xa32ed02038c95b44a1a0009b

s0
 
=
 
0x3a82ca5851a6dd7b3eee35341dd57b88

### analysis: 1. Cracking Random Function (command 2)

랜덤 함수는 sub_404FE0 으로, 코드는 아래와 같다. https://sehwa.github.io/assets/img/posts/2/1.jpg 먼저 이 코드의 동작을 분석해서 좀 더 보기 쉽게 코드를 재작성해보면 대략 아래와 같이 만들 수 있다. 위의 루프는 예전에 다른 CTF 들에서도 여러 번 봤던 형태로, 그냥 두 정수의 곱셈 연산이다. 따라서 더 깔끔하게 작성하면 아래와 같다. 이렇게 보면 이 랜덤 함수가 LCG 라는 것을 명확하게 알 수 있다. 즉 문제를 풀기 위해서는 우선 LCG 를 크랙해야 한다. LCG 크랙은 해본 적이 없었기 때문에 검색을 해본 결과 이 사이트를 찾을 수 있었다. 해당 사이트에서는 LCG 크랙에 대해 완벽하게 설명하고 있다. 실제로 샘플 데이터를 만들어서 테스트를 해보면 크랙이 되는 것을 볼 수 있다. 그러나 위 사이트의 내용대로 바로 크랙을 할 수는 없는데, 한 가지 문제가 있다. 우선 위 함수에서 쓰이는, LCG 에 필요한 변수들의 초기값을 설

```python
def
 
random
():

    
global
 
p
,
 
rnd1
,
 
rnd2
,
 
rnd3

    
rnd3
 
=
 
rnd1
 
+
 
((
rnd2
 
*
 
rnd3
)
 
%
 
p
)

    
return
 
rnd3
```

**Expected:** lcg() - 1번째 파일
lcg() - ?
lcg() - ?
lcg() - ?
lcg() - 2번째 파일
lcg() - ?
lcg() - ?
lcg() - ?
lcg() - 3번째 파일
lcg() - ?
lcg() - ?
lcg() - ?
lcg() - 4번째 파일
lcg() - ?
lcg() - ?
lcg() - ?
...
p
 
=
 
0x462e17e9d5ab3b00a46adbff9d35f73d

s0
 
=
 
0x3a82ca5851a6dd7b3eee35341dd57b88

s4
 
=
 
0x3ed6df7991dbe7886265daf32a27dc6c

s8
 
=
 
0x43c60e89bd061454e47b8d70b61f6d02

print
(
get_a
([
s0
,
 
s4
,
 
s8
],
 
p
))
...
p
 
=
 
0x462e17e9d5ab3b00a46adbff9d35f73d

m
 
=
 
0x1c10d5647739358244cf60daaff7a8d1

s0
 
=
 
0x3a82ca5851a6dd7b3eee35341dd57b88

s4
 
=
 
0x3ed6df7991dbe7886265daf32a27dc6c

s8
 
=
 
0x43c60e89bd061454e47b8d70b61f6d02

print
((
s4
 
-
 
(
s0
 
*
 
(
m
 
**
 
4
)))
 
*
 
modinv
(
m
 
**
 
3
 
+
 
m
 
**
 
2
 
+
 
m
 
+
 
1
,
 
p
)
 
%
 
p
)
...
p
 
=
 
0x462e17e9d5ab3b00a46adbff9d35f73d

m
 
=
 
0x1c10d5647739358244cf60daaff7a8d1

a
 
=
 
0xa32ed02038c95b44a1a0009b

s0
 
=
 
0x3a82ca5851a6dd7b3eee35341dd57b88

### analysis: 1. Cracking Random Function (command 3)

랜덤 함수는 sub_404FE0 으로, 코드는 아래와 같다. https://sehwa.github.io/assets/img/posts/2/1.jpg 먼저 이 코드의 동작을 분석해서 좀 더 보기 쉽게 코드를 재작성해보면 대략 아래와 같이 만들 수 있다. 위의 루프는 예전에 다른 CTF 들에서도 여러 번 봤던 형태로, 그냥 두 정수의 곱셈 연산이다. 따라서 더 깔끔하게 작성하면 아래와 같다. 이렇게 보면 이 랜덤 함수가 LCG 라는 것을 명확하게 알 수 있다. 즉 문제를 풀기 위해서는 우선 LCG 를 크랙해야 한다. LCG 크랙은 해본 적이 없었기 때문에 검색을 해본 결과 이 사이트를 찾을 수 있었다. 해당 사이트에서는 LCG 크랙에 대해 완벽하게 설명하고 있다. 실제로 샘플 데이터를 만들어서 테스트를 해보면 크랙이 되는 것을 볼 수 있다. 그러나 위 사이트의 내용대로 바로 크랙을 할 수는 없는데, 한 가지 문제가 있다. 우선 위 함수에서 쓰이는, LCG 에 필요한 변수들의 초기값을 설

```python
def
 
egcd
(
a
,
 
b
):

    
if
 
a
 
==
 
0
:

        
return
 
(
b
,
 
0
,
 
1
)

    
else
:

        
g
,
 
x
,
 
y
 
=
 
egcd
(
b
 
%
 
a
,
 
a
)

        
return
 
(
g
,
 
y
 
-
 
(
b
 
//
 
a
)
 
*
 
x
,
 
x
)

def
 
modinv
(
b
,
 
n
):

    
g
,
 
x
,
 
_
 
=
 
egcd
(
b
,
 
n
)

    
if
 
g
 
==
 
1
:

        
return
 
x
 
%
 
n

def
 
get_a
(
states
,
 
modulus
):

    
a
 
=
 
(
states
[
2
]
 
-
 
states
[
1
])
 
*
 
modinv
(
states
[
1
]
 
-
 
states
[
0
],
 
modulus
)
 
%
 
modulus

    
return
 
a
```

**Expected:** lcg() - 1번째 파일
lcg() - ?
lcg() - ?
lcg() - ?
lcg() - 2번째 파일
lcg() - ?
lcg() - ?
lcg() - ?
lcg() - 3번째 파일
lcg() - ?
lcg() - ?
lcg() - ?
lcg() - 4번째 파일
lcg() - ?
lcg() - ?
lcg() - ?
...
p
 
=
 
0x462e17e9d5ab3b00a46adbff9d35f73d

s0
 
=
 
0x3a82ca5851a6dd7b3eee35341dd57b88

s4
 
=
 
0x3ed6df7991dbe7886265daf32a27dc6c

s8
 
=
 
0x43c60e89bd061454e47b8d70b61f6d02

print
(
get_a
([
s0
,
 
s4
,
 
s8
],
 
p
))
...
p
 
=
 
0x462e17e9d5ab3b00a46adbff9d35f73d

m
 
=
 
0x1c10d5647739358244cf60daaff7a8d1

s0
 
=
 
0x3a82ca5851a6dd7b3eee35341dd57b88

s4
 
=
 
0x3ed6df7991dbe7886265daf32a27dc6c

s8
 
=
 
0x43c60e89bd061454e47b8d70b61f6d02

print
((
s4
 
-
 
(
s0
 
*
 
(
m
 
**
 
4
)))
 
*
 
modinv
(
m
 
**
 
3
 
+
 
m
 
**
 
2
 
+
 
m
 
+
 
1
,
 
p
)
 
%
 
p
)
...
p
 
=
 
0x462e17e9d5ab3b00a46adbff9d35f73d

m
 
=
 
0x1c10d5647739358244cf60daaff7a8d1

a
 
=
 
0xa32ed02038c95b44a1a0009b

s0
 
=
 
0x3a82ca5851a6dd7b3eee35341dd57b88

### exploitation: 2. Decrypt

이제 랜덤 함수를 크랙했으니 남은 것은 암호화 루틴을 분석해서 복호화를 하는 것이다. 위에도 첨부한 이미지를 다시 보면 아래와 같다. https://sehwa.github.io/assets/img/posts/2/4.jpg 여기서 암호화에 관련된 함수는 sub_404BD0 과 sub_404CC0 이다. 먼저 sub_404BD0 함수를 보자. https://sehwa.github.io/assets/img/posts/2/6.jpg 위를 보면 시그니처 값으로 보이는 0xB7E15163 과 0x61C88647 등의 값들이 있다. 이 값을 구글링해보면 아래와 같은 결과를 볼 수 있다. https://sehwa.github.io/assets/img/posts/2/7.jpg 물론 검색할때마다 순서는 매번 다르겠지만, CTF 당시에 검색했을 때는 위와 같이 제일 위에 RC5 가 나왔었다. 그리고 실제로 이 값은 RC5 암호화의 키 생성에서 쓰인다. 그래서 여기서 쓰이는 암호화가 RC5 라고 추측을

```c
#include
 

int
 
main
()

{

        
unsigned
 
char
 
k
[
20
]
 
=
 
{
 
0
,
 
};

        
unsigned
 
char
 
pt
[
20
]
 
=
 
"aaaaaaaaaaaaaaaa"
;

        
symmetric_key
 
skey
;

        
rc5_setup
(
k
,
 
16
,
 
21
,
 
&
skey
);

        
for
 
(
int
 
i
 
=
 
0
;
 
i
 
<
 
44
;
 
i
++
)

                
printf
(
"0x%08X, "
,
 
skey
.
rc5
.
K
[
i
]);

        
return
 
0
;

}
```

**Expected:** for i = 1 to r do
	{
		t = (B * (2B + 1)) <<< lg w
		u = (D * (2D + 1)) <<< lg w
		A = ((A ^ t) <<< u) + S[2i]
		C = ((C ^ u) <<< t) + S[2i + 1] 
		(A, B, C, D)  =  (B, C, D, A)
	}

### exploitation: 2. Decrypt (command 2)

이제 랜덤 함수를 크랙했으니 남은 것은 암호화 루틴을 분석해서 복호화를 하는 것이다. 위에도 첨부한 이미지를 다시 보면 아래와 같다. https://sehwa.github.io/assets/img/posts/2/4.jpg 여기서 암호화에 관련된 함수는 sub_404BD0 과 sub_404CC0 이다. 먼저 sub_404BD0 함수를 보자. https://sehwa.github.io/assets/img/posts/2/6.jpg 위를 보면 시그니처 값으로 보이는 0xB7E15163 과 0x61C88647 등의 값들이 있다. 이 값을 구글링해보면 아래와 같은 결과를 볼 수 있다. https://sehwa.github.io/assets/img/posts/2/7.jpg 물론 검색할때마다 순서는 매번 다르겠지만, CTF 당시에 검색했을 때는 위와 같이 제일 위에 RC5 가 나왔었다. 그리고 실제로 이 값은 RC5 암호화의 키 생성에서 쓰인다. 그래서 여기서 쓰이는 암호화가 RC5 라고 추측을

```python
def
 
ROL
(
data
,
 
shift
,
 
size
=
32
):

    
shift
 
%=
 
size

    
remains
 
=
 
data
 
>>
 
(
size
 
-
 
shift
)

    
body
 
=
 
(
data
 
>
 
shift

    
remains
 
=
 
(
data
 
>
 
27
)
 
+
 
key
[
i
 
*
 
2
 
+
 
1
])
 
%
 
(
2
 
**
 
32
)

        
D
 
=
 
(
ROL
(
A
 
^
 
ROL
(
t1
,
 
5
),
 
t2
 
>>
 
27
)
 
+
 
key
[
i
 
*
 
2
])
 
%
 
(
2
 
**
 
32
)

        
A
 
=
 
tC

    
print
(
hex
((
key
[
42
]
 
+
 
A
)
 
%
 
(
2
 
**
 
32
)))

    
print
(
hex
(
C
))

    
print
(
hex
((
key
[
43
]
 
+
 
tD
)
 
%
```

**Expected:** for i = 1 to r do
	{
		t = (B * (2B + 1)) <<< lg w
		u = (D * (2D + 1)) <<< lg w
		A = ((A ^ t) <<< u) + S[2i]
		C = ((C ^ u) <<< t) + S[2i + 1] 
		(A, B, C, D)  =  (B, C, D, A)
	}

### exploitation: 2. Decrypt (command 3)

이제 랜덤 함수를 크랙했으니 남은 것은 암호화 루틴을 분석해서 복호화를 하는 것이다. 위에도 첨부한 이미지를 다시 보면 아래와 같다. https://sehwa.github.io/assets/img/posts/2/4.jpg 여기서 암호화에 관련된 함수는 sub_404BD0 과 sub_404CC0 이다. 먼저 sub_404BD0 함수를 보자. https://sehwa.github.io/assets/img/posts/2/6.jpg 위를 보면 시그니처 값으로 보이는 0xB7E15163 과 0x61C88647 등의 값들이 있다. 이 값을 구글링해보면 아래와 같은 결과를 볼 수 있다. https://sehwa.github.io/assets/img/posts/2/7.jpg 물론 검색할때마다 순서는 매번 다르겠지만, CTF 당시에 검색했을 때는 위와 같이 제일 위에 RC5 가 나왔었다. 그리고 실제로 이 값은 RC5 암호화의 키 생성에서 쓰인다. 그래서 여기서 쓰이는 암호화가 RC5 라고 추측을

```c
#include
 

int
 
main
()

{

        
unsigned
 
char
 
k
[
20
]
 
=
 
{
 
0
,
 
};

        
unsigned
 
char
 
pt
[
20
]
 
=
 
"aaaaaaaaaaaaaaaa"
;

        
symmetric_key
 
skey
;

        
rc6_setup
(
k
,
 
16
,
 
20
,
 
&
skey
);

        
for
 
(
int
 
i
 
=
 
0
;
 
i
 
<
 
44
;
 
i
++
)

                
printf
(
"0x%08X, "
,
 
skey
.
rc6
.
K
[
i
]);

        
return
 
0
;

}
```

**Expected:** for i = 1 to r do
	{
		t = (B * (2B + 1)) <<< lg w
		u = (D * (2D + 1)) <<< lg w
		A = ((A ^ t) <<< u) + S[2i]
		C = ((C ^ u) <<< t) + S[2i + 1] 
		(A, B, C, D)  =  (B, C, D, A)
	}

### analysis: 3. Run

이를 바탕으로 최종 풀이 코드를 작성했다. bigint 연산을 위해 libgmp 를 사용했다. 위 코드는 TOP_SECRET.pdf.xxx 를 대상으로 하고 있는데, 이 파일은 파일명 순서상으로 가장 마지막에 암호화되었기 때문에 미리 앞에서 LCG 를 4 * 3 번 호출해주고 있다. 다른 파일을 복호화하려면 파일명 순서대로 LCG 를 4 * n 번씩 호출하면 된다.(n=0, 1, 2, 3) 이유는 모르겠으나, txt 파일을 제외한 다른 두 이미지 파일은 깨진 느낌으로 나오는데 원래 이런 것인지 무언가 잘못된 것인지는 모르겠다. txt 파일은 그냥 Lorem Ipsum 텍스트이다. 마지막인 TOP_SECRET.pdf.xxx 를 복호화해서 열어보면 아래와 같은 페이지를 볼 수 있다. 드래그해서 복사하면 정상적으로 플래그를 얻을 수 있다. https://sehwa.github.io/assets/img/posts/2/10.jpg

```c
#include
 

#include
 

#include
 

typedef
 
unsigned
 
char
 
_BYTE
;

mpz_t
 
p
,
 
m
,
 
a
,
 
s
;

void
 
lcg
(
mpz_t
 
r
)

{

	
mpz_init
(
r
);

	
if
 
(
!
mpz_cmp_ui
(
s
,
 
0
))
 
{

		
mpz_init_set_str
(
s
,
 
"3a82ca5851a6dd7b3eee35341dd57b88"
,
 
16
);

		
mpz_set
(
r
,
 
s
);

	
}

	
else
 
{

		
mpz_init
(
r
);

		
mpz_mul
(
r
,
 
m
,
 
s
);

		
mpz_mod
(
r
,
 
r
,
 
p
);

		
mpz_add
(
r
,
 
r
,
 
a
);

		
mpz_set
(
s
,
 
r
);

	
}

}

void
 
get_xorkey
(
_BYTE
*
 
key
,
 
__int128
 
r1
,
 
__int128
 
r2
,
 
int
 
n
)

{

	
srand
(
r1
);

	
unsigned
 
char
 
v85
[
260
];

	
for
 
(
int
 
i
 
=
 
0
;
 
i
 
<
 
256
;
 
i
++
)

		
v85
[
i
]
 
=
 
i
;

	
_BYTE
 
v46
,
 
v48
,
 
v52
,
 
v53
,
 
v54
,
 
v57
 
=
 
0
,
 
v58
;

	
int
 
v45
 
=
 
0
,
 
v47
 
=
 
0
,
 
idx
 
=
 
0
,
 
v51
 
=
 
0
;

	
if
 
(
rand
())

	
{

		
do

		
{

			
v46
 
=
 
(
_BYTE
)
rand
();

			
v47
 
=
 
(
_BYTE
)
rand
();

			
v48
 
=
 
*
((
_BYTE
*
)
v85
 
+
 
v46
);

			
*
((
_BYTE
*
)
v85
 
+
 
v46
)
 
=
 
*
((
_BYTE
*
)
v85
 
+
 
v47
);

			
*
((
_BYTE
*
)
v85
 
+
 
v47
)
 
=
 
v48
;

			
++
v45
;

		
}
 
while
 
(
v45
 
<
 
(
_BYTE
)
rand
());

	
}

	
do

	
{

		
v52
 
=
 
*
((
_BYTE
*
)
v85
 
+
 
idx
);

		
v53
 
=
 
v52
 
+
 
v51
 
+
 
*
((
_BYTE
*
)
&
r2
 
+
 
(
idx
 
&
 
0xE
));

		
*
((
_BYTE
*
)
v85
 
+
 
idx
)
 
=
 
*
((
_BYTE
*
```

## Source

- Repository: `url/sehwa-github-io-6bbd0400ef`
- Path: `https://sehwa.github.io/ctf/2023/06/13/wacon-2022-randomware-writeup.html`
- Commit: ``
- URL: https://sehwa.github.io/ctf/2023/06/13/wacon-2022-randomware-writeup.html

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

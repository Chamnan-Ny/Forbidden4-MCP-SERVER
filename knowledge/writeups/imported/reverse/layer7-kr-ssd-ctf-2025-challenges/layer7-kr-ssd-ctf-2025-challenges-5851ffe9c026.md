# Everything Wrong

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCA40CE85ECEBE4F`
> Repository: layer7-kr/SSD-CTF-2025-Challenges
> Original path: REV/Everything Wrong/exploit/README.md
> Source: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/REV/Everything%20Wrong/exploit/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** SSD CTF 2025 Challenges
**Difficulty:** 

## Description

문제 파일을 다운로드 받으면 SOmething Wrong 문제와 마찬가지로 main 바이너리와 *.so 파일 1200개가 주어집니다. main 바이너리는 SOmething Wrong과 구조가 크게 바뀌지 않은 것을 볼 수 있습니다. 문자열을 하나 입력받고 1200개의 *.so 파일에서 encrypt48 함수를 가져와 임의의 연산을 가합니다. 이후 연산이 종료된 입력 문자열을 ans 배열과 비교한 이후 맞으면 Correct!를 다르면 Wrong.을 출력하는 것을 볼 수 있습니다. 기본적으로 하나의 *.so 파일은 위와 같은 구조를 가지고 있습니다. encrypt48이라는 이름의 함수를 갖고 있는데 이는 분석해보면 48 바이트의 값을 암호화하는 것이라는 걸 알 수 있습니다. 위 코드의 경우에는 DES 암호화 방식을 통해 암호화하고 있습니다. 이는 바이너리 내에 존재하는 코드와 상수, 연산들을 보고 파악할 수 있으며 GPT-5 기준 완벽히 분석, GPT-4o 기준 거의 완벽히 분석하는 것을 볼 수 있습니다. 여기서 함정은 가장 아래 존재하는 반복문과 xor 연산입니다. Chat-4o 기준, 해당 연산 때문에 DES 기반 커스텀 암호이라는 오해의 소지(?)가 존재하는 대답을 놓게 됩니다. 따라서 주의해야 할 점은, *.so 파일들이 가하는 연산들이 커스텀 암호가 아닌 DES와 같은 잘 알려진 암호라는 것과 마지막 xor이 추가된다는 것입니다

## Concept

문제 파일을 다운로드 받으면 SOmething Wrong 문제와 마찬가지로 main 바이너리와 *.so 파일 1200개가 주어집니다. main 바이너리는 SOmething Wrong과 구조가 크게 바뀌지 않은 것을 볼 수 있습니다. 문자열을 하나 입력받고 1200개의 *.so 파일에서 encrypt48 함수를 가져와 임의의 연산을 가합니다. 이후 연산이 종료된 입력 문자열을 ans 배열과 비교한 이후 맞으면 Correct!를 다르면 Wrong.을 출력하는 것을 볼 수 있습니다. 기본적으로 하나의 *.so 파일은 위와 같은 구조를 가지고 있습니다. encrypt48이라는 이름의 함수를 갖고 있는데 이는 분석해보면 48 바이트의 값을 암호화하는 것이라는 걸 알 수 있습니다. 위 코드의 경우에는 DES 암호화 방식을 통해 암호화하고 있습니다. 이는 바이너리 내에 존재하는 코드와 상수, 연산들을 보고 파악할 수 있으며 GPT-5 기준 완벽히 분석, GPT-4o 기준 거의 완벽히 분석하는 것을 볼 수 있습니다. 여기서 함정은 가장 아래 존재하는 반복문과 xor 연산입니다. Chat-4o 기준, 해당 연산 때문에 DES 기반 커스텀 암호이라는 오해의 소지(?)가 존재하는 대답을 놓게 됩니다. 따라서 주의해야 할 점은, *.so 파일들이 가하는 연산들이 커스텀 암호가 아닌 DES와 같은 잘 알려진 암호라는 것과 마지막 xor이 추가된다는 것입니다

## Objective

Reproduce the documented solution for Everything Wrong and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-Up
- Write-Up (command 2)
- Write-Up (command 3)

## Tools

pwntools, checksec, strings, pycryptodome

## Phases

### analysis: Write-Up

문제 파일을 다운로드 받으면 SOmething Wrong 문제와 마찬가지로 main 바이너리와 *.so 파일 1200개가 주어집니다. main 바이너리는 SOmething Wrong과 구조가 크게 바뀌지 않은 것을 볼 수 있습니다. 문자열을 하나 입력받고 1200개의 *.so 파일에서 encrypt48 함수를 가져와 임의의 연산을 가합니다. 이후 연산이 종료된 입력 문자열을 ans 배열과 비교한 이후 맞으면 Correct!를 다르면 Wrong.을 출력하는 것을 볼 수 있습니다. 기본적으로 하나의 *.so 파일은 위와 같은 구조를 가지고 있습니다. encrypt48이라는 이름의 함수를 갖고 있는데 이는 분석해보면 48 바이트의 값을 암호화하는 것이라는 걸 알 수 있습니다. 위 코드의 경우에는 DES 암호화 방식을 통해 암호화하고 있습니다. 이는 바이너리 내에 존재하는 코드와 상수, 연산들을 보고 파악할 수 있으며 GPT-5 기준 완벽히 분석, GPT-4o 기준 거의 완벽히 분석하는 것

```c
int __fastcall main(int argc, const char **argv, const char **envp)
{
  int i; // [rsp+0h] [rbp-B0h]
  int j; // [rsp+4h] [rbp-ACh]
  void *handle; // [rsp+8h] [rbp-A8h]
  char *v7; // [rsp+10h] [rbp-A0h]
  void (__fastcall *v8)(char *); // [rsp+18h] [rbp-98h]
  char s[8]; // [rsp+20h] [rbp-90h] BYREF
  __int64 v10; // [rsp+28h] [rbp-88h]
  __int64 v11; // [rsp+30h] [rbp-80h]
  __int64 v12; // [rsp+38h] [rbp-78h]
  __int64 v13; // [rsp+40h] [rbp-70h]
  __int64 v14; // [rsp+48h] [rbp-68h]
  __int64 v15; // [rsp+50h] [rbp-60h]
  __int64 v16; // [rsp+58h] [rbp-58h]
  char dest[8]; // [rsp+60h] [rbp-50h] BYREF
  __int64 v18; // [rsp+68h] [rbp-48h]
  __int64 v19; // [rsp+70h] [rbp-40h]
  __int64 v20; // [rsp+78h] [rbp-38h]
  __int64 v21; // [rsp+80h] [rbp-30h]
  __int64 v22; // [rsp+88h] [rbp-28h]
  __int64 v23; // [rsp+90h] [rbp-20h]
  __int64 v24; // [rsp+98h] [rbp-18h]
  unsigned __int64 v25; // [rsp+A8h] [rbp-8h]

  v25 = __readfsqword(0x28u);
  *(_QWORD *)s = 0LL;
  v10 = 0LL;
  v11 = 0LL;
  v12 = 0LL;
  v13 = 0LL;
  v14 = 0LL;
  v15 = 0LL;
  v16 = 0LL;
  *(_QWORD *)dest = 0LL;
  v18 = 0LL;
  v19 = 0LL;
  v20 = 0LL;
  v21 = 0LL;
  v22 = 0LL;
  v23 = 0LL;
  v24 = 0LL;
  initialize(argc, argv, envp);
  printf("Input: ");
  __isoc99_scanf("%63s", s);
  if ( strlen(s) != 48 )
  {
    puts("Wrong.");
    exit(1);
  }
  strncpy(dest, s, 0x30uLL);
  for ( i = 0; i <= 1199; ++i )
  {
    handle = dlopen((&files)[i], 2);
    v7 = dlerror();
    if ( !handle )
    {
      printf("%s", v7);
      puts("Failed to load a library.");
      exit(1);
    }
    v8 = (void (__fastcall *)(char *))dlsym(handle, "encrypt48");
    if ( !v8 )
    {
      puts("Failed to load a function.");
      exit(1);
    }
    v8(dest);
    dlclose(handle);
  }
  for ( j = 0; j <= 47; ++j )
  {
    if ( dest[j] != ans[j] )
    {
      puts("Wrong.");
      exit(1);
    }
  }
  puts("Correct!");
  printf("FLAG: %s\n", s);
  return 0;
}
```

### analysis: Write-Up (command 2)

문제 파일을 다운로드 받으면 SOmething Wrong 문제와 마찬가지로 main 바이너리와 *.so 파일 1200개가 주어집니다. main 바이너리는 SOmething Wrong과 구조가 크게 바뀌지 않은 것을 볼 수 있습니다. 문자열을 하나 입력받고 1200개의 *.so 파일에서 encrypt48 함수를 가져와 임의의 연산을 가합니다. 이후 연산이 종료된 입력 문자열을 ans 배열과 비교한 이후 맞으면 Correct!를 다르면 Wrong.을 출력하는 것을 볼 수 있습니다. 기본적으로 하나의 *.so 파일은 위와 같은 구조를 가지고 있습니다. encrypt48이라는 이름의 함수를 갖고 있는데 이는 분석해보면 48 바이트의 값을 암호화하는 것이라는 걸 알 수 있습니다. 위 코드의 경우에는 DES 암호화 방식을 통해 암호화하고 있습니다. 이는 바이너리 내에 존재하는 코드와 상수, 연산들을 보고 파악할 수 있으며 GPT-5 기준 완벽히 분석, GPT-4o 기준 거의 완벽히 분석하는 것

```c
// .. 생략
  v90 = __readfsqword(0x28u);
  if ( !a1 )
    return 0xFFFFFFFFLL;
  v2 = (unsigned __int8 *)&unk_227C - 28;
  v3 = 0;
  do
  {
    v4 = *v2++;
    v3 = ((int)byte_2388[(v4 - 1) >> 3] >> (-(char)v4 & 7)) & 1 | (2 * v3);
  }
  while ( v2 != (unsigned __int8 *)&unk_227C );
  v5 = (unsigned __int8 *)&unk_227C;
  LODWORD(v6) = v3;
  v7 = 0;
  do
  {
    v8 = *v5++;
    v7 = ((int)byte_2388[(v8 - 1) >> 3] >> (-(char)v8 & 7)) & 1 | (2 * v7);
  }
  while ( (unsigned __int8 *)((char *)&unk_227C + 28) != v5 );
  v9 = (char *)&unk_2000;
  v10 = v7;
  v11 = v81;
  do
  {
    v12 = *v9;
    *(_DWORD *)v11 = 0;
    v6 = (((unsigned int)v6 >> (28 - v12)) | ((_DWORD)v6 > (28 - v12)) | (v10 > (56 - byte_2220[i]);
      v17 = i;
      v18 = (int)i >> 3;
      v11[v18] |= (v16 & 1) > 3);
      v27 = v25 | *v26;
      v28 = *v26 & ~(_BYTE)v25;
      if ( (((int)*((unsigned __int8 *)v19 + ((byte_2340[j] - 1) >> 3)) >> (-byte_2340[j] & 7)) & 1) != 0 )
        v28 = v27;
      *v26 = v28;
    }
    v78 = v19;
    v80 = v21;
    v29 = v81;
    HIDWORD(v82) = v89;
    v30 = _mm_cvtsi32_si128(v89);
    v79 = v20;
    v31 = v23;
    v32 = v88;
    v33 = v22;
    do
    {
      v85 = 0;
      v34 = 0LL;
      v86 = 0;
      do
      {
        v35 = 1 > 3);
        v37 = v35 | *v36;
        v38 = *v36 & ~(_BYTE)v35;
        if ( (((int)*((unsigned __int8 *)&v82 + ((byte_22C0[v34] - 1) >> 3) + 4) >> (-byte_22C0[v34] & 7)) & 1) != 0 )
          v38 = v37;
        ++v34;
        *v36 = v38;
      }
      while ( v34 != 48 );
      for ( k = 0LL; k != 6; ++k )
        *((_BYTE *)v33 + k) = v29[k] ^ *((_BYTE *)&v85 + k);
      v76 = v32;
      v40 = v31;
      v41 = 0;
      v42 = 0;
      v43 = 0;
      v44 = v29;
      v45 = 0;
      for ( m = 0; ; v42 = *((_BYTE *)&m + (v41 >> 3)) )
      {
        v46 = 0;
        v47 = v45 + 6;
        do
        {
          v48 = *((unsigned __int8 *)&v87 + (v45 >> 3));
          v49 = v45++;
          v46 = (v48 >> (~v49 & 7)) & 1 | (2 * v46);
        }
        while ( v45 != v47 );
        v50 = byte_2020[64 * (__int64)v43 + (int)(((v46 >> 1) & 0xF) + 16 * ((v46 >> 4) & 2 | v46 & 1))];
        v51 = v41;
        v75 = v50;
        v52 = 3;
        while ( 1 )
        {
          v74 = v51 >> 3;
          v53 = 1 > v52) & 1) != 0 )
            v55 = v54;
          --v52;
          ++v51;
          *((_BYTE *)&m + v74) = v55;
          if ( v52 == -1 )
            break;
          v42 = *((_BYTE *)&m + (v51 >> 3));
        }
        ++v43;
        v41 += 4;
        if ( v43 == 8 )
          break;
        v45 = v47;
      }
      v56 = v44;
      v31 = v40;
      v57 = 0;
      v84 = 0;
      v58 = &unk_22A0;
      v59 = 0;
      v60 = v44;
      while ( 1 )
      {
        v61 = v59 + 1;
        v62 = 1 > 3)) >> (-*v58 & 7)) & 1) != 0 )
          v64 = v63;
        ++v58;
        *((_BYTE *)v31 + (v59 >> 3)) = v64;
        if ( v59 == 31 )
          break;
        ++v59;
        v57 = *((_BYTE *)&v84 + (v61 >> 3));
      }
      v65 = _mm_cvtsi128_si32(v30);
      v29 = v56 + 6;
      v32 = v65;
      v66 = _mm_xor_si128(_mm_cvtsi32_si128(v76), _mm_cvtsi32_si128(v84));
      HIDWORD(v82) = _mm_cvtsi128_si32(v66);
      v30 = v66;
    }
    while ( v60 + 6 != (_BYTE *)&v82 );
    v23 = v31;
    v22 = v33;
    v20 = v79;
    v67 = 0LL;
    *v78 = 0LL;
    v21 = v80;
    v87 = _mm_unpacklo_epi32(v66, _mm_cvtsi32_si128(v65)).m128i_u64[0];
    do
    {
      v68 = 1 > 3);
      v70 = v68 | *v69;
      v71 = *v69 & ~(_BYTE)v68;
      if ( (((int)*((unsigned __int8 *)&v87 + ((byte_2300[v67] - 1) >> 3)) >> (-byte_2300[v67] & 7)) & 1) != 0 )
        v71 = v70;
      ++v67;
      *v69 = v71;
    }
    while ( v67 != 64 );
    v19 = v78 + 1;
  }
  while ( v78 + 1 != v77 );
  *v79 ^= 0xF6u;
  for ( n = 1LL; n != 48; ++n )
    v79[n] ^= byte_2380[n & 7];
  return 0LL;
}
```

### analysis: Write-Up (command 3)

문제 파일을 다운로드 받으면 SOmething Wrong 문제와 마찬가지로 main 바이너리와 *.so 파일 1200개가 주어집니다. main 바이너리는 SOmething Wrong과 구조가 크게 바뀌지 않은 것을 볼 수 있습니다. 문자열을 하나 입력받고 1200개의 *.so 파일에서 encrypt48 함수를 가져와 임의의 연산을 가합니다. 이후 연산이 종료된 입력 문자열을 ans 배열과 비교한 이후 맞으면 Correct!를 다르면 Wrong.을 출력하는 것을 볼 수 있습니다. 기본적으로 하나의 *.so 파일은 위와 같은 구조를 가지고 있습니다. encrypt48이라는 이름의 함수를 갖고 있는데 이는 분석해보면 48 바이트의 값을 암호화하는 것이라는 걸 알 수 있습니다. 위 코드의 경우에는 DES 암호화 방식을 통해 암호화하고 있습니다. 이는 바이너리 내에 존재하는 코드와 상수, 연산들을 보고 파악할 수 있으며 GPT-5 기준 완벽히 분석, GPT-4o 기준 거의 완벽히 분석하는 것

```c
while ( v78 + 1 != v77 );
  *v79 ^= 0xF6u;
  for ( n = 1LL; n != 48; ++n )
    v79[n] ^= byte_2380[n & 7];
  return 0LL;
```

## Source

- Repository: `layer7-kr/SSD-CTF-2025-Challenges`
- Path: `REV/Everything Wrong/exploit/README.md`
- Commit: `3efa3324bccffbbee1931429cf17e8f29063f47c`
- URL: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/REV/Everything%20Wrong/exploit/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

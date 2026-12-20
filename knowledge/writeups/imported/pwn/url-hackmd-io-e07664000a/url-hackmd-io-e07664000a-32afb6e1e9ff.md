# WAConCTF 2022 Writeup (군필) - HackMD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-89EDA1392BE000D7`
> Repository: url/hackmd-io-e07664000a
> Original path: https://hackmd.io/@Tn-U9PcOQCaelXqg-4TNMA/BJvuy2899
> Source: https://hackmd.io/@Tn-U9PcOQCaelXqg-4TNMA/BJvuy2899
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

FLAG : <REDACTED_FLAG> Irrlicht 게임 엔진에서 md2 모델 파일을 처리할 때 발생하는 Buffer overflow 취약점을 이용하는 문제이다. 1-day 문제였고, PoC를 제공해준다. (https://irrlicht.sourceforge.io/forum/viewtopic.php?f=7&t=52785&sid=<REDACTED_HASH>) github에서 소스코드 오디팅이 가능하다. (https://github.com/zaki/irrlicht) Buffer overflow는 아래 코드에서 발생한다. md2 모델 파일의 헤더에 있는 frameSize필드 값 만큼 read를 하기 때문에 Buffer overflow가 발생한다. ... u8 buffer[MD2_MAX_VERTS*4+128]; SMD2Frame* frame = (SMD2Frame*)buffer; file->seek(header.offsetFrames); for (i = 0; iread(frame, header.frameSize); // Buffer overflow ifdef BIG_ENDIAN frame->scale[0] = os::Byteswap::byteswap(frame->scale[0]); frame-

## Concept

FLAG : <REDACTED_FLAG> Irrlicht 게임 엔진에서 md2 모델 파일을 처리할 때 발생하는 Buffer overflow 취약점을 이용하는 문제이다. 1-day 문제였고, PoC를 제공해준다. (https://irrlicht.sourceforge.io/forum/viewtopic.php?f=7&t=52785&sid=<REDACTED_HASH>) github에서 소스코드 오디팅이 가능하다. (https://github.com/zaki/irrlicht) Buffer overflow는 아래 코드에서 발생한다. md2 모델 파일의 헤더에 있는 frameSize필드 값 만큼 read를 하기 때문에 Buffer overflow가 발생한다. ... u8 buffer[MD2_MAX_VERTS*4+128]; SMD2Frame* frame = (SMD2Frame*)buffer; file->seek(header.offsetFrames); for (i = 0; iread(frame, header.frameSize); // Buffer overflow ifdef BIG_ENDIAN frame->scale[0] = os::Byteswap::byteswap(frame->scale[0]); frame-

## Objective

Reproduce the documented solution for WAConCTF 2022 Writeup (군필) - HackMD and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- babystack2022
- The Game of DES
- The Game of DES (command 2)
- towers of hanoi

## Tools

curl, python, pwntools, file

## Phases

### analysis: babystack2022

FLAG : <REDACTED_FLAG> Irrlicht 게임 엔진에서 md2 모델 파일을 처리할 때 발생하는 Buffer overflow 취약점을 이용하는 문제이다. 1-day 문제였고, PoC를 제공해준다. (https://irrlicht.sourceforge.io/forum/viewtopic.php?f=7&t=52785&sid=<REDACTED_HASH>) github에서 소스코드 오디팅이 가능하다. (https://github.com/zaki/irrlicht) Buffer overflow는 아래 코드에서 발생한다. md2 모델 파일의 헤더에 있는 frameSize필드 값 만큼 read를 하기 때문에 Buffer overflow가 발생한다. ... u8 buffer[MD2_MAX_VERTS*4+128]; SMD2Frame* frame = (SMD2Frame*)buffer; file->seek(header.offsetFra

Documented artifact:
- PoC 코드를 이용해 생성한 md2 모델 파일을 MeshConverter 바이너리로 실행하면, frame→name[0]을 확인하는 조건문에서 Segmentation Fault가 발생한다. PoC로 인해 Stack이 ‘A’로 모두 overwrite되어 잘못된 포인터를 참조하기 때문이다.
- 따라서 Stack Overflow 이후 함수 Return까지 정상적으로 실행되도록 변수와 포인터를 적절히 넣어주었다. 예를 들어, NULL 값을 가리키는 유효한 포인터를 넣어 조건문 내부 코드가 실행되지 않게 하고, 동적 메모리 해제가 제대로 진행되도록 Heap Chunk 형태의 데이터를 가진 포인터를 찾아서 넣어주었다.
- 마지막으로 함수 Return 직전에 mesh→getMesh(0) 라는 함수가 호출된다. 해당 함수가 실행되려면 이중 for문의 내부 코드와 조건문 내부 코드가 최소 1회 이상 실행되어서 mesh→FrameList와 mesh→BoxList에 요소가 존재해야함을 확인했다.
- 취약한 코드 부분을 보면, numFrames 변수 값만큼 반복문이 실행된다. 따라서 2개의 frame을 생성했다. 첫 frame은 mesh→FrameList와 mesh→BoxList 요소를 추가하기 위해 정상적인 구조체 값을 삽입하고, 두 번째 frame은 ROP Payload를 삽입하였다. ROP로 stdout의 got 값을 가져온 뒤, return gadget으로 system 함수를 호출해 flag를 획득했다.
- Exploit 코드는 다음과 같다.

### analysis: The Game of DES

FLAG : <REDACTED_FLAG> DES에는 취약한 키가 몇개 존재하는데 아래의 Semi-weak Key 쌍을 이용하여 한번씩 암호화 하면 원문으로 복호화되는 특성이 있다. 그렇게 짝수 번 만큼 키를 번갈아 사용하여 암호화를 하면 플래그를 획득할 수 있다. from pwn import * level = 44 r = remote("{target_ip}", 8080) r.sendlineafter("level > ", str(level)) for i in range(level): if i % 2 == 0: key = bytes.fromhex("1EE1 1FE0 0FF0 0EF1") else: key = bytes.fromhex("E11E E01F F00F F10E") r.sendlineafter("hex format > ", key

Documented artifact:
DES Semiweak Key Pairs

01FE 01FE 01FE 01FE and FE01 FE01 FE01 FE01
1FE0 1FE0 0EF1 0EF1 and E01F E01F F10E F10E
01E0 01E0 01F1 01F1 and E001 E001 F101 F101
1FFE 1FFE 0EFE 0EFE and FE1F FE1F FE0E FE0E
011F 011F 010E 010E and 1F01 1F01 0E01 0E01
E0FE E0FE F1FE F1FE and FEE0 FEE0 FEF1 FEF1

### analysis: The Game of DES (command 2)

FLAG : <REDACTED_FLAG> DES에는 취약한 키가 몇개 존재하는데 아래의 Semi-weak Key 쌍을 이용하여 한번씩 암호화 하면 원문으로 복호화되는 특성이 있다. 그렇게 짝수 번 만큼 키를 번갈아 사용하여 암호화를 하면 플래그를 획득할 수 있다. from pwn import * level = 44 r = remote("{target_ip}", 8080) r.sendlineafter("level > ", str(level)) for i in range(level): if i % 2 == 0: key = bytes.fromhex("1EE1 1FE0 0FF0 0EF1") else: key = bytes.fromhex("E11E E01F F00F F10E") r.sendlineafter("hex format > ", key

Documented artifact:
# Misc
## interspace
- FLAG : `<REDACTED_FLAG>`
- 유저로부터 문자열을 입력 받고, 그 문자열과 flag의 유사도를 계산하여 출력해주는 파이썬 코드가 문제로 출제되었다. flag와 유사할수록 0에 가까운 값을 출력하며 파이썬 difflib의 SequenceMatcher를 사용한다.
- 한 문자씩 입력할 경우, 입력한 문자가 flag에 포함되어 있지 않다면 1.0을 출력한다. 전혀 유사하지 않기 때문이다. 그러나 입력한 문자가 1번이라도 flag에 포함되어 있으면 1.0보다 작은 값을 출력한다. 이 점을 이용해 flag에 포함된 문자 목록을 추출한다.
- 앞선 과정으로 구한 문자가 flag에 몇 번 등장하는지도 구할 수 있다. 그 문자를 1번, 2번, 3번, 4번 … 이런식으로 계속 반복해서 입력하다 보면 알 수 있다. 만약 flag에 A라는 문자가 3번 등장한다면, 그때 가장 낮은 값을 출력한다. 이에 대한 예시는 다음과 같다.

### analysis: towers of hanoi

FLAG: <REDACTED_FLAG> 약간 변형된 하노이의 탑 문제이다. Level 3까지 존재하며 level 마다 원판의 수가 증가한다. (3, 5, 8~9) A,B,C 기둥에서 각각 3,0,0개의 원판을 가지고 있을때 A->C 로 옮겨야 하는데, 해당 문제에서는 랜덤하게 5~10번 정도 원판을 이동시킨 상태로 존재한다. 모든 알고리즘 코드가 A->C 까지 원판을 움직이는 것 뿐이므로 랜덤하게 초기 상태에서 차례대로 shuffle 했을 때와 문제에서 받은 상태가 동일한지 검사한 이후, backtracking한 대로 A기둥에 모든 원판을 모아준 상태로 만들어 준다. 따라서, A에 모든 원판이 모여있으므로 전통적인 하노이 탑 solver를 통해 문제를 해결할 수 있다. from pwn import * import itertools context.log_level = 'debug' def hanoi(n, fr, to, spare, towers): global

Documented artifact:
signin modal

### Sign in

or

Sign in via Google

A 1:1 clone of the exact dark button gsi provides. Just in case if Google is not happy with the custom button
 
 
 
 
 
 Sign in via Google
 
 

Sign in via Facebook

Sign in via X(Twitter)

Sign in via GitHub

Sign in via Dropbox

Sign in with Wallet

Wallet
 (

)

Connect another wallet

New to HackMD? [Sign up](https://hackmd.io/join)

By signing in, you agree to our [terms of service](https://hackmd.io/s/terms).

Google Tag Manager (noscript)

End Google Tag Manager (noscript)

**Expected:** return fr+to else: r += hanoi(n-1, fr, spare, to, towers) r += hanoi(1, fr, to, spare, towers) r += hanoi(n-1, spare, to, fr, towers) return r def toint(a): w = [] for x in a: w += [ int(chr(x)) ] return w con = remote("175.

## Source

- Repository: `url/hackmd-io-e07664000a`
- Path: `https://hackmd.io/@Tn-U9PcOQCaelXqg-4TNMA/BJvuy2899`
- Commit: ``
- URL: https://hackmd.io/@Tn-U9PcOQCaelXqg-4TNMA/BJvuy2899

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

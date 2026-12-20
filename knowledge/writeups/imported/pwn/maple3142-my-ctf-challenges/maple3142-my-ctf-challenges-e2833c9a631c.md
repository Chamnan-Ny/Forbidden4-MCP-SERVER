# UTF-8 Editor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7C4160BD0E4F6A1A`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 Pre-exam 2022/UTF-8 Editor/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/UTF-8%20Editor/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** AIS 3 Pre Exam 2022
**Difficulty:** 

## Description

A simple UTF-8 editor written in C++, nothing can go wrong right?

## Concept

A simple UTF-8 editor written in C++, nothing can go wrong right?

## Objective

Reproduce the documented solution for UTF-8 Editor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Crash
- Crash (command 2)
- Shell
- Shell (command 2)

## Tools

netcat, checksec, file, docker

## Phases

### analysis: Crash

首先要先找到題目的 bug 在哪才能讓它 crash，但是大致掃過去是不容易看出哪裡有問題的，向是輸入 index 的地方都有經過 bound checking 等等。 這題的關鍵在於 length() 的實作，因為 data.size() 是 unsigned int，0-1 後會直接 underflow 變很大的數字，而 main 中的 idx 是 signed int 所以能導致 bound checking 直接失效得到 OOB read/write。 雖然 operator>> 函數一般會在讀完字串後 push_back(0)，但只要 parse utf8 失敗就能讓它直接 return，導致 data.size() == 0 然後就有前面的 OOB。 一個最簡單就能讓它 crash 的 payload 如下: 如果使用了中文 Windows，然後在 powershell 或是 cmd 環境底下使用 nc 連線時直接輸入中文有可能可以直接拿到 Crash Flag，因為它大概是直接傳 Big5...

```c++
class utf8_string {
   public:
	std::vector data;  // UTF-8 codepoints
	friend std::istream &operator>>(std::istream &is, utf8_string &obj);
	friend std::ostream &operator<<(std::ostream &os, utf8_string &obj);

   public:
	size_t length() { return data.size() - 1; }
	uint32_t &operator[](int i) { return data[i]; }
};
```

**Expected:** return，導致 data.

### analysis: Crash (command 2)

首先要先找到題目的 bug 在哪才能讓它 crash，但是大致掃過去是不容易看出哪裡有問題的，向是輸入 index 的地方都有經過 bound checking 等等。 這題的關鍵在於 length() 的實作，因為 data.size() 是 unsigned int，0-1 後會直接 underflow 變很大的數字，而 main 中的 idx 是 signed int 所以能導致 bound checking 直接失效得到 OOB read/write。 雖然 operator>> 函數一般會在讀完字串後 push_back(0)，但只要 parse utf8 失敗就能讓它直接 return，導致 data.size() == 0 然後就有前面的 OOB。 一個最簡單就能讓它 crash 的 payload 如下: 如果使用了中文 Windows，然後在 powershell 或是 cmd 環境底下使用 nc 連線時直接輸入中文有可能可以直接拿到 Crash Flag，因為它大概是直接傳 Big5...

```bash
echo -n '\xff\n3\n0\n' | nc chals1.ais3.org 6003
```

**Expected:** return，導致 data.

### exploitation: Shell

下一步是要怎麼利用 std::vector 的 OOB 去拿 shell，首先得知道 std::vector 在 OOB 的時候到底是存取了什麼東西，這部分可以寫個簡單的 C++ 來驗證: 用 g++ 編譯後執行的輸出是: 所以可知當它還沒有 allocate 東西時的 base address 是 0。再來 checksec 檢查一下: 所以一個明顯的打法是透過修改 GOT 拿 shell。而這題的 GOT table 在 IDA 中是長這樣: 首先可以很容易的透過 OOB read 從 setvbuf 上拿到 libc address，因為是 32 bits 所以要讀兩次才行。一個直接的做法是寫 one gadget，但我在這題的 docker 環境中找不到一個能夠正常使用的 one gadget，所以只好放棄這條路。 PS: 不過 Kia 有找到其他方法弄 one gadget，看來我還是太嫩了== 我想的做法是利用 main 最一開始執行的函數是 setvbuf(stdin, 0LL, 2, 0LL);，因為 stdin 是個在 bss 的 pointer，指向 libc 中的

```c++
#include 
#include 
using namespace std;

int main(){
    vector v;
    printf("%u %p %p\n", v.capacity(),&v[0], v.data());
    vector v2({1});
    printf("%u %p %p\n", v2.capacity(), &v2[0], v2.data());
    return 0;
}
```

**Expected:** 0 (nil) (nil)
1 0x5578b8a7c2c0 0x5578b8a7c2c0

### exploitation: Shell (command 2)

下一步是要怎麼利用 std::vector 的 OOB 去拿 shell，首先得知道 std::vector 在 OOB 的時候到底是存取了什麼東西，這部分可以寫個簡單的 C++ 來驗證: 用 g++ 編譯後執行的輸出是: 所以可知當它還沒有 allocate 東西時的 base address 是 0。再來 checksec 檢查一下: 所以一個明顯的打法是透過修改 GOT 拿 shell。而這題的 GOT table 在 IDA 中是長這樣: 首先可以很容易的透過 OOB read 從 setvbuf 上拿到 libc address，因為是 32 bits 所以要讀兩次才行。一個直接的做法是寫 one gadget，但我在這題的 docker 環境中找不到一個能夠正常使用的 one gadget，所以只好放棄這條路。 PS: 不過 Kia 有找到其他方法弄 one gadget，看來我還是太嫩了== 我想的做法是利用 main 最一開始執行的函數是 setvbuf(stdin, 0LL, 2, 0LL);，因為 stdin 是個在 bss 的 pointer，指向 libc 中的

Documented artifact:
Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)

**Expected:** 0 (nil) (nil)
1 0x5578b8a7c2c0 0x5578b8a7c2c0

### exploitation: Shell (command 3)

下一步是要怎麼利用 std::vector 的 OOB 去拿 shell，首先得知道 std::vector 在 OOB 的時候到底是存取了什麼東西，這部分可以寫個簡單的 C++ 來驗證: 用 g++ 編譯後執行的輸出是: 所以可知當它還沒有 allocate 東西時的 base address 是 0。再來 checksec 檢查一下: 所以一個明顯的打法是透過修改 GOT 拿 shell。而這題的 GOT table 在 IDA 中是長這樣: 首先可以很容易的透過 OOB read 從 setvbuf 上拿到 libc address，因為是 32 bits 所以要讀兩次才行。一個直接的做法是寫 one gadget，但我在這題的 docker 環境中找不到一個能夠正常使用的 one gadget，所以只好放棄這條路。 PS: 不過 Kia 有找到其他方法弄 one gadget，看來我還是太嫩了== 我想的做法是利用 main 最一開始執行的函數是 setvbuf(stdin, 0LL, 2, 0LL);，因為 stdin 是個在 bss 的 pointer，指向 libc 中的

Documented artifact:
.got.plt:0000000000406000 ; ===========================================================================
.got.plt:0000000000406000
.got.plt:0000000000406000 ; Segment type: Pure data
.got.plt:0000000000406000 ; Segment permissions: Read/Write
.got.plt:0000000000406000 _got_plt        segment qword public 'DATA' use64
.got.plt:0000000000406000                 assume cs:_got_plt
.got.plt:0000000000406000                 ;org 406000h
.got.plt:0000000000406000 _GLOBAL_OFFSET_TABLE_ dq offset _DYNAMIC
.got.plt:0000000000406008 qword_406008    dq 0                    ; DATA XREF: sub_401020↑r
.got.plt:0000000000406010 qword_406010    dq 0                    ; DATA XREF: sub_401020+6↑r
.got.plt:0000000000406018 off_406018      dq offset setvbuf       ; DATA XREF: _setvbuf↑r
.got.plt:0000000000406020 off_406020      dq offset _ZNSirsERj    ; DATA XREF: std::istream::operator>>(uint &)↑r
.got.plt:0000000000406020                                         ; std::istream::oper

**Expected:** 0 (nil) (nil)
1 0x5578b8a7c2c0 0x5578b8a7c2c0

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 Pre-exam 2022/UTF-8 Editor/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/UTF-8%20Editor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

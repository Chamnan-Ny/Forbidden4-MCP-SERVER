# 安德门

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DAE4C5DD235BE071`
> Repository: susers/Writeups
> Original path: 2019/SUSCTF/misc/安德门/Writeup.md
> Source: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2019/SUSCTF/misc/安德门/Writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2019
**Difficulty:** 

## Description

之所以出100分是因为看懂了解密脚本十分简单 文件需要用二进制读写，每个字节按位与就能得到flag。 因为有些同学不会python（我也很无奈啊），这里给出C++解法。

## Concept

之所以出100分是因为看懂了解密脚本十分简单 文件需要用二进制读写，每个字节按位与就能得到flag。 因为有些同学不会python（我也很无奈啊），这里给出C++解法。

## Objective

Reproduce the documented solution for 安德门 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps
- Steps (command 2)

## Tools

python

## Phases

### analysis: Steps

之所以出100分是因为看懂了解密脚本十分简单 文件需要用二进制读写，每个字节按位与就能得到flag。 因为有些同学不会python（我也很无奈啊），这里给出C++解法。

```python3
fin=open('flag.txt','rb')
a=fin.readline()[8:]
b=fin.readline()[8:]
for i in range(len(a)):print(chr(a[i]&b[i]),end='')
```

### analysis: Steps (command 2)

之所以出100分是因为看懂了解密脚本十分简单 文件需要用二进制读写，每个字节按位与就能得到flag。 因为有些同学不会python（我也很无奈啊），这里给出C++解法。

```c++
#include
#include
#include
using namespace std;
int main()
{
	char a[100]={0};
	ifstream fin("flag.txt",ios::binary);
	fin.read(a,100);
	int l=strlen(a)/2;
	for(int i=8;i<l;i++)cout<<char(a[i]&a[l+i]);
	return 0;
}
```

## Source

- Repository: `susers/Writeups`
- Path: `2019/SUSCTF/misc/安德门/Writeup.md`
- Commit: `2b7977525e55889777895ac24b38ec87ca923d70`
- URL: https://github.com/susers/Writeups/blob/2b7977525e55889777895ac24b38ec87ca923d70/2019/SUSCTF/misc/安德门/Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

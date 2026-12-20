# Lua

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10C9C9A0965A915A`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: rev/lua/README.md
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/rev/lua/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Unknown
**Difficulty:** 

## Description

るあ〜 Lua~~~ 配布ファイルmain.luaのubuntuにおける実行方法 How to run main.lua on ubuntu

## Concept

るあ〜 Lua~~~ 配布ファイルmain.luaのubuntuにおける実行方法 How to run main.lua on ubuntu

## Objective

Reproduce the documented solution for Lua and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 問題文
- 解法
- 解法 (command 2)
- 解法 (command 3)

## Phases

### analysis: 問題文

るあ〜 Lua~~~ 配布ファイルmain.luaのubuntuにおける実行方法 How to run main.lua on ubuntu

Documented artifact:
$ sudo apt update
$ sudo apt install lua5.1
$ lua main.lua
Input FLAG : <REDACTED_FLAG>
Incorrect

### analysis: 解法

を使って暗号化したLuaスクリプトを解読する問題です。 最後から1つ上の行を見ると、CRYPTEDlIIlIIlIという関数の出力結果をCRYPTEDlIIlIlIIという関数に渡しています。 ここでCRYPTEDlIIlIIlI関数を確認すると ここでローカル変数dの中身を表示できるようprint(d)を追加して実行し、中身を確認すると このようにBase64エンコードされた文字列が出力されるので、これをデコードします。すると難読化されていたLuaプログラムに含まれる可読文字列が出力されます。 ここからフラグ<REDACTED_FLAG>を得ることができます。 This is a challenge of deciphering a Lua script encrypted using the ByteLuaObfuscator tool available at . Looking at the line just above the last one, the output of

Documented artifact:
return CRYPTEDlIIlIlII(CRYPTEDlIIlIIlI(CRYPTEDlIIllIll, CRYPTEDlIIlIIIl), getfenv(0))()

**Expected:** output of the function called CRYPTEDlIIlIIlI is passed as an argument to another function named CRYPTEDlIIlIlII.

### analysis: 解法 (command 2)

を使って暗号化したLuaスクリプトを解読する問題です。 最後から1つ上の行を見ると、CRYPTEDlIIlIIlIという関数の出力結果をCRYPTEDlIIlIlIIという関数に渡しています。 ここでCRYPTEDlIIlIIlI関数を確認すると ここでローカル変数dの中身を表示できるようprint(d)を追加して実行し、中身を確認すると このようにBase64エンコードされた文字列が出力されるので、これをデコードします。すると難読化されていたLuaプログラムに含まれる可読文字列が出力されます。 ここからフラグ<REDACTED_FLAG>を得ることができます。 This is a challenge of deciphering a Lua script encrypted using the ByteLuaObfuscator tool available at . Looking at the line just above the last one, the output of

Documented artifact:
local CRYPTEDlIIlIIlI = function(a, b)
    local c = CRYPTEDlIIlIlIl(CRYPTEDlIIlIllI(a))
    local d = c["\99\105\112\104\101\114"](c, CRYPTEDlIIlIllI(b))
    return CRYPTEDlIIlIllI(d)
  end

**Expected:** output of the function called CRYPTEDlIIlIIlI is passed as an argument to another function named CRYPTEDlIIlIlII.

### analysis: 解法 (command 3)

を使って暗号化したLuaスクリプトを解読する問題です。 最後から1つ上の行を見ると、CRYPTEDlIIlIIlIという関数の出力結果をCRYPTEDlIIlIlIIという関数に渡しています。 ここでCRYPTEDlIIlIIlI関数を確認すると ここでローカル変数dの中身を表示できるようprint(d)を追加して実行し、中身を確認すると このようにBase64エンコードされた文字列が出力されるので、これをデコードします。すると難読化されていたLuaプログラムに含まれる可読文字列が出力されます。 ここからフラグ<REDACTED_FLAG>を得ることができます。 This is a challenge of deciphering a Lua script encrypted using the ByteLuaObfuscator tool available at . Looking at the line just above the last one, the output of

Documented artifact:
local CRYPTEDlIIlIIlI = function(a, b)
    local c = CRYPTEDlIIlIlIl(CRYPTEDlIIlIllI(a))
    local d = c["\99\105\112\104\101\114"](c, CRYPTEDlIIlIllI(b))
    print(d)
    return CRYPTEDlIIlIllI(d)
  end

**Expected:** output of the function called CRYPTEDlIIlIIlI is passed as an argument to another function named CRYPTEDlIIlIlII.

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `rev/lua/README.md`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/rev/lua/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

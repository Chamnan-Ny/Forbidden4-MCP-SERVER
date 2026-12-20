# 64bps

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AA4D30D453D6A5F8`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: web/64bps/README.md
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/web/64bps/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

English follows Japanese. 問題文にはUnixのコマンドが記載されており、これには次のような意味があります。 つまり2gb.txtの先頭2GiBはランダムなデータで、末尾にフラグがあることがわかります。 さて、問題文に記載されたリンクから2gb.txtを開こうとすると、ページが読み込み中のまま動かないはずです。問題のzipファイルをダウンロードしてみるとnginx.confに次のような記述があり、サーバーは1接続あたり64bpsの速度でしかダウンロードさせてくれないことがわかります。 2GiBのファイルを先頭からダウンロードしていたら末尾に辿り着くまで10年かかってしまい、WaniCTFの終了時間にはとても間に合いません。 そこで活用するのがHTTPのRangeヘッダーです。このヘッダーを使うと、巨大なレスポンスの中から好きな部分だけをダウンロードすることができます。 HTTP 範囲リクエスト - HTTP | MDN 今回はファイルの2147483648バイト目以降がほしいので、次のようにcurlを使うとフラグが手に入ります。 The challenge statement contains a Unix command, which means the following. So we can see that the first 2 GiB of 2gb.txt is random data and the flag is at the end. Now, if you try to open 2gb.txt from the link provi

## Concept

English follows Japanese. 問題文にはUnixのコマンドが記載されており、これには次のような意味があります。 つまり2gb.txtの先頭2GiBはランダムなデータで、末尾にフラグがあることがわかります。 さて、問題文に記載されたリンクから2gb.txtを開こうとすると、ページが読み込み中のまま動かないはずです。問題のzipファイルをダウンロードしてみるとnginx.confに次のような記述があり、サーバーは1接続あたり64bpsの速度でしかダウンロードさせてくれないことがわかります。 2GiBのファイルを先頭からダウンロードしていたら末尾に辿り着くまで10年かかってしまい、WaniCTFの終了時間にはとても間に合いません。 そこで活用するのがHTTPのRangeヘッダーです。このヘッダーを使うと、巨大なレスポンスの中から好きな部分だけをダウンロードすることができます。 HTTP 範囲リクエスト - HTTP | MDN 今回はファイルの2147483648バイト目以降がほしいので、次のようにcurlを使うとフラグが手に入ります。 The challenge statement contains a Unix command, which means the following. So we can see that the first 2 GiB of 2gb.txt is random data and the flag is at the end. Now, if you try to open 2gb.txt from the link provi

## Objective

Reproduce the documented solution for 64bps and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 問題文
- 解法
- 解法 (command 2)
- 解法 (command 3)

## Tools

curl, file

## Phases

### analysis: 問題文

↓↓↓

```bash
dd if=/dev/random of=2gb.txt bs=1M count=2048
cat flag.txt >> 2gb.txt
rm flag.txt
```

### analysis: 解法

English follows Japanese. 問題文にはUnixのコマンドが記載されており、これには次のような意味があります。 つまり2gb.txtの先頭2GiBはランダムなデータで、末尾にフラグがあることがわかります。 さて、問題文に記載されたリンクから2gb.txtを開こうとすると、ページが読み込み中のまま動かないはずです。問題のzipファイルをダウンロードしてみるとnginx.confに次のような記述があり、サーバーは1接続あたり64bpsの速度でしかダウンロードさせてくれないことがわかります。 2GiBのファイルを先頭からダウンロードしていたら末尾に辿り着くまで10年かかってしまい、WaniCTFの終了時間にはとても間に合いません。 そこで活用するのがHTTPのRangeヘッダーです。このヘッダーを使うと、巨大なレスポンスの中から好きな部分だけをダウンロードすることができます。 HTTP 範囲リクエスト - HTTP | MDN 今回はファイルの2147483648バイト目以降がほしいので、次のようにcurlを使うとフラグが手に入ります。 The challenge st

```bash
# 2gb.txtを作成し、2GiB (2147483648 bytes) のランダムなデータを書き込む
dd if=/dev/random of=2gb.txt bs=1M count=2048

# flag.txtの内容を2gb.txtの末尾に追記する
cat flag.txt >> 2gb.txt

# flag.txtを削除する
rm flag.txt
```

### analysis: 解法 (command 2)

English follows Japanese. 問題文にはUnixのコマンドが記載されており、これには次のような意味があります。 つまり2gb.txtの先頭2GiBはランダムなデータで、末尾にフラグがあることがわかります。 さて、問題文に記載されたリンクから2gb.txtを開こうとすると、ページが読み込み中のまま動かないはずです。問題のzipファイルをダウンロードしてみるとnginx.confに次のような記述があり、サーバーは1接続あたり64bpsの速度でしかダウンロードさせてくれないことがわかります。 2GiBのファイルを先頭からダウンロードしていたら末尾に辿り着くまで10年かかってしまい、WaniCTFの終了時間にはとても間に合いません。 そこで活用するのがHTTPのRangeヘッダーです。このヘッダーを使うと、巨大なレスポンスの中から好きな部分だけをダウンロードすることができます。 HTTP 範囲リクエスト - HTTP | MDN 今回はファイルの2147483648バイト目以降がほしいので、次のようにcurlを使うとフラグが手に入ります。 The challenge st

Documented artifact:
limit_rate         8; # 8 bytes/s = 64 bps

### analysis: 解法 (command 3)

English follows Japanese. 問題文にはUnixのコマンドが記載されており、これには次のような意味があります。 つまり2gb.txtの先頭2GiBはランダムなデータで、末尾にフラグがあることがわかります。 さて、問題文に記載されたリンクから2gb.txtを開こうとすると、ページが読み込み中のまま動かないはずです。問題のzipファイルをダウンロードしてみるとnginx.confに次のような記述があり、サーバーは1接続あたり64bpsの速度でしかダウンロードさせてくれないことがわかります。 2GiBのファイルを先頭からダウンロードしていたら末尾に辿り着くまで10年かかってしまい、WaniCTFの終了時間にはとても間に合いません。 そこで活用するのがHTTPのRangeヘッダーです。このヘッダーを使うと、巨大なレスポンスの中から好きな部分だけをダウンロードすることができます。 HTTP 範囲リクエスト - HTTP | MDN 今回はファイルの2147483648バイト目以降がほしいので、次のようにcurlを使うとフラグが手に入ります。 The challenge st

```bash
curl --verbose --header 'Range: bytes=2147483648-' https://64bps-web.wanictf.org/2gb.txt

# 次のように書いても同じです
curl --verbose --range '2147483648-' https://64bps-web.wanictf.org/2gb.txt
```

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `web/64bps/README.md`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/web/64bps/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

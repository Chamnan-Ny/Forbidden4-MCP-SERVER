# Extract Service 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-711504EE201F698D`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: web/extract2/README.md
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/web/extract2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Extract Service 1は脆弱性があったみたいなので修正しました！ 配布ファイルのsampleフォルダにお試し用のドキュメントファイルがあるのでぜひ使ってください。 サーバーの/flagファイルには秘密の情報が書いてあるけど大丈夫だよね...? We have fixed Extract Service 1 as it had vulnerabilities! Please feel free to use the sample document file in the "sample" folder of the distribution file for trial purposes. The secret information is written in the /flag file on the server, but it should be safe, right...?

## Concept

Extract Service 1は脆弱性があったみたいなので修正しました！ 配布ファイルのsampleフォルダにお試し用のドキュメントファイルがあるのでぜひ使ってください。 サーバーの/flagファイルには秘密の情報が書いてあるけど大丈夫だよね...? We have fixed Extract Service 1 as it had vulnerabilities! Please feel free to use the sample document file in the "sample" folder of the distribution file for trial purposes. The secret information is written in the /flag file on the server, but it should be safe, right...?

## Objective

Reproduce the documented solution for Extract Service 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法
- 解法 (command 2)

## Tools

file

## Phases

### analysis: 解法

Extract Service 1ではファイルをアップロードするPOSTリクエストに含まれるtargetパラメーターは変更可能であったが、対策され固定のword/document.xmlといったパスが強制されるようになり、ファイルパスの細工で/flagファイルを取得できなくなっている。 ここで読み込まれるword/document.xmlファイルをSymbolic link File(シンボリックリンクファイル)に細工したzipファイルを用いることで、word/document.xmlファイルを取得すると/flagファイルが読み込まれるようにすることができる。 生成したexploit.zipファイルをdocxを指定してアップロードすれば/flagファイルを取得できる。 In Extract Service 1, the target parameter included in the POST request to upload the file was changeable, but it has been fixed to force the use of a fixed path

Documented artifact:
mkdir word
cd word
ln -s /flag document.xml
cd ../
7z a exploit.zip word

### analysis: 解法 (command 2)

Extract Service 1ではファイルをアップロードするPOSTリクエストに含まれるtargetパラメーターは変更可能であったが、対策され固定のword/document.xmlといったパスが強制されるようになり、ファイルパスの細工で/flagファイルを取得できなくなっている。 ここで読み込まれるword/document.xmlファイルをSymbolic link File(シンボリックリンクファイル)に細工したzipファイルを用いることで、word/document.xmlファイルを取得すると/flagファイルが読み込まれるようにすることができる。 生成したexploit.zipファイルをdocxを指定してアップロードすれば/flagファイルを取得できる。 In Extract Service 1, the target parameter included in the POST request to upload the file was changeable, but it has been fixed to force the use of a fixed path

Documented artifact:
mkdir word
cd word
ln -s /flag document.xml
cd ../
7z a exploit.zip word

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `web/extract2/README.md`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/web/extract2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Extract Service 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74A47ABD5B2050BE`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: web/extract1/README.md
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/web/extract1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

ドキュメントファイルの要約サービスをリリースしました！配布ファイルのsampleフォルダにお試し用のドキュメントファイルがあるのでぜひ使ってください。 サーバーの/flagファイルには秘密の情報が書いてあるけど大丈夫だよね...? どんなHTTPリクエストが送信されるのか見てみよう！ We have released a summary service for document files! Please feel free to use the sample document file in the "sample" folder of the distribution file for trial purposes. The secret information is written in the /flag file on the server, but it should be safe, right...? Let's see what kind of HTTP request is sent!

## Concept

ドキュメントファイルの要約サービスをリリースしました！配布ファイルのsampleフォルダにお試し用のドキュメントファイルがあるのでぜひ使ってください。 サーバーの/flagファイルには秘密の情報が書いてあるけど大丈夫だよね...? どんなHTTPリクエストが送信されるのか見てみよう！ We have released a summary service for document files! Please feel free to use the sample document file in the "sample" folder of the distribution file for trial purposes. The secret information is written in the /flag file on the server, but it should be safe, right...? Let's see what kind of HTTP request is sent!

## Objective

Reproduce the documented solution for Extract Service 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法
- 解法 (command 2)

## Tools

curl, file

## Phases

### analysis: 解法

ファイルをアップロードするPOSTリクエストに含まれるtargetパラメーターはフロントエンドからword/document.xmlといったパスで指定されている。 ファイルのアップロード後はドキュメントファイルをzipファイルとして解凍し、targetパラメーターのファイルを取得する。 ここを../../flagとすることで/flagファイルを取得することができる。 The target parameter included in the POST request to upload the file is specified in the path such as word/document.xml from the front end. After uploading the file, the document file is decompressed as a zip file, and the file specified in the target parameter is obtained. By setting it to ../../flag here, the /f

```bash
curl -X POST http://localhost:8080 -F "file=@sample/sample.docx" -F "target=../../flag"
```

### analysis: 解法 (command 2)

ファイルをアップロードするPOSTリクエストに含まれるtargetパラメーターはフロントエンドからword/document.xmlといったパスで指定されている。 ファイルのアップロード後はドキュメントファイルをzipファイルとして解凍し、targetパラメーターのファイルを取得する。 ここを../../flagとすることで/flagファイルを取得することができる。 The target parameter included in the POST request to upload the file is specified in the path such as word/document.xml from the front end. After uploading the file, the document file is decompressed as a zip file, and the file specified in the target parameter is obtained. By setting it to ../../flag here, the /f

```bash
curl -X POST http://localhost:8080 -F "file=@sample/sample.docx" -F "target=../../flag"
```

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `web/extract1/README.md`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/web/extract1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

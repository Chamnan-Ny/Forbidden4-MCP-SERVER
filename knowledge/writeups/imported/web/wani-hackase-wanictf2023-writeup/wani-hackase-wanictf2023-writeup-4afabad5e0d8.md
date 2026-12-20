# screenshot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1BDB6B7BD1B737E1`
> Repository: wani-hackase/wanictf2023-writeup
> Original path: web/screenshot/README.md
> Source: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/web/screenshot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

好きなウェブサイトのスクリーンショットを撮影してくれるアプリです。 An application that takes screenshots of your favorite websites.

## Concept

好きなウェブサイトのスクリーンショットを撮影してくれるアプリです。 An application that takes screenshots of your favorite websites.

## Objective

Reproduce the documented solution for screenshot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法
- 解法 (command 2)
- 解法 (command 3)

## Tools

file

## Phases

### analysis: 解法

English follows Japanese. まずはアプリケーションの概要を確認します。 URLを指定するとそのページのスクリーンショットをPNG画像として返してくれるアプリです。 URLは /api/screenshot?url=https%3A%2F%2Fwww.google.com%2F のようにGETパラメータで指定します。 バックエンドはJavaScript (Node.js)で実装されており、Headless Chromiumでページを開いて内容をレンダリングしています。 フラグは/flag.txtに格納されています。 ユーザーが指定したURLにサーバーがアクセスするアプリケーションにおいては、SSRF (Server Side Request Forgery)と呼ばれる攻撃手法が知られています。 SSRF(Server Side Request Forgery)徹底入門 | 徳丸浩の日記 Chromeでは、file:///etc/passwdのようにfile://で始まるURLを使ってローカルファイルの内容を表示することができます。この問題ではこれを使い、file:

```js
if (!req.query.url.includes("http") || req.query.url.includes("file")) {
  res.status(400).send("Bad Request");
  return;
}
```

### analysis: 解法 (command 2)

English follows Japanese. まずはアプリケーションの概要を確認します。 URLを指定するとそのページのスクリーンショットをPNG画像として返してくれるアプリです。 URLは /api/screenshot?url=https%3A%2F%2Fwww.google.com%2F のようにGETパラメータで指定します。 バックエンドはJavaScript (Node.js)で実装されており、Headless Chromiumでページを開いて内容をレンダリングしています。 フラグは/flag.txtに格納されています。 ユーザーが指定したURLにサーバーがアクセスするアプリケーションにおいては、SSRF (Server Side Request Forgery)と呼ばれる攻撃手法が知られています。 SSRF(Server Side Request Forgery)徹底入門 | 徳丸浩の日記 Chromeでは、file:///etc/passwdのようにfile://で始まるURLを使ってローカルファイルの内容を表示することができます。この問題ではこれを使い、file:

```js
console.log(req.query.url) // => "file:///flag.txt"
console.log(req.query.url.includes("http")) // => 文字列に"http"が含まれるか (false)
console.log(req.query.url.includes("file")) // => 文字列に"file"が含まれるか (true)
```

### analysis: 解法 (command 3)

English follows Japanese. まずはアプリケーションの概要を確認します。 URLを指定するとそのページのスクリーンショットをPNG画像として返してくれるアプリです。 URLは /api/screenshot?url=https%3A%2F%2Fwww.google.com%2F のようにGETパラメータで指定します。 バックエンドはJavaScript (Node.js)で実装されており、Headless Chromiumでページを開いて内容をレンダリングしています。 フラグは/flag.txtに格納されています。 ユーザーが指定したURLにサーバーがアクセスするアプリケーションにおいては、SSRF (Server Side Request Forgery)と呼ばれる攻撃手法が知られています。 SSRF(Server Side Request Forgery)徹底入門 | 徳丸浩の日記 Chromeでは、file:///etc/passwdのようにfile://で始まるURLを使ってローカルファイルの内容を表示することができます。この問題ではこれを使い、file:

```js
console.log(req.query.url) // => ["abc", "def"]
console.log(req.query.url.includes("http")) // => 配列に"http"という要素が含まれるか (false)
console.log(req.query.url.includes("file")) // => 配列に"file"という要素が含まれるか (false)
```

## Source

- Repository: `wani-hackase/wanictf2023-writeup`
- Path: `web/screenshot/README.md`
- Commit: `39978054d5e1d7682d79daf8da2ffa1b2cf059cb`
- URL: https://github.com/wani-hackase/wanictf2023-writeup/blob/39978054d5e1d7682d79daf8da2ffa1b2cf059cb/web/screenshot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# memo4b - Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-07F6E2F3CC041097`
> Repository: SECCON/SECCON_Beginners_CTF_2025
> Original path: web/memo4b/writeup.md
> Source: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/web/memo4b/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SECCON Beginners CTF 2025
**Difficulty:** 

## Description

memo4bは、シンプルなメモ共有アプリケーションです。この問題では、絵文字機能の脆弱性を利用します。具体的には、異なるURLパーサーを組み合わせて使用することで、XSSを引き起こすができます。

## Concept

memo4bは、シンプルなメモ共有アプリケーションです。この問題では、絵文字機能の脆弱性を利用します。具体的には、異なるURLパーサーを組み合わせて使用することで、XSSを引き起こすができます。

## Objective

Reproduce the documented solution for memo4b - Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法
- 解法 (command 2)
- 解法 (command 3)

## Tools

python

## Phases

### analysis: 解法

アプリケーションには2種類の絵文字機能があります： 1. 通常の絵文字: :smile: → 😊 2. URL絵文字: :https://example.com/image.png: → app.jsのprocessEmojis関数を確認すると、URL絵文字の処理で2つの異なるURLライブラリが使用されています： この実装では： WHATWG URLでベースのURLを安全に抽出 url-parseでフラグメント部分(#以降)を取得 両者を結合して最終的なURLを生成 url-parseライブラリは、フラグメント内の特殊文字（特に"）をエンコードしません。これにより、以下のような攻撃が可能になります： このペイロードは以下のHTMLに変換されます： "によってsrc属性が閉じられ、onerror属性が追加されることでXSSが成立します。 管理者のフラグを外部に送信するペイロードを作成します。ただし、JavaScriptコード内に:が含まれると絵文字の処理が正しく動作しないため、Base64エンコードを使用します： 上記のペイロードを含むメモを投稿し、管理者ボットに投稿したメモのIDを入力

```javascript
if (name.match(/^https?:\/\//)) {
  try {
    const urlObj = new URL(name);  // WHATWG URL (安全)
    const baseUrl = urlObj.origin + urlObj.pathname;
    const parsed = parse(name);     // url-parse (脆弱)
    const fragment = parsed.hash || '';
    const imgUrl = baseUrl + fragment;
    
    return ``;
  } catch (e) {
    return match;
  }
}
```

### analysis: 解法 (command 2)

アプリケーションには2種類の絵文字機能があります： 1. 通常の絵文字: :smile: → 😊 2. URL絵文字: :https://example.com/image.png: → app.jsのprocessEmojis関数を確認すると、URL絵文字の処理で2つの異なるURLライブラリが使用されています： この実装では： WHATWG URLでベースのURLを安全に抽出 url-parseでフラグメント部分(#以降)を取得 両者を結合して最終的なURLを生成 url-parseライブラリは、フラグメント内の特殊文字（特に"）をエンコードしません。これにより、以下のような攻撃が可能になります： このペイロードは以下のHTMLに変換されます： "によってsrc属性が閉じられ、onerror属性が追加されることでXSSが成立します。 管理者のフラグを外部に送信するペイロードを作成します。ただし、JavaScriptコード内に:が含まれると絵文字の処理が正しく動作しないため、Base64エンコードを使用します： 上記のペイロードを含むメモを投稿し、管理者ボットに投稿したメモのIDを入力

Documented artifact:
:https://example.com/x.jpg#" onerror="alert(1)" x=":

### analysis: 解法 (command 3)

アプリケーションには2種類の絵文字機能があります： 1. 通常の絵文字: :smile: → 😊 2. URL絵文字: :https://example.com/image.png: → app.jsのprocessEmojis関数を確認すると、URL絵文字の処理で2つの異なるURLライブラリが使用されています： この実装では： WHATWG URLでベースのURLを安全に抽出 url-parseでフラグメント部分(#以降)を取得 両者を結合して最終的なURLを生成 url-parseライブラリは、フラグメント内の特殊文字（特に"）をエンコードしません。これにより、以下のような攻撃が可能になります： このペイロードは以下のHTMLに変換されます： "によってsrc属性が閉じられ、onerror属性が追加されることでXSSが成立します。 管理者のフラグを外部に送信するペイロードを作成します。ただし、JavaScriptコード内に:が含まれると絵文字の処理が正しく動作しないため、Base64エンコードを使用します： 上記のペイロードを含むメモを投稿し、管理者ボットに投稿したメモのIDを入力

Documented artifact:

## Source

- Repository: `SECCON/SECCON_Beginners_CTF_2025`
- Path: `web/memo4b/writeup.md`
- Commit: `4634eb65935a085def1c88abab2c67752d5fe822`
- URL: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/web/memo4b/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

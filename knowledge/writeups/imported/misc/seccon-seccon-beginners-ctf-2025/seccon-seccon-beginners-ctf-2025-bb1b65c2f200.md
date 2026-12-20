# kingyo sukui

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-09412252DB6E8DDE`
> Repository: SECCON/SECCON_Beginners_CTF_2025
> Original path: misc/kingyo_sukui/writeup.md
> Source: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/misc/kingyo_sukui/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SECCON Beginners CTF 2025
**Difficulty:** 

## Description

普通にやってもクリアできないので、JavaScriptのソースコードを閲覧します。開発者ツールからソースコードを閲覧すると、script.jsというファイルがあります。 このファイルでは金魚すくいゲームのソースコードが書かれていますが、フラグはこのように暗号化されています。 また、暗号化されたフラグを復号するソースコードも存在します。 この関数を利用すると、フラグが取れそうです。this.secretKeyやthis.encryptedFlagの部分を書き換えて、復号関数を実行します。 これを開発者ツールのコンソール機能や、Node.jsなどを用いて実行すると、フラグが手に入ります。 <REDACTED_FLAG>

## Concept

普通にやってもクリアできないので、JavaScriptのソースコードを閲覧します。開発者ツールからソースコードを閲覧すると、script.jsというファイルがあります。 このファイルでは金魚すくいゲームのソースコードが書かれていますが、フラグはこのように暗号化されています。 また、暗号化されたフラグを復号するソースコードも存在します。 この関数を利用すると、フラグが取れそうです。this.secretKeyやthis.encryptedFlagの部分を書き換えて、復号関数を実行します。 これを開発者ツールのコンソール機能や、Node.jsなどを用いて実行すると、フラグが手に入ります。 <REDACTED_FLAG>

## Objective

Reproduce the documented solution for kingyo sukui and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法
- 解法 (command 2)
- 解法 (command 3)

## Phases

### analysis: 解法

普通にやってもクリアできないので、JavaScriptのソースコードを閲覧します。開発者ツールからソースコードを閲覧すると、script.jsというファイルがあります。 このファイルでは金魚すくいゲームのソースコードが書かれていますが、フラグはこのように暗号化されています。 また、暗号化されたフラグを復号するソースコードも存在します。 この関数を利用すると、フラグが取れそうです。this.secretKeyやthis.encryptedFlagの部分を書き換えて、復号関数を実行します。 これを開発者ツールのコンソール機能や、Node.jsなどを用いて実行すると、フラグが手に入ります。 <REDACTED_FLAG>

```js
this.encryptedFlag = "CB0IUxsUCFhWEl9RBUAZWBM=";
this.secretKey = "a2luZ3lvZmxhZzIwMjU=";
```

### analysis: 解法 (command 2)

普通にやってもクリアできないので、JavaScriptのソースコードを閲覧します。開発者ツールからソースコードを閲覧すると、script.jsというファイルがあります。 このファイルでは金魚すくいゲームのソースコードが書かれていますが、フラグはこのように暗号化されています。 また、暗号化されたフラグを復号するソースコードも存在します。 この関数を利用すると、フラグが取れそうです。this.secretKeyやthis.encryptedFlagの部分を書き換えて、復号関数を実行します。 これを開発者ツールのコンソール機能や、Node.jsなどを用いて実行すると、フラグが手に入ります。 <REDACTED_FLAG>

```js
decryptFlag() {
  try {
    const key = atob(this.secretKey);
    const encryptedBytes = atob(this.encryptedFlag);
    let decrypted = "";
    for (let i = 0; i < encryptedBytes.length; i++) {
      const keyChar = key.charCodeAt(i % key.length);
      const encryptedChar = encryptedBytes.charCodeAt(i);
      decrypted += String.fromCharCode(encryptedChar ^ keyChar);
    }
    return decrypted;
  } catch (error) {
    return "decrypt error";
  }
}
```

### analysis: 解法 (command 3)

普通にやってもクリアできないので、JavaScriptのソースコードを閲覧します。開発者ツールからソースコードを閲覧すると、script.jsというファイルがあります。 このファイルでは金魚すくいゲームのソースコードが書かれていますが、フラグはこのように暗号化されています。 また、暗号化されたフラグを復号するソースコードも存在します。 この関数を利用すると、フラグが取れそうです。this.secretKeyやthis.encryptedFlagの部分を書き換えて、復号関数を実行します。 これを開発者ツールのコンソール機能や、Node.jsなどを用いて実行すると、フラグが手に入ります。 <REDACTED_FLAG>

```js
function decryptFlag(encryptedFlag, secretKey) { // changed
  try {
    const key = atob(secretKey); // changed
    const encryptedBytes = atob(encryptedFlag); // changed
    let decrypted = "";
    for (let i = 0; i < encryptedBytes.length; i++) {
      const keyChar = key.charCodeAt(i % key.length);
      const encryptedChar = encryptedBytes.charCodeAt(i);
      decrypted += String.fromCharCode(encryptedChar ^ keyChar);
    }
    return decrypted;
  } catch (error) {
    return "decrypt error";
  }
}

const encryptedFlag = "CB0IUxsUCFhWEl9RBUAZWBM=";
const secretKey = "a2luZ3lvZmxhZzIwMjU=";

console.log(decryptFlag(encryptedFlag, secretKey));
```

## Source

- Repository: `SECCON/SECCON_Beginners_CTF_2025`
- Path: `misc/kingyo_sukui/writeup.md`
- Commit: `4634eb65935a085def1c88abab2c67752d5fe822`
- URL: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/misc/kingyo_sukui/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

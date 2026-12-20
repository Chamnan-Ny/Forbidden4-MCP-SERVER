# login4b

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E62C6FA18F48747`
> Repository: SECCON/SECCON_Beginners_CTF_2025
> Original path: web/login4b/writeup.md
> Source: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/web/login4b/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SECCON Beginners CTF 2025
**Difficulty:** 

## Description

sessionを偽造したりすることは基本的に難しいので、他の方法でadminのセッション情報を取得することを目指します。そこで、/api/reset-passwordに着目すると、パスワードリセット機能が実装されておらず、代わりにリセットが成功したユーザのセッション情報を返しています。これを利用して、adminのセッション情報を取得します。 しかし、パスワードリセットを成功させるには、リセットトークンを用意し、リクエストボディに入れる必要があります。リセットトークンは/api/reset-requestで生成されますが、ユーザに返されることはありません(本来はメールなどで送信されますが、この機能も未実装になっています)。 パスワードリセット機能のリセットトークンの検証をバイパスすることを目指します。リセットトークンの検証はdb.validateResetTokenByUsername関数で行われています。 db.validateResetTokenByUsername関数ではusernameとtokenを用いて、usersテーブルのreset_tokenが一致するカラムがあるかどうかを確認しています。 また、tokenはこのように生成されています。 つまり、tokenのフォーマットはtimestamp_uuidとなっています。 ここで、mysqlの暗黙的な型キャストによる仕様を利用します。少し非自明かもしれませんが、MySQLでは以下のような挙動をします。 tokenの先頭の値はtimestampとなっているので、timestampを推測することができれば、tokenを作成する

## Concept

sessionを偽造したりすることは基本的に難しいので、他の方法でadminのセッション情報を取得することを目指します。そこで、/api/reset-passwordに着目すると、パスワードリセット機能が実装されておらず、代わりにリセットが成功したユーザのセッション情報を返しています。これを利用して、adminのセッション情報を取得します。 しかし、パスワードリセットを成功させるには、リセットトークンを用意し、リクエストボディに入れる必要があります。リセットトークンは/api/reset-requestで生成されますが、ユーザに返されることはありません(本来はメールなどで送信されますが、この機能も未実装になっています)。 パスワードリセット機能のリセットトークンの検証をバイパスすることを目指します。リセットトークンの検証はdb.validateResetTokenByUsername関数で行われています。 db.validateResetTokenByUsername関数ではusernameとtokenを用いて、usersテーブルのreset_tokenが一致するカラムがあるかどうかを確認しています。 また、tokenはこのように生成されています。 つまり、tokenのフォーマットはtimestamp_uuidとなっています。 ここで、mysqlの暗黙的な型キャストによる仕様を利用します。少し非自明かもしれませんが、MySQLでは以下のような挙動をします。 tokenの先頭の値はtimestampとなっているので、timestampを推測することができれば、tokenを作成する

## Objective

Reproduce the documented solution for login4b and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解法
- 解法 (command 2)

## Tools

python

## Phases

### analysis: 解法

sessionを偽造したりすることは基本的に難しいので、他の方法でadminのセッション情報を取得することを目指します。そこで、/api/reset-passwordに着目すると、パスワードリセット機能が実装されておらず、代わりにリセットが成功したユーザのセッション情報を返しています。これを利用して、adminのセッション情報を取得します。 しかし、パスワードリセットを成功させるには、リセットトークンを用意し、リクエストボディに入れる必要があります。リセットトークンは/api/reset-requestで生成されますが、ユーザに返されることはありません(本来はメールなどで送信されますが、この機能も未実装になっています)。 パスワードリセット機能のリセットトークンの検証をバイパスすることを目指します。リセットトークンの検証はdb.validateResetTokenByUsername関数で行われています。 db.validateResetTokenByUsername関数ではusernameとtokenを用いて、usersテーブルのreset_tokenが一致するカラムがあるかどうかを

Documented artifact:
// TODO: implement
// await db.updatePasswordByUsername(username, newPassword);

// TODO: remove this
const user = await db.findUser(username);
if (!user) {
    return res.status(401).json({ error: "Invalid username" });
}
req.session.userId = user.userid;
req.session.username = user.username;

**Expected:** async validateResetTokenByUsername(
  username: string,
  token: <REDACTED_SECRET>
): Promise {
  await this.initialized;
  const [rows] = (await this.pool.execute(
    "SELECT COUNT(*) as count FROM users WHERE username = ? AND reset_token = ?",
    [username, token]
  )) as [any[], mysql.FieldPacket[]];
  return rows[0].count > 0;
}
...
async generateResetToken(userid: number): Promise {
  await this.initialized;
  const timestamp = Math.floor(Date.now() / 1000);
  const token = `${timestamp}_${uuidv4()}`;

  await this.pool.execute(
    "UPDATE users SET reset_token = ? WHERE userid = ?",
    [token, userid]
  );
  return token;
}

### analysis: 解法 (command 2)

sessionを偽造したりすることは基本的に難しいので、他の方法でadminのセッション情報を取得することを目指します。そこで、/api/reset-passwordに着目すると、パスワードリセット機能が実装されておらず、代わりにリセットが成功したユーザのセッション情報を返しています。これを利用して、adminのセッション情報を取得します。 しかし、パスワードリセットを成功させるには、リセットトークンを用意し、リクエストボディに入れる必要があります。リセットトークンは/api/reset-requestで生成されますが、ユーザに返されることはありません(本来はメールなどで送信されますが、この機能も未実装になっています)。 パスワードリセット機能のリセットトークンの検証をバイパスすることを目指します。リセットトークンの検証はdb.validateResetTokenByUsername関数で行われています。 db.validateResetTokenByUsername関数ではusernameとtokenを用いて、usersテーブルのreset_tokenが一致するカラムがあるかどうかを

Documented artifact:
SELECT "1234567890_53cr37_t0k3n" = 1234567890; # => true

**Expected:** async validateResetTokenByUsername(
  username: string,
  token: <REDACTED_SECRET>
): Promise {
  await this.initialized;
  const [rows] = (await this.pool.execute(
    "SELECT COUNT(*) as count FROM users WHERE username = ? AND reset_token = ?",
    [username, token]
  )) as [any[], mysql.FieldPacket[]];
  return rows[0].count > 0;
}
...
async generateResetToken(userid: number): Promise {
  await this.initialized;
  const timestamp = Math.floor(Date.now() / 1000);
  const token = `${timestamp}_${uuidv4()}`;

  await this.pool.execute(
    "UPDATE users SET reset_token = ? WHERE userid = ?",
    [token, userid]
  );
  return token;
}

## Source

- Repository: `SECCON/SECCON_Beginners_CTF_2025`
- Path: `web/login4b/writeup.md`
- Commit: `4634eb65935a085def1c88abab2c67752d5fe822`
- URL: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/web/login4b/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# 2016ZCTF-android1-200题解

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A7FAD1B2910A46AE`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2016ZCTF/android1-200/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2016ZCTF/android1-200/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 ZCTF
**Difficulty:** 

## Description

Public 2016 zctf write-up for 2016ZCTF-android1-200题解.

## Concept

Public 2016 zctf write-up for 2016ZCTF-android1-200题解.

## Objective

Reproduce the documented solution for 2016ZCTF-android1-200题解 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
public void attemptLogin() {
	String username = this.mEmailView.getText().toString();
	String password = <REDACTED_SECRET>;
	View focusView;
	if (!TextUtils.isEmpty(password) && !isPasswordValid(password)) {
		this.mPasswordView.setError("Password Too Short");
		focusView = this.mPasswordView;
	} else if (TextUtils.isEmpty(username)) {
		this.mEmailView.setError("User name is NULL");
		focusView = this.mEmailView;
	} else if (!isEmailValid(username)) {
		this.mEmailView.setError("Error");
		focusView = this.mEmailView;
	} else if (new Auth().auth(this, username + password, databaseopt()) == 1) {
		Toast.makeText(getApplicationContext(), getString(R.string.Auth_Success), 0).show();
		OpenNewActivity(password);
	} else {
		Toast.makeText(getApplicationContext(), getString(R.string.Auth_Fail), 0).show();
	}
}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
private boolean isEmailValid(String email) {
	return true;
}

private boolean isPasswordValid(String password) {
	return password.length() > 4;
}

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
public String databaseopt() {
	String DB_PATH = getString(R.string.DB_PATH);
	String DB_NAME = getString(R.string.DB_NAME);
	File f = new File(DB_PATH);
	if (!f.exists()) {
		f.mkdir();
	}
	try {
		InputStream is = getBaseContext().getAssets().open(DB_NAME);
		OutputStream os = new FileOutputStream(DB_PATH + DB_NAME);
		byte[] buffer = new byte[1024];
		while (true) {
			int length = is.read(buffer);
			if (length  0) {
		cursor.moveToFirst();
		try {
			strtest = new String(cursor.getBlob(0), "utf-8").trim();
		} catch (Exception e2) {
			e2.printStackTrace();
		}
	}
	cursor.close();
	return strtest;
}

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
key.db
/data/data/com.zctf.app/databases/

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
select key from key where id=0

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
public int auth(Context context, String input, String password1) {
	byte[] result = encrypt(new StringBuffer(input).reverse().toString().getBytes(), password1);
	try {
		InputStream is = context.getAssets().open(context.getString(R.string.flag_bin));
		byte[] buffer = new byte[64];
		do {
		} while (is.read(buffer) > 0);
		is.close();
		int i = 0;
		while (i < buffer.length && i < result.length) {
			if (i < buffer.length && i < result.length && buffer[i] != result[i]) {
				return 0;
			}
			i++;
		}
	} catch (IOException e) {
		e.printStackTrace();
	}
	return 1;
}

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2016ZCTF/android1-200/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2016ZCTF/android1-200/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

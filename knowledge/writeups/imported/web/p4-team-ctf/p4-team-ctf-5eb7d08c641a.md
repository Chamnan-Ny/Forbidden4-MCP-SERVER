# Gunshop 1 (re/web, 273p, 10 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9DC19B879D35F23E`
> Repository: p4-team/ctf
> Original path: 2018-11-24-asis-finals/re_gunshop/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-11-24-asis-finals/re_gunshop/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2018 11 24 Asis Finals
**Difficulty:** 

## Description

Public 2018 11 24 asis finals write-up for Gunshop 1 (re/web, 273p, 10 solved).

## Concept

Public 2018 11 24 asis finals write-up for Gunshop 1 (re/web, 273p, 10 solved).

## Objective

Reproduce the documented solution for Gunshop 1 (re/web, 273p, 10 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```java
PackageInfo packageInfo = context.getPackageManager().getPackageInfo(str, 64);
if (packageInfo.signatures.length == 1) {
    str2 = base64(MessageDigest.getInstance("SHA-256").digest(packageInfo.signatures[0].toByteArray())).substring(0, 16);
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
f18a = C0018m.decryptFile("configUrl", (Context) this);
this.f22q = C0018m.decryptFile("configKey", (Context) this);

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
s = requests.session()
key = "123456789as23456"
payload = json.dumps({"username": "alfredo", "password": "YhFyP$d*epmj9PUz", "device-id": "1235"})
aes = AES.new(key, AES.MODE_ECB)
payload = base64.b64encode(aes.encrypt(pad(payload)))
r = s.post("https://darkbloodygunshop.asisctf.com/startSession", verify=False, data={"user_data": payload})
result = r.text.decode("base64")
result = aes.decrypt(result)[:-5]
print(result)
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** {"key": "9a533b1465af2b63de48494c93041d92", "deviceId": "1235", "flag1": "<REDACTED_FLAG>", "list": [{"pic": "1.jpg", "id": "GN12-34", "name": "Tiny Killer", "description": "Excellent choise for silent killers."}, {"pic": "2.jpg", "id": "GN12-301", "name": "Gru Gun", "description": "A magic underground weapon."}, {"pic": "3.png", "id": "GN12-1F52B", "name": "U+1F52B", "description": "Powerfull electronic gun. Usefull in chat rooms and twitter."}, {"pic": "4.jpeg", "id": "GN12-1", "name": "HV-Penetrator", "description": "The Gun of future."}, {"pic": "5.jpg", "id": "GN12-90", "name": "Riffle", "description": "Protect your self with me."}, {"pic": "6.png", "id": "GN12-21", "name": "Gun Shop Subscription", "description": "Subscription 1 month to gun shop."}, {"pic": "7.png", "id": "GN12-1002", "name": "GunSet", "description": "A Set of weapons, useful for assassins."}]}

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
obj = json.loads(result)
key = obj["key"].decode("hex")

payload = json.dumps({"gunId": "GN12-21"})
aes = AES.new(key, AES.MODE_ECB)
payload = base64.b64encode(aes.encrypt(pad(payload)))
r = s.post("https://darkbloodygunshop.asisctf.com/selectGun", verify=False, data={"user_data": payload})
print(r.text)
result = r.text.decode("base64")
result = aes.decrypt(result)
print(result)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** {"shop": {"name": "City Center Shop", "url": "http://{target_ip}:42151/DBdwGcbFDApx93J3"}}

## Source

- Repository: `p4-team/ctf`
- Path: `2018-11-24-asis-finals/re_gunshop/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-11-24-asis-finals/re_gunshop/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

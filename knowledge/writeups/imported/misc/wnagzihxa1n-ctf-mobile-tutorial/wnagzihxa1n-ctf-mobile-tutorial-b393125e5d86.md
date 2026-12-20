# 2017SSCTF-加密勒索软件

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3F1179B82B3150DE`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2017SSCTF/加密勒索软件-100/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2017SSCTF/加密勒索软件-100/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2017 SSCTF
**Difficulty:** 

## Description

压缩包内有一个Excel表格文件，打开显示损坏，猜测可能加密了，JEB载入APK样本，发现仅仅是Java层做处理，第一次打开应用的时候，会读取Sharedpreferences文件的isEncryptrd字段，第一次读取该字段，该字段为0，所以会要求用户输入6位数字作为密码 在输入密码后，除了把isEncrypted改为1之外，就没有其它的操作了 当第二次输入密码，会调用check2()进行处理 check2()函数在判断密码是否为空以及长度是否为6之后，调用了verify2()函数 verify2()函数有两个参数，第一个参数通过函数调用的返回值来确定 ToolsUtils.getSignInfo()获取该应用签名的32位MD5值 verify2()函数第二个参数是一个写死的MD5值 verify2()函数的校验过程看上去比较复杂 在这里纠结了一会儿，感觉乱糟糟的 后来实现想不下去了，于是决定看一下后面的代码，发现了这是一个坑 在前面的代码中，check2()调用verify2()，但是在校验通过后，并没有对Excel表格文件的解密处理等操作，也没有读取文件相关的代码 这就尴尬了。。。。。。 在上下翻看代码的过程中，发现有读取文件的操作函数，通过k1数组跟ctf1_encode.xlsx进行异或，相隔256个字节异或一次 找到k1的定义，并没有进行初始化 发现k1的初始化是在一个函数里进行的，这里的arg11应该就是输入的6位密码 6位的数字，爆破一下应该是可以的。。。。。。 应该是。。。。。。可以。。。。。。的。。。。。。 6位数爆破出来的样本仿佛有点多。。。。。。 有点。

## Concept

压缩包内有一个Excel表格文件，打开显示损坏，猜测可能加密了，JEB载入APK样本，发现仅仅是Java层做处理，第一次打开应用的时候，会读取Sharedpreferences文件的isEncryptrd字段，第一次读取该字段，该字段为0，所以会要求用户输入6位数字作为密码 在输入密码后，除了把isEncrypted改为1之外，就没有其它的操作了 当第二次输入密码，会调用check2()进行处理 check2()函数在判断密码是否为空以及长度是否为6之后，调用了verify2()函数 verify2()函数有两个参数，第一个参数通过函数调用的返回值来确定 ToolsUtils.getSignInfo()获取该应用签名的32位MD5值 verify2()函数第二个参数是一个写死的MD5值 verify2()函数的校验过程看上去比较复杂 在这里纠结了一会儿，感觉乱糟糟的 后来实现想不下去了，于是决定看一下后面的代码，发现了这是一个坑 在前面的代码中，check2()调用verify2()，但是在校验通过后，并没有对Excel表格文件的解密处理等操作，也没有读取文件相关的代码 这就尴尬了。。。。。。 在上下翻看代码的过程中，发现有读取文件的操作函数，通过k1数组跟ctf1_encode.xlsx进行异或，相隔256个字节异或一次 找到k1的定义，并没有进行初始化 发现k1的初始化是在一个函数里进行的，这里的arg11应该就是输入的6位密码 6位的数字，爆破一下应该是可以的。。。。。。 应该是。。。。。。可以。。。。。。的。。。。。。 6位数爆破出来的样本仿佛有点多。。。。。。 有点。

## Objective

Reproduce the documented solution for 2017SSCTF-加密勒索软件 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x01 分析
- 0x01 分析 (command 2)
- 0x01 分析 (command 3)

## Tools

file

## Phases

### analysis: 0x01 分析

压缩包内有一个Excel表格文件，打开显示损坏，猜测可能加密了，JEB载入APK样本，发现仅仅是Java层做处理，第一次打开应用的时候，会读取Sharedpreferences文件的isEncryptrd字段，第一次读取该字段，该字段为0，所以会要求用户输入6位数字作为密码 在输入密码后，除了把isEncrypted改为1之外，就没有其它的操作了 当第二次输入密码，会调用check2()进行处理 check2()函数在判断密码是否为空以及长度是否为6之后，调用了verify2()函数 verify2()函数有两个参数，第一个参数通过函数调用的返回值来确定 ToolsUtils.getSignInfo()获取该应用签名的32位MD5值 verify2()函数第二个参数是一个写死的MD5值 verify2()函数的校验过程看上去比较复杂 在这里纠结了一会儿，感觉乱糟糟的 后来实现想不下去了，于是决定看一下后面的代码，发现了这是一个坑 在前面的代码中，check2()调用verify2()，但是在校验通过后，并没有对Excel表格文件的解密处理等操作，也没有读取文件相关的代码 这就尴尬了。。

Documented artifact:
private boolean check2(String arg5) {
    boolean v0 = false;
    if(arg5 == null || (arg5.isEmpty()) || arg5.length() != 6) {
        Toast.makeText(((Context)this), 2131034115, 0).show();
    }
    else {
        this.getSign(((Context)this));
        v0 = this.verify2(this.getSign(((Context)this)), this.SIGN_MD5);
    }

    return v0;
}

**Expected:** Main.this.check2(Main.this.flagView.getText().toString())
...
private byte[] k1;

### analysis: 0x01 分析 (command 2)

压缩包内有一个Excel表格文件，打开显示损坏，猜测可能加密了，JEB载入APK样本，发现仅仅是Java层做处理，第一次打开应用的时候，会读取Sharedpreferences文件的isEncryptrd字段，第一次读取该字段，该字段为0，所以会要求用户输入6位数字作为密码 在输入密码后，除了把isEncrypted改为1之外，就没有其它的操作了 当第二次输入密码，会调用check2()进行处理 check2()函数在判断密码是否为空以及长度是否为6之后，调用了verify2()函数 verify2()函数有两个参数，第一个参数通过函数调用的返回值来确定 ToolsUtils.getSignInfo()获取该应用签名的32位MD5值 verify2()函数第二个参数是一个写死的MD5值 verify2()函数的校验过程看上去比较复杂 在这里纠结了一会儿，感觉乱糟糟的 后来实现想不下去了，于是决定看一下后面的代码，发现了这是一个坑 在前面的代码中，check2()调用verify2()，但是在校验通过后，并没有对Excel表格文件的解密处理等操作，也没有读取文件相关的代码 这就尴尬了。。

Documented artifact:
private String getSign(Context arg2) {
    return ToolsUtils.getSignInfo(arg2, "com.seclover.ctf1");
}

**Expected:** Main.this.check2(Main.this.flagView.getText().toString())
...
private byte[] k1;

### analysis: 0x01 分析 (command 3)

压缩包内有一个Excel表格文件，打开显示损坏，猜测可能加密了，JEB载入APK样本，发现仅仅是Java层做处理，第一次打开应用的时候，会读取Sharedpreferences文件的isEncryptrd字段，第一次读取该字段，该字段为0，所以会要求用户输入6位数字作为密码 在输入密码后，除了把isEncrypted改为1之外，就没有其它的操作了 当第二次输入密码，会调用check2()进行处理 check2()函数在判断密码是否为空以及长度是否为6之后，调用了verify2()函数 verify2()函数有两个参数，第一个参数通过函数调用的返回值来确定 ToolsUtils.getSignInfo()获取该应用签名的32位MD5值 verify2()函数第二个参数是一个写死的MD5值 verify2()函数的校验过程看上去比较复杂 在这里纠结了一会儿，感觉乱糟糟的 后来实现想不下去了，于是决定看一下后面的代码，发现了这是一个坑 在前面的代码中，check2()调用verify2()，但是在校验通过后，并没有对Excel表格文件的解密处理等操作，也没有读取文件相关的代码 这就尴尬了。。

Documented artifact:
public static String getSignInfo(Context arg3, String arg4) {
    String v1;
    try {
        v1 = ToolsUtils.md5(Integer.toString(arg3.getPackageManager().getPackageInfo(arg4, 64).signatures[0].hashCode(), 16));
    }
    catch(Exception v0) {
        v0.printStackTrace();
        v1 = "invalid";
    }

    return v1;
}

**Expected:** Main.this.check2(Main.this.flagView.getText().toString())
...
private byte[] k1;

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2017SSCTF/加密勒索软件-100/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2017SSCTF/加密勒索软件-100/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

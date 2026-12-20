# 2015XCTF-RCTF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-733B5D20DE08A05F`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2015XCTF-RCTF/flag-system-100/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2015XCTF-RCTF/flag-system-100/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2015 XCTF RCTF
**Difficulty:** 

## Description

第一个坑，先判断这是个啥玩意，file没看出来，但是应该是有的 后来查看16进制格式，才发现这是个Android Backup文件 能搜到搞这玩意的文章确实是不多，这里根据外国网友提供的方法，我们来一发 解压生成一个apps文件夹，查看一下文件树，发现有一个BOOKS.db，这一定是个关键文件 再翻其余文件夹，发现有两个APK文件，在反编译查看代码后，确定com.example.mybackup这个比较有用 在简单的分析过后，可以确定的是，这个BOOKS.db用了sqlcipher加密了，秘钥的生成方式如下 getSign()方法如下 然后SHA1加密 那么我们只需要写个APP去获取即可，只需要把getSign()方法中间的equals()方法里的参数换成样本的包名即可 然后获取到加密秘钥 获取到秘钥，接下来写个APP去解密 首先将样本里的lib文件拷贝到工程的jniLibs文件夹里，再从下面的地址下载对应的jar包，解压后将三个jar包放到libs文件夹下 各种搞定文件的结构应该是这样的 然后写代码 添加权限 先把BOOKS.db文件push到/sdcard/路径下，然后运行APP，即可在/sdcard/下看到解密后的数据库文件，最后pull到本地 使用sqlcipher.exe可视化工具打开 再结合要求，Flag：<REDACTED_FLAG>

## Concept

第一个坑，先判断这是个啥玩意，file没看出来，但是应该是有的 后来查看16进制格式，才发现这是个Android Backup文件 能搜到搞这玩意的文章确实是不多，这里根据外国网友提供的方法，我们来一发 解压生成一个apps文件夹，查看一下文件树，发现有一个BOOKS.db，这一定是个关键文件 再翻其余文件夹，发现有两个APK文件，在反编译查看代码后，确定com.example.mybackup这个比较有用 在简单的分析过后，可以确定的是，这个BOOKS.db用了sqlcipher加密了，秘钥的生成方式如下 getSign()方法如下 然后SHA1加密 那么我们只需要写个APP去获取即可，只需要把getSign()方法中间的equals()方法里的参数换成样本的包名即可 然后获取到加密秘钥 获取到秘钥，接下来写个APP去解密 首先将样本里的lib文件拷贝到工程的jniLibs文件夹里，再从下面的地址下载对应的jar包，解压后将三个jar包放到libs文件夹下 各种搞定文件的结构应该是这样的 然后写代码 添加权限 先把BOOKS.db文件push到/sdcard/路径下，然后运行APP，即可在/sdcard/下看到解密后的数据库文件，最后pull到本地 使用sqlcipher.exe可视化工具打开 再结合要求，Flag：<REDACTED_FLAG>

## Objective

Reproduce the documented solution for 2015XCTF-RCTF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 0x01 分析
- 0x01 分析 (command 2)
- 0x01 分析 (command 3)
- 0x02 小结

## Tools

file

## Phases

### analysis: 0x01 分析

第一个坑，先判断这是个啥玩意，file没看出来，但是应该是有的 后来查看16进制格式，才发现这是个Android Backup文件 能搜到搞这玩意的文章确实是不多，这里根据外国网友提供的方法，我们来一发 解压生成一个apps文件夹，查看一下文件树，发现有一个BOOKS.db，这一定是个关键文件 再翻其余文件夹，发现有两个APK文件，在反编译查看代码后，确定com.example.mybackup这个比较有用 在简单的分析过后，可以确定的是，这个BOOKS.db用了sqlcipher加密了，秘钥的生成方式如下 getSign()方法如下 然后SHA1加密 那么我们只需要写个APP去获取即可，只需要把getSign()方法中间的equals()方法里的参数换成样本的包名即可 然后获取到加密秘钥 获取到秘钥，接下来写个APP去解密 首先将样本里的lib文件拷贝到工程的jniLibs文件夹里，再从下面的地址下载对应的jar包，解压后将三个jar包放到libs文件夹下 各种搞定文件的结构应该是这样的 然后写代码 添加权限 先把BOOKS.db文件push到/sdcard/路径下，然后运行APP，

Documented artifact:
wnagzihxa1n@wnagzihxa1n:~$ dd if=2e204fe0ec33b1689f1c47bd60a9770c.ab bs=1 skip=24 of=compressed
记录了8977280+0 的读入
记录了8977280+0 的写出
8977280 bytes (9.0 MB, 8.6 MiB) copied, 96.922 s, 92.6 kB/s
wnagzihxa1n@wnagzihxa1n:~$ printf "\x1f\x8b\x08\x00\x00\x00\x00\x00" | cat - compressed | gunzip -c > decompressed.tar
gzip: stdin: unexpected end of file
wnagzihxa1n@wnagzihxa1n:~$ tar xf decompressed.tar

**Expected:** wnagzihxa1n@wnagzihxa1n:~$ file 2e204fe0ec33b1689f1c47bd60a9770c
2e204fe0ec33b1689f1c47bd60a9770c: data
...
320b42d5771df37906eee0fff53c49059122eeaf
...
https://www.zetetic.net/sqlcipher/
...
root@jflte:/sdcard # ls | grep ".db"
BOOKS.db
root@jflte:/sdcard # ls | grep ".db"
BOOKS.db
decryptedtest.db
root@jflte:/sdcard # exit
C:\Users\wangz>adb pull /sdcard/decryptedtest.db C:\Users\wangz\Desktop
[100%] /sdcard/decryptedtest.db

### analysis: 0x01 分析 (command 2)

第一个坑，先判断这是个啥玩意，file没看出来，但是应该是有的 后来查看16进制格式，才发现这是个Android Backup文件 能搜到搞这玩意的文章确实是不多，这里根据外国网友提供的方法，我们来一发 解压生成一个apps文件夹，查看一下文件树，发现有一个BOOKS.db，这一定是个关键文件 再翻其余文件夹，发现有两个APK文件，在反编译查看代码后，确定com.example.mybackup这个比较有用 在简单的分析过后，可以确定的是，这个BOOKS.db用了sqlcipher加密了，秘钥的生成方式如下 getSign()方法如下 然后SHA1加密 那么我们只需要写个APP去获取即可，只需要把getSign()方法中间的equals()方法里的参数换成样本的包名即可 然后获取到加密秘钥 获取到秘钥，接下来写个APP去解密 首先将样本里的lib文件拷贝到工程的jniLibs文件夹里，再从下面的地址下载对应的jar包，解压后将三个jar包放到libs文件夹下 各种搞定文件的结构应该是这样的 然后写代码 添加权限 先把BOOKS.db文件push到/sdcard/路径下，然后运行APP，

Documented artifact:
wnagzihxa1n@wnagzihxa1n:~$ tree apps
apps
├── com.example.mybackup
│   ├── a
│   │   └── com.example.mybackup-1.apk
│   ├── db
│   │   └── BOOKS.db
│   ├── f
│   │   └── icu
│   │       └── icudt46l.dat
│   └── _manifest
└── com.example.zi
    ├── a
    │   └── com.example.zi-2.apk
    └── _manifest

7 directories, 6 files

**Expected:** wnagzihxa1n@wnagzihxa1n:~$ file 2e204fe0ec33b1689f1c47bd60a9770c
2e204fe0ec33b1689f1c47bd60a9770c: data
...
320b42d5771df37906eee0fff53c49059122eeaf
...
https://www.zetetic.net/sqlcipher/
...
root@jflte:/sdcard # ls | grep ".db"
BOOKS.db
root@jflte:/sdcard # ls | grep ".db"
BOOKS.db
decryptedtest.db
root@jflte:/sdcard # exit
C:\Users\wangz>adb pull /sdcard/decryptedtest.db C:\Users\wangz\Desktop
[100%] /sdcard/decryptedtest.db

### analysis: 0x01 分析 (command 3)

第一个坑，先判断这是个啥玩意，file没看出来，但是应该是有的 后来查看16进制格式，才发现这是个Android Backup文件 能搜到搞这玩意的文章确实是不多，这里根据外国网友提供的方法，我们来一发 解压生成一个apps文件夹，查看一下文件树，发现有一个BOOKS.db，这一定是个关键文件 再翻其余文件夹，发现有两个APK文件，在反编译查看代码后，确定com.example.mybackup这个比较有用 在简单的分析过后，可以确定的是，这个BOOKS.db用了sqlcipher加密了，秘钥的生成方式如下 getSign()方法如下 然后SHA1加密 那么我们只需要写个APP去获取即可，只需要把getSign()方法中间的equals()方法里的参数换成样本的包名即可 然后获取到加密秘钥 获取到秘钥，接下来写个APP去解密 首先将样本里的lib文件拷贝到工程的jniLibs文件夹里，再从下面的地址下载对应的jar包，解压后将三个jar包放到libs文件夹下 各种搞定文件的结构应该是这样的 然后写代码 添加权限 先把BOOKS.db文件push到/sdcard/路径下，然后运行APP，

Documented artifact:
public BooksDB(Context context) {
    super(context, DATABASE_NAME, null, 1);
    this.k = Test.getSign(context);
}

**Expected:** wnagzihxa1n@wnagzihxa1n:~$ file 2e204fe0ec33b1689f1c47bd60a9770c
2e204fe0ec33b1689f1c47bd60a9770c: data
...
320b42d5771df37906eee0fff53c49059122eeaf
...
https://www.zetetic.net/sqlcipher/
...
root@jflte:/sdcard # ls | grep ".db"
BOOKS.db
root@jflte:/sdcard # ls | grep ".db"
BOOKS.db
decryptedtest.db
root@jflte:/sdcard # exit
C:\Users\wangz>adb pull /sdcard/decryptedtest.db C:\Users\wangz\Desktop
[100%] /sdcard/decryptedtest.db

### analysis: 0x02 小结

老铁，真的就这么简单吗？ 按理说到这里瞎扯两句有兴趣的同学可以跟着玩玩就行了，但我不！！！！！！ 我要把我的扎心经历讲粗来！！！！！！ 上面那么顺畅的解题过程问人间哪里有？？？？？？ 首先知道这是Android BackUp文件倒不是很难，因为十六进制看Magic Number一下子就看出来了 难的地方在哪里，如何解压是个问题，一开始我并不熟悉这个文件的格式，所以在Github上找了个工具来解压 然而这玩意并不能解压给的BOOKS.db，问了某老铁才知道，因为只支持到v3，然而作者把这个字段改了一下。。。。。。 改成3，继续解压，依旧不行，后来才知道，Compressed那个字段要改成1，作者也改了。。。。。。 后来直接在Google上找了老外写的方法，一下子就搞出来了 也就是上面写的方法 解压出了文件之后，解密BOOKS.db是一个大问题 作为一个开发者，第一想法是写个APP，用sqlcipher库去解密给的BOOKS.db 但是莫名不想写 于是想着，网上应该有对这种数据库加密的解密工具吧，于是找啊找 还真的找到了，凭借着神一般的记忆力，我给列一下 CSDN---某命令行工具2.0版

**Expected:** https://github.com/nelenkov/android-backup-extractor

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2015XCTF-RCTF/flag-system-100/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2015XCTF-RCTF/flag-system-100/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# IDA 动态调试原生层程序

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-00CEBB0ACF8E858E`
> Repository: ctf-wiki/ctf-wiki
> Original path: docs/zh/docs/android/basic_reverse/dynamic/ida_native_debug.md
> Source: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/android/basic_reverse/dynamic/ida_native_debug.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Wiki
**Difficulty:** 

## Description

在使用 ida 动态调试原生层程序时，主要会使用到 android_server 程序。该程序会使用 ptrace 技术注入到要调试的程序中。 每一个进程都有一个 status 文件，其中有一字段 TracerPid 用来标识该进程是被哪个进程 ptrace 了。如果没有被其他进程 ptrace，那么就返回 0，否则返回对应进程的 pid。

## Concept

在使用 ida 动态调试原生层程序时，主要会使用到 android_server 程序。该程序会使用 ptrace 技术注入到要调试的程序中。 每一个进程都有一个 status 文件，其中有一字段 TracerPid 用来标识该进程是被哪个进程 ptrace 了。如果没有被其他进程 ptrace，那么就返回 0，否则返回对应进程的 pid。

## Objective

Reproduce the documented solution for IDA 动态调试原生层程序 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 基本环境搭建
- 基本环境搭建 (command 2)
- 基本环境搭建 (command 3)
- 添加程序

## Tools

ida

## Phases

### analysis: 基本环境搭建

无论是调试什么原生层程序，基本的环境搭建都是类似的，需要确保 IDA 与手机通信正常。 1. 上传 android_server 文件(在 ida 的 dbgsrv 文件夹下)，并修改相应权限使其可以执行 2. 开启 android_server，其会监听 23946 端口(以 root 权限运行) 其实这个连接建立的是 adb server 与与手机上 adbd 之间的通信。所以其通信大概是这个样子的 IDAadb serveradbdandroid_server ​ 电脑 | 手机 其中，第一步只需要执行一次，后面就不需要再次执行。而第 2-3 步每次都得执行，因此可以写成一个脚本，并将脚本的路径放在系统的 path 环境变量下，这样我们可以执行一个命令直接执行。

```bash
adb push android_server /data/local/tmp/
adb shell chmod 755 /data/local/tmp/android_server
```

### analysis: 基本环境搭建 (command 2)

无论是调试什么原生层程序，基本的环境搭建都是类似的，需要确保 IDA 与手机通信正常。 1. 上传 android_server 文件(在 ida 的 dbgsrv 文件夹下)，并修改相应权限使其可以执行 2. 开启 android_server，其会监听 23946 端口(以 root 权限运行) 其实这个连接建立的是 adb server 与与手机上 adbd 之间的通信。所以其通信大概是这个样子的 IDAadb serveradbdandroid_server ​ 电脑 | 手机 其中，第一步只需要执行一次，后面就不需要再次执行。而第 2-3 步每次都得执行，因此可以写成一个脚本，并将脚本的路径放在系统的 path 环境变量下，这样我们可以执行一个命令直接执行。

```bash
adb shell # 进入adb
su # 切换root
./data/local/tmp/android_server #启动android_server
```

### analysis: 基本环境搭建 (command 3)

无论是调试什么原生层程序，基本的环境搭建都是类似的，需要确保 IDA 与手机通信正常。 1. 上传 android_server 文件(在 ida 的 dbgsrv 文件夹下)，并修改相应权限使其可以执行 2. 开启 android_server，其会监听 23946 端口(以 root 权限运行) 其实这个连接建立的是 adb server 与与手机上 adbd 之间的通信。所以其通信大概是这个样子的 IDAadb serveradbdandroid_server ​ 电脑 | 手机 其中，第一步只需要执行一次，后面就不需要再次执行。而第 2-3 步每次都得执行，因此可以写成一个脚本，并将脚本的路径放在系统的 path 环境变量下，这样我们可以执行一个命令直接执行。

```bash
adb forward tcp:23946 tcp:23946
```

### analysis: 添加程序

这里我们以http://www.52pojie.cn/thread-554068-1-1.html中的 debugnativeapp 为例子。 首先，我们需要把原生程序放到 android 设备中，并修改其权限，使其可以被执行。如下

```bash
adb push debugnativeapp /data/local/tmp/
adb shell chmod 755 /data/local/tmp/debugnativeapp
```

### analysis: 安装程序

首先，我们需要将 apk 安装到手机上。

```bash
adb install debugjniso.apk
```

### analysis: 恢复 app 执行

这时候，app 的界面是 wait for debugger，我们也已经 attach 上去了。这时候，就需要让程序继续运行了。 首先，我们打开 ddms 来选中我们要调试的进程。 这里其实相当于直接执行了 之所以不使用命令去执行，是因为我们还得自己去确定我们的 apk 的进程号，这会比较麻烦。 这里给出一个基本的通信过程 此时，我们的电脑已经与手机的 app 虚拟机之间建立了通信。 同时，我们需要使用 jdb 在 java 层来将我们的 apk 应用 attach 到我们的电脑上，这里我们使用如下的命令。 其中 xxx 就是我们在 ddms 看到的 8700 端口，一般默认就是这个。执行之后 我们再次看一下我们的手机， 此时，应用已经又继续运行了，不再是之前的 wait for debugger 了。

```bash
# 显示手机所有可供调试的用户进程
adb jdwp
# 在PC的xxx端口与手机的相应端口之间建立连接，方便通信
adb forward tcp:xxx jdwp:
```

### analysis: 恢复 app 执行 (command 2)

这时候，app 的界面是 wait for debugger，我们也已经 attach 上去了。这时候，就需要让程序继续运行了。 首先，我们打开 ddms 来选中我们要调试的进程。 这里其实相当于直接执行了 之所以不使用命令去执行，是因为我们还得自己去确定我们的 apk 的进程号，这会比较麻烦。 这里给出一个基本的通信过程 此时，我们的电脑已经与手机的 app 虚拟机之间建立了通信。 同时，我们需要使用 jdb 在 java 层来将我们的 apk 应用 attach 到我们的电脑上，这里我们使用如下的命令。 其中 xxx 就是我们在 ddms 看到的 8700 端口，一般默认就是这个。执行之后 我们再次看一下我们的手机， 此时，应用已经又继续运行了，不再是之前的 wait for debugger 了。

```bash
jdb -connect com.sun.jdi.SocketAttach:hostname=localhost,port=xxx
```

### analysis: 恢复 app 执行 (command 3)

这时候，app 的界面是 wait for debugger，我们也已经 attach 上去了。这时候，就需要让程序继续运行了。 首先，我们打开 ddms 来选中我们要调试的进程。 这里其实相当于直接执行了 之所以不使用命令去执行，是因为我们还得自己去确定我们的 apk 的进程号，这会比较麻烦。 这里给出一个基本的通信过程 此时，我们的电脑已经与手机的 app 虚拟机之间建立了通信。 同时，我们需要使用 jdb 在 java 层来将我们的 apk 应用 attach 到我们的电脑上，这里我们使用如下的命令。 其中 xxx 就是我们在 ddms 看到的 8700 端口，一般默认就是这个。执行之后 我们再次看一下我们的手机， 此时，应用已经又继续运行了，不再是之前的 wait for debugger 了。

```bash
C:\Users\iromise
λ jdb.bat

jdb -connect com.sun.jdi.SocketAttach:hostname=127.0.0.1,port=8700
设置未捕获的java.lang.Throwable
设置延迟的未捕获的java.lang.Throwable
正在初始化jdb...
>
```

### analysis: 确定原生函数地址

这里我们再次打开一个 ida，导入该 apk 的 so 库，然后在 export 中寻找我们的函数，如下 可以看出其偏移为 0xc38。 我们再在之前的调试的 IDA 中运行 F9 直到怎么按都不再运行，我们会看到程序断在 linker 处 此时，我们点击 app 界面的设置标题按钮（之所以要按这个，是因为在该函数中调用了原生 API），再次观察IDA，可以看出该 so 库已经被加载进入 这时，我们利用 ctrl+s 定位到该库的起始地址处 0xB3B00000。然后根据 得到 jnistring 的地址。

**Expected:** B3B05000: loaded /data/app/com.droider.debugjniso-1/oat/arm/base.odex
B39B9000: loaded /system/lib/hw/gralloc.msm8974.so
B39B2000: loaded /system/lib/libmemalloc.so
B39AA000: loaded /system/lib/libqdutils.so
B3B00000: loaded /data/app/com.droider.debugjniso-1/lib/arm/libdebugjniso.so
...
绝对地址=基地址+相对偏移

### analysis: 观察结果

按下 g，然后输入 +0xC38 ，点击 ok 即可跳转至该函数 我们在此函数的开始处 F2 下断点，然后再次F9执行程序，同时观看手机，就可以发现app的标题变成了你好！Nativemethod 。 到此，so 原生程序的基本调试步骤就结束了。 注： 如果中间出现了add map的对话框直接点击Cancel，然后apply即可。

Documented artifact:
libdebugjniso.so:B3B00C38 Java_com_droider_debugjniso_TestJniMethods_jniString
libdebugjniso.so:B3B00C38 LDR             R1, =(unk_B3B02148 - 0xB3B00C4C)
libdebugjniso.so:B3B00C3C STMFD           SP!, {R4,LR}
libdebugjniso.so:B3B00C40 LDR             R3, [R0]
libdebugjniso.so:B3B00C44 ADD             R1, PC, R1 ; unk_B3B02148
libdebugjniso.so:B3B00C48 MOV             LR, PC

## Source

- Repository: `ctf-wiki/ctf-wiki`
- Path: `docs/zh/docs/android/basic_reverse/dynamic/ida_native_debug.md`
- Commit: `22795492eff4b7ffa633a041db5302b03a9120d3`
- URL: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/android/basic_reverse/dynamic/ida_native_debug.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

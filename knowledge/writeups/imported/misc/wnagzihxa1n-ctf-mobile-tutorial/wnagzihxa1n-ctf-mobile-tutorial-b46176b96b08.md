# NAGA & PIOWIND 2014 APP应用攻防竞赛第二阶段第三题题解

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A1BC526A03ACCC4A`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2014 NAGA&PIOWIND APP应用攻防竞赛/crackme.l3.sign/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2014%20NAGA&PIOWIND%20APP应用攻防竞赛/crackme.l3.sign/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2014 NAGA&PIOWIND APP应用攻防竞赛
**Difficulty:** 

## Description

Public 2014 naga&piowind app应用攻防竞赛 write-up for NAGA & PIOWIND 2014 APP应用攻防竞赛第二阶段第三题题解.

## Concept

Public 2014 naga&piowind app应用攻防竞赛 write-up for NAGA & PIOWIND 2014 APP应用攻防竞赛第二阶段第三题题解.

## Objective

Reproduce the documented solution for NAGA & PIOWIND 2014 APP应用攻防竞赛第二阶段第三题题解 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

gdb

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** root@generic:/data/local/tmp # ./as -p23333

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
C:\Users\Luyu>adb forward tcp:23946 tcp:23333

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** adb shell am start -D -n com.crackme/.MainActivity

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
C:\Users\Luyu>jdb -connect com.sun.jdi.SocketAttach:hostname=127.0.0.1,port=8700
设置未捕获的java.lang.Throwable
设置延迟的未捕获的java.lang.Throwable
正在初始化jdb...
>

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
C:\Users\Luyu>jdb -connect com.sun.jdi.SocketAttach:hostname=127.0.0.1,port=8700
java.net.ConnectException: Connection refused: connect
        at java.net.DualStackPlainSocketImpl.connect0(Native Method)
        at java.net.DualStackPlainSocketImpl.socketConnect(DualStackPlainSocketImpl.java:79)
        at java.net.AbstractPlainSocketImpl.doConnect(AbstractPlainSocketImpl.java:350)
        at java.net.AbstractPlainSocketImpl.connectToAddress(AbstractPlainSocketImpl.java:206)
        at java.net.AbstractPlainSocketImpl.connect(AbstractPlainSocketImpl.java:188)
        at java.net.PlainSocketImpl.connect(PlainSocketImpl.java:172)
        at java.net.SocksSocketImpl.connect(SocksSocketImpl.java:392)
        at java.net.Socket.connect(Socket.java:589)
        at com.sun.tools.jdi.SocketTransportService.attach(SocketTransportService.java:222)
        at com.sun.tools.jdi.GenericAttachingConnector.attach(GenericAttachingConnector.java:116)
        at com.sun.tools.jdi.SocketAttachingConnector.attach(SocketAttachingConnector.java:90)
        at com.sun.tools.example.debug.tty.VMConnection.attachTarget(VMConnection.java:519)
        at com.sun.tools.example.debug.tty.VMConnection.open(VMC

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
auto fp, dex_addr, end_addr;  
fp = fopen("E:\\libcrackme.so", "wb");  
for(dex_addr = 0xA33AC000; dex_addr < 0xA3406000; dex_addr++)
    fputc(Byte(dex_addr), fp);

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2014 NAGA&PIOWIND APP应用攻防竞赛/crackme.l3.sign/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2014%20NAGA&PIOWIND%20APP应用攻防竞赛/crackme.l3.sign/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

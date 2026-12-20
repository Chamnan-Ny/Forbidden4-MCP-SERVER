# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2C888712F8373FC4`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Medium/Backfire/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Medium/Backfire/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF 11
**Difficulty:** 

## Description

1,Recon Page check By check the exploits of Havoc Then we can get the exploit script from github https://github.com/chebuya/Havoc-C2-SSRF-poc.git And we want to get the reverse shell to control the machine, so let's find another script for c2-vulner https://github.com/IncludeSecurity/c2-vulnerabilities.git There is a blog about Vulnerabilities in Open Source C2 Frameworks. Then run the script python3 exploit.py --target https://{target_ip}/ -i 127.0.0.1 -p 40056 Then we can get shell as ilya Since this rebound shell will be disconnected after a while, we need to find a way to maintain a persistent connection 2, shell as root This place metioned the HardHatC2, I would continue to check its exploits. Then I found Then we can use certification sth_pentest:sth_pentest to login the https://127.0.0.1:7096 Then just add the public key to this user sergej@backfire And we can use ssh to connect i

## Concept

1,Recon Page check By check the exploits of Havoc Then we can get the exploit script from github https://github.com/chebuya/Havoc-C2-SSRF-poc.git And we want to get the reverse shell to control the machine, so let's find another script for c2-vulner https://github.com/IncludeSecurity/c2-vulnerabilities.git There is a blog about Vulnerabilities in Open Source C2 Frameworks. Then run the script python3 exploit.py --target https://{target_ip}/ -i 127.0.0.1 -p 40056 Then we can get shell as ilya Since this rebound shell will be disconnected after a while, we need to find a way to maintain a persistent connection 2, shell as root This place metioned the HardHatC2, I would continue to check its exploits. Then I found Then we can use certification sth_pentest:sth_pentest to login the https://127.0.0.1:7096 Then just add the public key to this user sergej@backfire And we can use ssh to connect i

## Objective

Reproduce the documented solution for Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

curl, python, file, git, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT     STATE    SERVICE  VERSION
22/tcp   open     ssh      OpenSSH 9.2p1 Debian 2+deb12u4 (protocol 2.0)
| ssh-hostkey: 
|   256 7d:6b:ba:b6:25:48:77:ac:3a:a2:ef:ae:f5:1d:98:c4 (ECDSA)
|_  256 be:f3:27:9e:c6:d6:29:27:7b:98:18:91:4e:97:25:99 (ED25519)
443/tcp  open     ssl/http nginx 1.22.1
| ssl-cert: Subject: commonName=127.0.0.1/stateOrProvinceName=Illinois/countryName=US
| Subject Alternative Name: IP Address:127.0.0.1
| Not valid before: 2024-11-04T04:54:53
|_Not valid after:  2027-11-04T04:54:53
|_http-server-header: nginx/1.22.1
|_http-title: 404 Not Found
|_ssl-date: TLS randomness does not represent time
| tls-alpn: 
|   http/1.1
|   http/1.0
|_  http/0.9
5000/tcp filtered upnp
8000/tcp open     http     nginx 1.22.1
|_http-title: Index of /
|_http-open-proxy: Proxy might be redirecting requests
| http-ls: Volume /
| SIZE  TIME               FILENAME
| 1559  17-Dec-2024 11:31  disable_tls.patch
| 875   17-Dec-2024 11:34  havoc.yaotl
|_
|_http-server-header: nginx/1.22.1
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
disable_tls.patch
Disable TLS for Websocket management port 40056, so I can prove that
sergej is not doing any work
Management port only allows local connections (we use ssh forwarding) so 
this will not compromize our teamserver

diff --git a/client/src/Havoc/Connector.cc b/client/src/Havoc/Connector.cc
index abdf1b5..6be76fb 100644
--- a/client/src/Havoc/Connector.cc
+++ b/client/src/Havoc/Connector.cc
@@ -8,12 +8,11 @@ Connector::Connector( Util::ConnectionInfo* ConnectionInfo )
 {
     Teamserver   = ConnectionInfo;
     Socket       = new QWebSocket();
-    auto Server  = "wss://" + Teamserver->Host + ":" + this->Teamserver->Port + "/havoc/";
+    auto Server  = "ws://" + Teamserver->Host + ":" + this->Teamserver->Port + "/havoc/";
     auto SslConf = Socket->sslConfiguration();
 
     /* ignore annoying SSL errors */
     SslConf.setPeerVerifyMode( QSslSocket::VerifyNone );
-    Socket->setSslConfiguration( SslConf );
     Socket->ignoreSslErrors();
 
     QObject::connect( Socket, &QWebSocket::binaryMessageReceived, this, [&]( const QByteArray& Message )
diff --git a/teamserver/cmd/server/teamserver.go b/teamserver/cmd/server/teamserver.go
index 9d1c21f..59d350d 100644
--- a

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
havoc.yaotl                              
Teamserver {
    Host = "127.0.0.1"
    Port = 40056

    Build {
        Compiler64 = "data/x86_64-w64-mingw32-cross/bin/x86_64-w64-mingw32-gcc"
        Compiler86 = "data/i686-w64-mingw32-cross/bin/i686-w64-mingw32-gcc"
        Nasm = "/usr/bin/nasm"
    }
}

Operators {
    user "ilya" {
        Password = <REDACTED_SECRET>"
    }

    user "sergej" {
        Password = <REDACTED_SECRET>"
    }
}

Demon {
    Sleep = 2
    Jitter = 15

    TrustXForwardedFor = false

    Injection {
        Spawn64 = "C:\\Windows\\System32\\notepad.exe"
        Spawn32 = "C:\\Windows\\SysWOW64\\notepad.exe"
    }
}

Listeners {
    Http {
        Name = "Demon Listener"
        Hosts = [
            "backfire.htb"
        ]
        HostBind = "127.0.0.1" 
        PortBind = 8443
        PortConn = 8443
        HostRotation = "round-robin"
        Secure = true
    }
}

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** 配置文件是用于 Havoc 的一个配置文件，Havoc 是一种现代的 C2（Command and Control）框架，类似于 Cobalt Strike，常用于 红队 和渗透测试的远程管理和后门植入

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
伪造 agent 注册：通过发送伪造的 agent 注册请求，触发目标服务器执行一些操作（如打开套接字）。
打开套接字：通过特定的命令控制目标服务器打开套接字，允许远程连接。
写数据到套接字：向服务器开放的套接字写入数据，可以用于进一步的请求。
读取套接字数据：读取目标服务器响应的数据，获取敏感信息（例如 IP 地址）。

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
WebSocket 连接：通过 WebSocket（加密的 wss://）与远程团队服务器建立连接。
身份验证：使用用户名和 SHA3-256 加密的密码进行身份验证。
监听器创建：向服务器发送请求创建一个监听器，用于构建 “demon agent”。
远程命令执行：通过命令注入漏洞，向服务器发送恶意载荷来执行本地命令（RCE）

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Medium/Backfire/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Medium/Backfire/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

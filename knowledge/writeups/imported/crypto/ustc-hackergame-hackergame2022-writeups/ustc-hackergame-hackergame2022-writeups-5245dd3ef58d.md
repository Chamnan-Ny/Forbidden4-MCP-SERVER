# 家目录里的秘密

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D5D5BDF26BF5946`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/家目录里的秘密/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/家目录里的秘密/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：VS Code 里的 flag（100）+ Rclone 里的 flag（150） 实验室给小 K 分配了一个高性能服务器的账户，为了不用重新配置 VSCode, Rclone 等小 K 常用的生产力工具，最简单的方法当然是把自己的家目录打包拷贝过去。 但是很不巧，对存放于小 K 电脑里的 Hackergame 2022 的 flag 觊觎已久的 Eve 同学恰好最近拿到了这个服务器的管理员权限（通过觊觎另一位同学的敏感信息），于是也拿到了小 K 同学家目录的压缩包。 然而更不巧的是，由于 Hackergame 部署了基于魔法的作弊行为预知系统，Eve 同学还未来得及解压压缩包就被 Z 同学提前抓获。 为了证明 Eve 同学不良企图的危害性，你能在这个压缩包里找到重要的 flag 信息吗？ 公益广告：题目千万条，诚信第一条！解题不合规，同学两行泪。 打开/下载题目

## Concept

题目分类：general 题目分值：VS Code 里的 flag（100）+ Rclone 里的 flag（150） 实验室给小 K 分配了一个高性能服务器的账户，为了不用重新配置 VSCode, Rclone 等小 K 常用的生产力工具，最简单的方法当然是把自己的家目录打包拷贝过去。 但是很不巧，对存放于小 K 电脑里的 Hackergame 2022 的 flag 觊觎已久的 Eve 同学恰好最近拿到了这个服务器的管理员权限（通过觊觎另一位同学的敏感信息），于是也拿到了小 K 同学家目录的压缩包。 然而更不巧的是，由于 Hackergame 部署了基于魔法的作弊行为预知系统，Eve 同学还未来得及解压压缩包就被 Z 同学提前抓获。 为了证明 Eve 同学不良企图的危害性，你能在这个压缩包里找到重要的 flag 信息吗？ 公益广告：题目千万条，诚信第一条！解题不合规，同学两行泪。 打开/下载题目

## Objective

Reproduce the documented solution for 家目录里的秘密 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- VS Code
- Rclone
- Rclone (command 2)
- Rclone (command 3)

## Tools

file, git

## Phases

### analysis: VS Code

做法很简单：只要在文件夹里搜索 flag 就行了。为了提供一些干扰项，我下载了 xv6-riscv 的代码，然后把里面有 flag 这个单词的文件全点了一遍。 可选的做法有很多：可以直接在 VS Code 里面打开这个目录然后搜索，也可以用命令行工具： 这一小题的目的是告诉大家：你以为你删掉的文件，其实可能 VS Code 还帮你留了一份。 在不同的操作系统下，VS Code 的配置目录是不同的： Windows: %APPDATA%\Code\ Linux: $HOME/.config/Code/ macOS: $HOME/Library/Application Support/Code/ 对于这道题，罪魁祸首是 VS Code 默认开启的本地编辑历史（Local history）功能。即使没有使用 git 来跟踪历史，每次保存文本文件的时候，VS Code 都会帮你保存一份副本。历史记录可以在左侧 "Explorer" 列的 "Timeline" 里面看到。 除此之外，VS Code 还会记录工作区里面未保存的文件的内容，如果你直接关闭了 VS Code，下次启动的时候未保存的文件

```bash
grep -IR '<REDACTED_FLAG>' .
grep: ./.config/menus/cinnamon-applications-merged: No such file or directory
./.config/Code/User/History/2f23f721/DUGV.c:// <REDACTED_FLAG>
# 或者可以用 ripgrep
rg -F --hidden --no-ignore '<REDACTED_FLAG>'
.config/Code/User/History/2f23f721/DUGV.c
5:// <REDACTED_FLAG>
```

### analysis: Rclone

首先 rclone 的配置文件很容易找到，在 .config/rclone/rclone.conf，第二个 flag 就在这里。 需要注意的是，题目目标不是去连接 ftp.example.com。根据 RFC 2606，"example.com" 是被保留的二级域名，目的就是提供一个展示配置的例子，而不用担心这个域名突然被奇怪的人注册之后用在奇怪的地方（作为一个反面教材，之前 Golang 的官方代码示例中曾经出现过随便写的例子域名跳转到色情网站的情况）。 所以可以推断出，flag 在密码栏里，但是看起来这个密码被混淆了。不过，我们可以实际去装个 rclone 试一下，密码填 123456： 然后看看： 可以注意到： 配置中的密码和 123456 不同，说明被混淆了； 但是这个混淆一定是可逆的，因为 rclone 没有问我们要其他的方法去加密存储的密码。在实际连接的时候，它必须要获得原始的密码。 这个「加密/混淆」功能对应的是 rclone obscure。如果你的搜索技能够好，可能可以找到解混淆的 golang 代码。没有找到也没有关系，我们来看一下 rclone 的代码，搜索 ob

```bash
cat ~/.config/rclone/rclone.conf
[test]
type = ftp
host = ftp.example.com
user = test
port = 21
pass = 1JSoPhL7qgX4QydAFl9k_-I12fJpYw
```

**Expected:** $ rclone config
2022/10/24 15:01:28 NOTICE: Config file "/home/user/.config/rclone/rclone.conf" not found - using defaults
No remotes found - make a new one
n) New remote
s) Set configuration password
q) Quit config
n/s/q> n
name> test
Type of storage to configure.
Enter a string value. Press Enter for the default ("").
Choose a number from below, or type in your own value
 1 / 1Fichier
   \ "fichier"
 2 / Alias for an existing remote
   \ "alias"
 3 / Amazon Drive
   \ "amazon cloud drive"
 4 / Amazon S3 Compliant Storage Provider (AWS, Alibaba, Ceph, Digital Ocean, Dreamhost, IBM COS, Minio, Tencent COS, etc)
   \ "s3"
 5 / Backblaze B2
   \ "b2"
 6 / Box
   \ "box"
 7 / Cache a remote
   \ "cache"
 8 / Citrix Sharefile
   \ "sharefile"
 9 / Dropbox
   \ "dropbox"
10 / Encrypt/Decrypt a remote
   \ "crypt"
11 / FTP Connection
   \ "ftp"
12 / Google Cloud Storage (this is not Google Drive)
   \ "google cloud storage"
13 / Google Drive
   \ "drive"
14 / Google Photos
   \ "google photo

### analysis: Rclone (command 2)

首先 rclone 的配置文件很容易找到，在 .config/rclone/rclone.conf，第二个 flag 就在这里。 需要注意的是，题目目标不是去连接 ftp.example.com。根据 RFC 2606，"example.com" 是被保留的二级域名，目的就是提供一个展示配置的例子，而不用担心这个域名突然被奇怪的人注册之后用在奇怪的地方（作为一个反面教材，之前 Golang 的官方代码示例中曾经出现过随便写的例子域名跳转到色情网站的情况）。 所以可以推断出，flag 在密码栏里，但是看起来这个密码被混淆了。不过，我们可以实际去装个 rclone 试一下，密码填 123456： 然后看看： 可以注意到： 配置中的密码和 123456 不同，说明被混淆了； 但是这个混淆一定是可逆的，因为 rclone 没有问我们要其他的方法去加密存储的密码。在实际连接的时候，它必须要获得原始的密码。 这个「加密/混淆」功能对应的是 rclone obscure。如果你的搜索技能够好，可能可以找到解混淆的 golang 代码。没有找到也没有关系，我们来看一下 rclone 的代码，搜索 ob

```golang
package obscure

// 省略部分代码

// Reveal an obscured value
func Reveal(x string) (string, error) {
	ciphertext, err := base64.RawURLEncoding.DecodeString(x)
	if err != nil {
		return "", fmt.Errorf("base64 decode failed when revealing password - is it obscured?: %w", err)
	}
	if len(ciphertext) < aes.BlockSize {
		return "", errors.New("input too short when revealing password - is it obscured?")
	}
	buf := ciphertext[aes.BlockSize:]
	iv := ciphertext[:aes.BlockSize]
	if err := crypt(buf, buf, iv); err != nil {
		return "", fmt.Errorf("decrypt failed when revealing password - is it obscured?: %w", err)
	}
	return string(buf), nil
}

// MustReveal reveals an obscured value, exiting with a fatal error if it failed
func MustReveal(x string) string {
	out, err := Reveal(x)
	if err != nil {
		log.Fatalf("Reveal failed: %v", err)
	}
	return out
}
```

**Expected:** $ rclone config
2022/10/24 15:01:28 NOTICE: Config file "/home/user/.config/rclone/rclone.conf" not found - using defaults
No remotes found - make a new one
n) New remote
s) Set configuration password
q) Quit config
n/s/q> n
name> test
Type of storage to configure.
Enter a string value. Press Enter for the default ("").
Choose a number from below, or type in your own value
 1 / 1Fichier
   \ "fichier"
 2 / Alias for an existing remote
   \ "alias"
 3 / Amazon Drive
   \ "amazon cloud drive"
 4 / Amazon S3 Compliant Storage Provider (AWS, Alibaba, Ceph, Digital Ocean, Dreamhost, IBM COS, Minio, Tencent COS, etc)
   \ "s3"
 5 / Backblaze B2
   \ "b2"
 6 / Box
   \ "box"
 7 / Cache a remote
   \ "cache"
 8 / Citrix Sharefile
   \ "sharefile"
 9 / Dropbox
   \ "dropbox"
10 / Encrypt/Decrypt a remote
   \ "crypt"
11 / FTP Connection
   \ "ftp"
12 / Google Cloud Storage (this is not Google Drive)
   \ "google cloud storage"
13 / Google Drive
   \ "drive"
14 / Google Photos
   \ "google photo

### analysis: Rclone (command 3)

首先 rclone 的配置文件很容易找到，在 .config/rclone/rclone.conf，第二个 flag 就在这里。 需要注意的是，题目目标不是去连接 ftp.example.com。根据 RFC 2606，"example.com" 是被保留的二级域名，目的就是提供一个展示配置的例子，而不用担心这个域名突然被奇怪的人注册之后用在奇怪的地方（作为一个反面教材，之前 Golang 的官方代码示例中曾经出现过随便写的例子域名跳转到色情网站的情况）。 所以可以推断出，flag 在密码栏里，但是看起来这个密码被混淆了。不过，我们可以实际去装个 rclone 试一下，密码填 123456： 然后看看： 可以注意到： 配置中的密码和 123456 不同，说明被混淆了； 但是这个混淆一定是可逆的，因为 rclone 没有问我们要其他的方法去加密存储的密码。在实际连接的时候，它必须要获得原始的密码。 这个「加密/混淆」功能对应的是 rclone obscure。如果你的搜索技能够好，可能可以找到解混淆的 golang 代码。没有找到也没有关系，我们来看一下 rclone 的代码，搜索 ob

```golang
package main

import (
        "fmt"
        "github.com/rclone/rclone/fs/config/obscure"
)

func main() {
        fmt.Println(obscure.MustReveal("tqqTq4tmQRDZ0sT_leJr7-WtCiHVXSMrVN49dWELPH1uce-5DPiuDtjBUN3EI38zvewgN5JaZqAirNnLlsQ"))
}
```

**Expected:** $ rclone config
2022/10/24 15:01:28 NOTICE: Config file "/home/user/.config/rclone/rclone.conf" not found - using defaults
No remotes found - make a new one
n) New remote
s) Set configuration password
q) Quit config
n/s/q> n
name> test
Type of storage to configure.
Enter a string value. Press Enter for the default ("").
Choose a number from below, or type in your own value
 1 / 1Fichier
   \ "fichier"
 2 / Alias for an existing remote
   \ "alias"
 3 / Amazon Drive
   \ "amazon cloud drive"
 4 / Amazon S3 Compliant Storage Provider (AWS, Alibaba, Ceph, Digital Ocean, Dreamhost, IBM COS, Minio, Tencent COS, etc)
   \ "s3"
 5 / Backblaze B2
   \ "b2"
 6 / Box
   \ "box"
 7 / Cache a remote
   \ "cache"
 8 / Citrix Sharefile
   \ "sharefile"
 9 / Dropbox
   \ "dropbox"
10 / Encrypt/Decrypt a remote
   \ "crypt"
11 / FTP Connection
   \ "ftp"
12 / Google Cloud Storage (this is not Google Drive)
   \ "google cloud storage"
13 / Google Drive
   \ "drive"
14 / Google Photos
   \ "google photo

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/家目录里的秘密/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/家目录里的秘密/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

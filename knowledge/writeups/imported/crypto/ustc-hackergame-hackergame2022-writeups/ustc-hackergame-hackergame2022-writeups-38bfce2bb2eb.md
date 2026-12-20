# 总结与感想

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA4A49C8170306FA`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: players/fumarase/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/fumarase/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

通过翻找~/.config/Code文件夹，发现~/.config/Code/User/History/2f23f721/DUGV.c文件中，含有flag的明文。

## Concept

通过翻找~/.config/Code文件夹，发现~/.config/Code/User/History/2f23f721/DUGV.c文件中，含有flag的明文。

## Objective

Reproduce the documented solution for 总结与感想 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Rclone里的flag
- Rclone里的flag (command 2)
- Rclone里的flag (command 3)

## Tools

python, nslookup

## Phases

### flag_recovery: Rclone里的flag

打开~/.config/rclone/rclone.conf,这是仅有的与Rclone相关的文件，发现以下内容： ),并没有发现官方的解密方法，但文档中明确提出，rclone链接文件服务时，会将加密的密码解密，因此软件层面一定支持解密。访问rclone的git仓库，并搜索obscure，发现rclone/fs/config/obscure/obscure.go中存在相关解密函数：

```bash
cat .config/rclone/rclone.conf
[flag2]
type = ftp
host = ftp.example.com
user = user
pass = tqqTq4tmQRDZ0sT_leJr7-WtCiHVXSMrVN49dWELPH1uce-5DPiuDtjBUN3EI38zvewgN5JaZqAirNnLlsQ
```

### flag_recovery: Rclone里的flag (command 2)

打开~/.config/rclone/rclone.conf,这是仅有的与Rclone相关的文件，发现以下内容： ),并没有发现官方的解密方法，但文档中明确提出，rclone链接文件服务时，会将加密的密码解密，因此软件层面一定支持解密。访问rclone的git仓库，并搜索obscure，发现rclone/fs/config/obscure/obscure.go中存在相关解密函数：

```go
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
```

### flag_recovery: Rclone里的flag (command 3)

打开~/.config/rclone/rclone.conf,这是仅有的与Rclone相关的文件，发现以下内容： ),并没有发现官方的解密方法，但文档中明确提出，rclone链接文件服务时，会将加密的密码解密，因此软件层面一定支持解密。访问rclone的git仓库，并搜索obscure，发现rclone/fs/config/obscure/obscure.go中存在相关解密函数：

```go
//main.go
import(fmt
        obscure/obscure)

func main(){
    fmt.Println(Reveal("tqqTq4tmQRDZ0sT_leJr7-WtCiHVXSMrVN49dWELPH1uce-5DPiuDtjBUN3EI38zvewgN5JaZqAirNnLlsQ"))
}
```

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `players/fumarase/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/players/fumarase/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

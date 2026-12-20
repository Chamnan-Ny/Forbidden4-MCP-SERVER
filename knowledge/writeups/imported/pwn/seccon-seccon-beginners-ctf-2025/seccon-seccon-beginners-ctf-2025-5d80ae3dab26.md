# TimeOfControl - SECCON Beginners CTF 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2D37DDD7E6BB1A91`
> Repository: SECCON/SECCON_Beginners_CTF_2025
> Original path: pwnable/TimeOfControl/files/README.md
> Source: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/pwnable/TimeOfControl/files/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** SECCON Beginners CTF 2025
**Difficulty:** 

## Description

この問題の配布ファイルは、こちらのリンクからダウウンロードしてください。 ダウンロードしたファイルを展開すると、次のようなファイルやフォルダがあります。

## Concept

この問題の配布ファイルは、こちらのリンクからダウウンロードしてください。 ダウンロードしたファイルを展開すると、次のようなファイルやフォルダがあります。

## Objective

Reproduce the documented solution for TimeOfControl - SECCON Beginners CTF 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- src/rootfs.cpio
- src/rootfs.cpio (command 2)
- src/{Dockerfile,docker-compse.yml,run.sh}
- src/{Dockerfile,docker-compse.yml,run.sh} (command 2)

## Tools

curl, netcat, file, docker

## Phases

### analysis: src/rootfs.cpio

ディスクイメージです。initramfsとも呼ばれます。 実際の内容は、次のようなコマンドで./extへ展開することができます。

```bash
sudo rm -rf ./ext; mkdir ext; cd ext; sudo cpio -idv < ../rootfs.cpio; cd ../
```

### analysis: src/rootfs.cpio (command 2)

ディスクイメージです。initramfsとも呼ばれます。 実際の内容は、次のようなコマンドで./extへ展開することができます。

```bash
sudo find . -print0 | sudo cpio -o --format=newc --null > ../rootfs.cpio
```

### analysis: src/{Dockerfile,docker-compse.yml,run.sh}

これらのファイルは、サーバと同じ環境を手元に用意する際に必要です。 srcフォルダの中で次のコマンドを実行することで起動が可能です。

```bash
docker compose up --build -d
```

### analysis: src/{Dockerfile,docker-compse.yml,run.sh} (command 2)

これらのファイルは、サーバと同じ環境を手元に用意する際に必要です。 srcフォルダの中で次のコマンドを実行することで起動が可能です。

```bash
nc localhost 9004
```

### analysis: サーバへの接続方法について

リモートサーバでは、負荷低減のためにhashcashを用いたPoWの仕組みが導入されています。 sender.pyはそれらの処理を自動的に行うため、hashcashがインストールされていれば追加の作業は不要です。 一方で、sender.pyを利用しない場合、以下の方法でPoWを提示してください。 サーバへアクセスすると、次のような表示が出ます(実際の表示は毎回異なります)。 実行が終わると、文字列が表示されます。それをそのままサーバへ送信することで、PoWは完了です。

**Expected:** proof of work:
curl -sSfL https://pwn.red/pow | sh -s s.AAAu4A==.Iknt+X2n8KtNksUndKrxrg==

## Source

- Repository: `SECCON/SECCON_Beginners_CTF_2025`
- Path: `pwnable/TimeOfControl/files/README.md`
- Commit: `4634eb65935a085def1c88abab2c67752d5fe822`
- URL: https://github.com/SECCON/SECCON_Beginners_CTF_2025/blob/4634eb65935a085def1c88abab2c67752d5fe822/pwnable/TimeOfControl/files/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

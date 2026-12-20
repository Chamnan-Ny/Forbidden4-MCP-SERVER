# Backup Ritual | Easy | example

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7477ACAAD605194`
> Repository: acisoru/GoCTF2026-TaskBased
> Original path: admin/backup_ritual/README.md
> Source: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/admin/backup_ritual/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** GoCTF 2026 TaskBased
**Difficulty:** 

## Description

После учений по отключению стойки на внутреннем сервере перестал запускаться небольшой сервис учёта. Админ, который отвечал за восстановление, оставил после себя только короткую записку в которой уверял, что резервные копии точно есть. Проблема в том, что сервер пережил несколько миграций, старые инструкции уже не совсем совпадают с реальностью, а прямого доступа к секретам восстановления у обычного пользователя быть не должно. Вам выдан доступ к машине. Разберитесь, что сломано, восстановите рабочее состояние сервиса и пройдите локальную проверку. ssh user@ -p 2222 Пароль: user

## Concept

После учений по отключению стойки на внутреннем сервере перестал запускаться небольшой сервис учёта. Админ, который отвечал за восстановление, оставил после себя только короткую записку в которой уверял, что резервные копии точно есть. Проблема в том, что сервер пережил несколько миграций, старые инструкции уже не совсем совпадают с реальностью, а прямого доступа к секретам восстановления у обычного пользователя быть не должно. Вам выдан доступ к машине. Разберитесь, что сломано, восстановите рабочее состояние сервиса и пройдите локальную проверку. ssh user@ -p 2222 Пароль: user

## Objective

Reproduce the documented solution for Backup Ritual | Easy | example and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Решение
- Решение (command 2)
- Решение (command 3)

## Tools

docker

## Phases

### analysis: Решение

Изучим, что нам можно делать через sudo: Получаем вывод: Проверяем состояние сервиса: Сервис не работает. В логе видно, что ему не хватает конфига. Изучим механизм восстановления: Команда показывает содержимое последнего снапшота. Среди путей есть нужный продовый конфиг /etc/ledgerd/config.toml, Также встречается старый конфиг /opt/legacy-ledgerd/config.yaml. Он выглядит похожим, но сервис ждёт именно TOML-конфиг в /etc/ledgerd/config.toml. Проверяем конфиг самого механизма восстановления. В нём

```bash
sudo -l
```

### analysis: Решение (command 2)

Изучим, что нам можно делать через sudo: Получаем вывод: Проверяем состояние сервиса: Сервис не работает. В логе видно, что ему не хватает конфига. Изучим механизм восстановления: Команда показывает содержимое последнего снапшота. Среди путей есть нужный продовый конфиг /etc/ledgerd/config.toml, Также встречается старый конфиг /opt/legacy-ledgerd/config.yaml. Он выглядит похожим, но сервис ждёт именно TOML-конфиг в /etc/ledgerd/config.toml. Проверяем конфиг самого механизма восстановления. В нём

```bash
/usr/local/sbin/backupctl inspect
/usr/local/sbin/backupctl restore
/usr/local/sbin/servicectl ledgerd start
/usr/local/sbin/servicectl ledgerd stop
/usr/local/sbin/servicectl ledgerd restart
/usr/local/sbin/servicectl ledgerd status
/usr/local/sbin/check
```

### analysis: Решение (command 3)

Изучим, что нам можно делать через sudo: Получаем вывод: Проверяем состояние сервиса: Сервис не работает. В логе видно, что ему не хватает конфига. Изучим механизм восстановления: Команда показывает содержимое последнего снапшота. Среди путей есть нужный продовый конфиг /etc/ledgerd/config.toml, Также встречается старый конфиг /opt/legacy-ledgerd/config.yaml. Он выглядит похожим, но сервис ждёт именно TOML-конфиг в /etc/ledgerd/config.toml. Проверяем конфиг самого механизма восстановления. В нём

```bash
sudo /usr/local/sbin/servicectl ledgerd status
```

## Source

- Repository: `acisoru/GoCTF2026-TaskBased`
- Path: `admin/backup_ritual/README.md`
- Commit: `c9086f7e926761c9576436b6ec667acb38d60515`
- URL: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/admin/backup_ritual/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

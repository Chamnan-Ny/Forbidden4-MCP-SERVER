# Web 3 WELCOME

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ABA28964B99578ED`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/MCTF/2023-Junior/Quals/blockchain/Web_3_0_WELCOME/web3-welcome-guide.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/MCTF/2023-Junior/Quals/blockchain/Web_3_0_WELCOME/web3-welcome-guide.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Пройдите в профиль вашей команды, скопируйте тикет. В будущем он понадобиться для получения своей копии задания. !!! ВАЖНО - НИКОМУ НЕ ПЕРЕДАВАЙТЕ СВОЙ ТИКЕТ!!! Последствия необратимы, пощады не будет.

## Concept

Пройдите в профиль вашей команды, скопируйте тикет. В будущем он понадобиться для получения своей копии задания. !!! ВАЖНО - НИКОМУ НЕ ПЕРЕДАВАЙТЕ СВОЙ ТИКЕТ!!! Последствия необратимы, пощады не будет.

## Objective

Reproduce the documented solution for Web 3 WELCOME and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. Создать свою копию задания
- 4. Создать уязвимый контракт
- 4. Создать уязвимый контракт (command 2)
- 5. Вызвать функцию solve()

## Tools

netcat

## Phases

### analysis: 3. Создать свою копию задания

Для создания копии задания пройдите по ncat порту, указанному в описании задания Там вас встретит простой интерфейс с тремя пунктами: 1. Создать копию 2. Уничтожить копию 3. Получить флаг Каждое из действий запрашивает тикет, который вы получили на платформе. После создания копии задания вы получаете информацию о созданной копии, которая пригодится для дальнейшего решения: UUID - идентификатор вашей копии задания Адрес JSON-RPC клиента, по которому вы можете взаимодействовать с своим инстансом з

```bash
nc ctf.example.xyz 31337
1 - launch new instance
2 - kill instance
3 - get flag
action? 1
ticket please: ticket

your private blockchain has been deployed
it will automatically terminate in 30 minutes
here's some useful information
uuid:           12341234-12341234-12341234
rpc endpoint:   http://ctf.example.xyz:8545/12341234-12341234-12341234")
private key:    0xabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd
setup contract: 0x1234123412341234123412341234123412341234
```

### analysis: 4. Создать уязвимый контракт

Для взаимодействия с блокчейном вам понадобиться любой клиент, который поддерживает JSON-RPC. В качестве примера будет использоваться CLI инструмент Cast из пакета инструментов Foundry Вот так можно будет выполнить вызов в контракту-деплоеру для создания уязвимого контракта: В ответ получим адрес нашего уязвимого контракта Обратите внимание, что для корректной передачи этого значения в следующую команду надо убрать лишние нули (длина адреса контракта с учётом *0х* - 42). Получится 0xada0c6f1341a

```bash
cast call --rpc-url $RPC $SETUP_CONTRACT_ADDRESS "challenge()"
```

### analysis: 4. Создать уязвимый контракт (command 2)

Для взаимодействия с блокчейном вам понадобиться любой клиент, который поддерживает JSON-RPC. В качестве примера будет использоваться CLI инструмент Cast из пакета инструментов Foundry Вот так можно будет выполнить вызов в контракту-деплоеру для создания уязвимого контракта: В ответ получим адрес нашего уязвимого контракта Обратите внимание, что для корректной передачи этого значения в следующую команду надо убрать лишние нули (длина адреса контракта с учётом *0х* - 42). Получится 0xada0c6f1341a

```bash
0x000000000000000000000000ada0c6f1341aa66a45b3e3256c98034118590c42
```

### exploitation: 5. Вызвать функцию solve()

Для финального шага мы так же через *cast* вызываем метод *solve()*: При успешном вызове вывод будет содержать множество параметров, такие как: Это говорит о том, что у вас получилось вызвать функцию.

```bash
cast send --rpc-url $RPC --private-key $PRIVATE_KEY 0xada0c6f1341aa66a45b3e3256c98034118590c42 "solve()"
```

### exploitation: 5. Вызвать функцию solve() (command 2)

Для финального шага мы так же через *cast* вызываем метод *solve()*: При успешном вызове вывод будет содержать множество параметров, такие как: Это говорит о том, что у вас получилось вызвать функцию.

Documented artifact:
blockHash: 0x....
blockNumber: 9924256
...
status                  1
transactionHash         0x.....
transactionIndex        0
type                    2

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/MCTF/2023-Junior/Quals/blockchain/Web_3_0_WELCOME/web3-welcome-guide.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/MCTF/2023-Junior/Quals/blockchain/Web_3_0_WELCOME/web3-welcome-guide.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

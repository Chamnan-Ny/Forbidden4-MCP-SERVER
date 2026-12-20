# Hackergame 2023 Writeups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8C5A1C79489CD02C`
> Repository: USTC-Hackergame/hackergame2023-writeups
> Original path: players/mobyw/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/mobyw/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

检查页面元素可以看到表单提交到的地址： 删去 type="hidden"，会显示一个输入框，输入 100 提交，即可获取 flag。

## Concept

检查页面元素可以看到表单提交到的地址： 删去 type="hidden"，会显示一个输入框，输入 100 提交，即可获取 flag。

## Objective

Reproduce the documented solution for Hackergame 2023 Writeups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Hackergame 启动
- 组委会模拟器
- 组委会模拟器 (command 2)

## Tools

python

## Phases

### analysis: Hackergame 启动

检查页面元素可以看到表单提交到的地址： 删去 type="hidden"，会显示一个输入框，输入 100 提交，即可获取 flag。

Documented artifact:

### analysis: 组委会模拟器

直接构造撤回消息对应的 HTTP 请求，按照需要的延时时间发送即可。 Python 异步代码示例： _dependencies_

```bash
python = "^3.8"
httpx = ">=0.20.0,=0.6.0,<1.0.0"
```

### analysis: 组委会模拟器 (command 2)

直接构造撤回消息对应的 HTTP 请求，按照需要的延时时间发送即可。 Python 异步代码示例： _dependencies_

```python
import re
from asyncio import AbstractEventLoop, gather, get_event_loop, sleep
from typing import Any, Coroutine, Dict, List, Literal, Union

from httpx import AsyncClient, Response
from loguru import logger

TOKEN = <REDACTED_SECRET>"
HOST = "http://server:1919"

CHECK_TOKEN_URL = f"{HOST}/api/checkToken"
GET_MESSAGE_URL = f"{HOST}/api/getMessages"
DELETE_MESSAGE_URL = f"{HOST}/api/deleteMessage"
GET_FLAG_URL = f"{HOST}/api/getflag"

PATTERN = re.compile(r"hack\[[a-z]+\]")

async def request(
    method: Literal["GET", "POST"],
    url: str,
    headers: Dict[str, str] = {},
    params: Dict[str, Any] = {},
    json: Dict[str, Any] = {},
) -> Response:
    async with AsyncClient(headers=headers, timeout=10) as client:
        if method == "GET":
            responce: Response = await client.get(url, params=params)
        elif method == "POST":
            responce: Response = await client.post(url, json=json)
        if responce.is_error:
            raise RuntimeError(f"Request error: {responce.status_code}")
        return responce

async def set_token() -> str:
    responce: Response = await request("GET", CHECK_TOKEN_URL, params={"token": TOKEN})
    assert "Set-Cookie" in responce.headers
    return responce.headers["Set-Cookie"]

async def get_message(cookie: str) -> List[Dict[str, Union[float, str]]]:
    responce: Response = await request(
        "POST", GET_MESSAGE_URL, headers={"Cookie": cookie}
    )
    data = responce.json()
    assert "messages" in data
    return list(data["messages"])

async def delete_message(msg_id: int, delay: float, cookie: str) -> None:
    await sleep(delay)
    responce: Response = await request(
        "POST", DELETE_MESSAGE_URL, headers={"Cookie": cookie}, json={"id": msg_id}
    )
    data = responce.json()
    assert "success" in data
    assert data["success"] == True
    logger.info(f"Message {msg_id} deleted")

async def get_flag(cookie: str) -> str:
    responce: Response = await request("POST", GET_FLAG_URL, headers={"Cookie": cookie})
    data = responce.json()
    assert "success" in data
    assert data["success"] == True
    assert "flag" in data
    return str(data["flag"])

if __name__ == "__main__":
    logger.info("Start")
    loop: AbstractEventLoop = get_event_loop()

    logger.info("Processing set_token")
    cookie: str = loop.run_until_complete(set_token())

    logger.info("Processing get_message")
    msg_list: List[Dict[str, float | str]] = loop.run_until_complete(
        get_message(cookie)
    )

    tasks: List[Coroutine[Any, Any, None]] = []
    for msg_id, msg in enumerate(msg_list):
        assert isinstance(msg["delay"], float)
        assert isinstance(msg["text"], str)
        if re.search(PATTERN, msg["text"]):
            tasks.append(delete_message(msg_id, msg["delay"], cookie))
    logger.info(f"Total {len(tasks)} delete tasks")
    loop.run_until_complete(gather(*tasks))

    logger.info("Processing get_flag")
    flag: str = loop.run_until_complete(get_flag(cookie))
    logger.success(f"Flag: {flag}")

    loop.close()
```

## Source

- Repository: `USTC-Hackergame/hackergame2023-writeups`
- Path: `players/mobyw/README.md`
- Commit: `8e142735f69af817f0ce323fac6dfc576dd8f8ef`
- URL: https://github.com/USTC-Hackergame/hackergame2023-writeups/blob/8e142735f69af817f0ce323fac6dfc576dd8f8ef/players/mobyw/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

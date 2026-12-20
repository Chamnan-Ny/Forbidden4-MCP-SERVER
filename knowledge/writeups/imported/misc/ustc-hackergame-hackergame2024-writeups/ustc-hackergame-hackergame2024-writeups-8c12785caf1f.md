# Mako #Ciallo～(∠・ω< )⌒ writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4013E4B249A2AA5D`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Mako #Ciallo～(∠・ω )⌒★/wp.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Mako%20#Ciallo～(∠・ω%20)⌒★/wp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

~~致敬传奇CTF靶场小猿口算~~ 直接用Selenium模拟浏览器，接着读取js内容 try: driver.get("http://{target_ip}:12122/") time.sleep(5) # 为了输入token state_values = driver.execute_script("return state.values") for pair in state_values: print(pair) answer = "" driver.execute_script("state.inputs.push(arguments[0])", answer) time.sleep(0.00001) driver.execute_script("submit(state.inputs)") var flip uint64 polyDegree := 48 for i := 0; i >= 1 } digest := uint64((1 > 1) ^ flip } else { digest >>= 1 } } } return digest ^ uint64((1<<polyDegree)-1) } func hash(input []byte, polyMiddle uint64) []byte { digest := crc(input, polyMiddle) u2, u1, u0 := uint64(0xdbeEaed4cF43), uint64(0xFDFECeBdeeD9), uint64(0xB7E85A4E5Dcd) digest = (dige

## Concept

~~致敬传奇CTF靶场小猿口算~~ 直接用Selenium模拟浏览器，接着读取js内容 try: driver.get("http://{target_ip}:12122/") time.sleep(5) # 为了输入token state_values = driver.execute_script("return state.values") for pair in state_values: print(pair) answer = "" driver.execute_script("state.inputs.push(arguments[0])", answer) time.sleep(0.00001) driver.execute_script("submit(state.inputs)") var flip uint64 polyDegree := 48 for i := 0; i >= 1 } digest := uint64((1 > 1) ^ flip } else { digest >>= 1 } } } return digest ^ uint64((1<<polyDegree)-1) } func hash(input []byte, polyMiddle uint64) []byte { digest := crc(input, polyMiddle) u2, u1, u0 := uint64(0xdbeEaed4cF43), uint64(0xFDFECeBdeeD9), uint64(0xB7E85A4E5Dcd) digest = (dige

## Objective

Reproduce the documented solution for Mako #Ciallo～(∠・ω< )⌒ writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 比大小王
- 比大小王 (command 2)
- 比大小王 (command 3)

## Tools

python

## Phases

### analysis: 比大小王

~~致敬传奇CTF靶场小猿口算~~ 直接用Selenium模拟浏览器，接着读取js内容 try: driver.get("http://{target_ip}:12122/") time.sleep(5) # 为了输入token state_values = driver.execute_script("return state.values") for pair in state_values: print(pair) answer = "" driver.execute_script("state.inputs.push(arguments[0])", answer) time.sleep(0.00001) driver.execute_script("submit(state.inputs)") var flip uint64 polyDegree := 48 for i := 0; i >= 1 } digest := uint64((1 > 1) ^ flip } else { digest >>= 1 } } } return digest ^ uint64((1 2*

**Expected:** return state.

### analysis: 比大小王 (command 2)

~~致敬传奇CTF靶场小猿口算~~ 直接用Selenium模拟浏览器，接着读取js内容 try: driver.get("http://{target_ip}:12122/") time.sleep(5) # 为了输入token state_values = driver.execute_script("return state.values") for pair in state_values: print(pair) answer = "" driver.execute_script("state.inputs.push(arguments[0])", answer) time.sleep(0.00001) driver.execute_script("submit(state.inputs)") var flip uint64 polyDegree := 48 for i := 0; i >= 1 } digest := uint64((1 > 1) ^ flip } else { digest >>= 1 } } } return digest ^ uint64((1<<p

Documented artifact:
经实验，此代码在14900K上以400w+整机功耗运行仅需6天即可跑出结果，这样的效率会使我损失高达一顿KFC的电费

所以：

#### 四、拥抱CUDA
经过对14900K缩缸问题一段时间的思考，我决定让4090担起爆破的重任，于是便有了下面的代码：

**Expected:** return state.

### analysis: 比大小王 (command 3)

~~致敬传奇CTF靶场小猿口算~~ 直接用Selenium模拟浏览器，接着读取js内容 try: driver.get("http://{target_ip}:12122/") time.sleep(5) # 为了输入token state_values = driver.execute_script("return state.values") for pair in state_values: print(pair) answer = "" driver.execute_script("state.inputs.push(arguments[0])", answer) time.sleep(0.00001) driver.execute_script("submit(state.inputs)") var flip uint64 polyDegree := 48 for i := 0; i >= 1 } digest := uint64((1 > 1) ^ flip } else { digest >>= 1 } } } return digest ^ uint64((1 tiny-qr.html 来源：[GitHub](https://github.com/six-two/qr.html/blob/main/tiny-qr.html)

**Expected:** return state.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Mako #Ciallo～(∠・ω )⌒★/wp.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Mako%20#Ciallo～(∠・ω%20)⌒★/wp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

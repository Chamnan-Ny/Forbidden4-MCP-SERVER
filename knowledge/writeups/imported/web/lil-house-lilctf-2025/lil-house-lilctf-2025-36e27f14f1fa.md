# LilCTF WriteUp By 长信

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D52E713279F1969`
> Repository: Lil-House/LilCTF-2025
> Original path: players-writeup/长信/README.md
> Source: https://github.com/Lil-House/LilCTF-2025/blob/edc97b93dfd2835a3de33409556141894865a0f8/players-writeup/长信/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** LilCTF 2025
**Difficulty:** 

## Description

拿到题目打开靶机主要是注册登录的东西，能白盒干嘛黑盒，先看看附件 审计源码： 先摸清楚大概逻辑，然后从利用点一步一步回溯。 首先定位到路由/execute_command,发现回先执行函数check_time_api跟一下 该函数通过调用当前登录用户的“时间 API”接口，获取远程时间，并判断该时间是否在 2066 年或之后 再定位到更新api接口的函数，看到函数名应该能想到这是admin才能执行的操作，在靶机注册了一个用户确实没有该功能，访问/execute_command也只会返回'2066年才完工哈，你可以穿越到2066年看看'因此现在关键点就是先拿到admin权限然后再设置时间api通过时间判定。 在登录用户后还注意到token解了一下： 后面乱码估计可能是加密信息？应该没法session伪造 继续读源码 看到一段非常关键的提示信息 看到这个就想到伪随机数爆破，再找找SERVER_START_TIME在哪里定义了 发现在/server_info路由会返回该信息，而且好像也不需要admin权限 bp抓到这个包 "server_start_time":1755442533.0704281 估计同一个靶机该值是一直不变的，类似伪随机数的种子 然后定位到忘记密码和重设密码功能，发现重设密码需要填入一个token token = <REDACTED_SECRET>'token') 再看到token生成的逻辑 这时候就让ai结合上面信息搞了一个生成token的脚本如下： 刚开始一直跑不通，让ai调很久都不行，然后去搜了好久原来是最新的python3.14才支持的uuid6-8，安装

## Concept

拿到题目打开靶机主要是注册登录的东西，能白盒干嘛黑盒，先看看附件 审计源码： 先摸清楚大概逻辑，然后从利用点一步一步回溯。 首先定位到路由/execute_command,发现回先执行函数check_time_api跟一下 该函数通过调用当前登录用户的“时间 API”接口，获取远程时间，并判断该时间是否在 2066 年或之后 再定位到更新api接口的函数，看到函数名应该能想到这是admin才能执行的操作，在靶机注册了一个用户确实没有该功能，访问/execute_command也只会返回'2066年才完工哈，你可以穿越到2066年看看'因此现在关键点就是先拿到admin权限然后再设置时间api通过时间判定。 在登录用户后还注意到token解了一下： 后面乱码估计可能是加密信息？应该没法session伪造 继续读源码 看到一段非常关键的提示信息 看到这个就想到伪随机数爆破，再找找SERVER_START_TIME在哪里定义了 发现在/server_info路由会返回该信息，而且好像也不需要admin权限 bp抓到这个包 "server_start_time":1755442533.0704281 估计同一个靶机该值是一直不变的，类似伪随机数的种子 然后定位到忘记密码和重设密码功能，发现重设密码需要填入一个token token = <REDACTED_SECRET>'token') 再看到token生成的逻辑 这时候就让ai结合上面信息搞了一个生成token的脚本如下： 刚开始一直跑不通，让ai调很久都不行，然后去搜了好久原来是最新的python3.14才支持的uuid6-8，安装

## Objective

Reproduce the documented solution for LilCTF WriteUp By 长信 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 解题思路：
- 解题思路： (command 2)
- 解题思路： (command 3)

## Tools

netcat, python, pwntools, file, pycryptodome, sage, fpylll

## Phases

### analysis: 解题思路：

拿到题目打开靶机主要是注册登录的东西，能白盒干嘛黑盒，先看看附件 审计源码： 先摸清楚大概逻辑，然后从利用点一步一步回溯。 首先定位到路由/execute_command,发现回先执行函数check_time_api跟一下 该函数通过调用当前登录用户的“时间 API”接口，获取远程时间，并判断该时间是否在 2066 年或之后 再定位到更新api接口的函数，看到函数名应该能想到这是admin才能执行的操作，在靶机注册了一个用户确实没有该功能，访问/execute_command也只会返回'2066年才完工哈，你可以穿越到2066年看看'因此现在关键点就是先拿到admin权限然后再设置时间api通过时间判定。 在登录用户后还注意到token解了一下： 后面乱码估计可能是加密信息？应该没法session伪造 继续读源码 看到一段非常关键的提示信息 看到这个就想到伪随机数爆破，再找找SERVER_START_TIME在哪里定义了 发现在/server_info路由会返回该信息，而且好像也不需要admin权限 bp抓到这个包 "server_start_time":1755442533.0704

```python
def check_time_api():
    user = User.query.get(session['user_id'])
    try:
        response = requests.get(user.time_api)
        data = response.json()
        datetime_str = data.get('data', '').get('datetime', '')
        if datetime_str:
            print(datetime_str)
            current_time = datetime.fromisoformat(datetime_str)
            return current_time.year >= 2066
    except Exception as e:
        return None
    return None
```

**Expected:** {"date":"2066-02-01T12:30:00"}

### analysis: 解题思路： (command 2)

拿到题目打开靶机主要是注册登录的东西，能白盒干嘛黑盒，先看看附件 审计源码： 先摸清楚大概逻辑，然后从利用点一步一步回溯。 首先定位到路由/execute_command,发现回先执行函数check_time_api跟一下 该函数通过调用当前登录用户的“时间 API”接口，获取远程时间，并判断该时间是否在 2066 年或之后 再定位到更新api接口的函数，看到函数名应该能想到这是admin才能执行的操作，在靶机注册了一个用户确实没有该功能，访问/execute_command也只会返回'2066年才完工哈，你可以穿越到2066年看看'因此现在关键点就是先拿到admin权限然后再设置时间api通过时间判定。 在登录用户后还注意到token解了一下： 后面乱码估计可能是加密信息？应该没法session伪造 继续读源码 看到一段非常关键的提示信息 看到这个就想到伪随机数爆破，再找找SERVER_START_TIME在哪里定义了 发现在/server_info路由会返回该信息，而且好像也不需要admin权限 bp抓到这个包 "server_start_time":1755442533.0704

```python
def admin_settings():
    user = User.query.get(session['user_id'])
    
    if request.method == 'POST':
        new_api = request.form.get('time_api')
        user.time_api = new_api
        db.session.commit()
        flash('成功更新API！', 'success')
        return redirect(url_for('admin_settings'))
```

**Expected:** {"date":"2066-02-01T12:30:00"}

### analysis: 解题思路： (command 3)

拿到题目打开靶机主要是注册登录的东西，能白盒干嘛黑盒，先看看附件 审计源码： 先摸清楚大概逻辑，然后从利用点一步一步回溯。 首先定位到路由/execute_command,发现回先执行函数check_time_api跟一下 该函数通过调用当前登录用户的“时间 API”接口，获取远程时间，并判断该时间是否在 2066 年或之后 再定位到更新api接口的函数，看到函数名应该能想到这是admin才能执行的操作，在靶机注册了一个用户确实没有该功能，访问/execute_command也只会返回'2066年才完工哈，你可以穿越到2066年看看'因此现在关键点就是先拿到admin权限然后再设置时间api通过时间判定。 在登录用户后还注意到token解了一下： 后面乱码估计可能是加密信息？应该没法session伪造 继续读源码 看到一段非常关键的提示信息 看到这个就想到伪随机数爆破，再找找SERVER_START_TIME在哪里定义了 发现在/server_info路由会返回该信息，而且好像也不需要admin权限 bp抓到这个包 "server_start_time":1755442533.0704

```python
# 欸我艹这两行代码测试用的忘记删了，欸算了都发布了，我们都在用力地活着，跟我的下班说去吧。
# 反正整个程序没有一个地方用到random库。应该没有什么问题。
import random
random.seed(SERVER_START_TIME)
```

**Expected:** {"date":"2066-02-01T12:30:00"}

## Source

- Repository: `Lil-House/LilCTF-2025`
- Path: `players-writeup/长信/README.md`
- Commit: `edc97b93dfd2835a3de33409556141894865a0f8`
- URL: https://github.com/Lil-House/LilCTF-2025/blob/edc97b93dfd2835a3de33409556141894865a0f8/players-writeup/长信/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

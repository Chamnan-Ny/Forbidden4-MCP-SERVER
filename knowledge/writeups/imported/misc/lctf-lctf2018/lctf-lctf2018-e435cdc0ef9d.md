# L playground2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-83C24CC8F62E0F04`
> Repository: LCTF/LCTF2018
> Original path: Writeup/L playground2/README.md
> Source: https://github.com/LCTF/LCTF2018/blob/8247f7bd25e9d2e3b4e7fbc3932a8ce5291a3913/Writeup/L%20playground2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** LCTF 2018
**Difficulty:** 

## Description

首先访问网页，可以看到界面，hello user和一个超链接。 点击打开新世界大门会打开一个新网页，可以看到一部分源码如下。 分析代码可以看出，web接收url参数，并对其进行解析，分类出协议、主机名、路径等信息，如果协议是file时，会尝试解析文件。 关键代码在于parse_file函数： 首先os.path.join函数，查看原型/xxxx/python3.7/posixpath.py： 可以看出，当*p中某参数以分隔符开头时，路径会变成该参数，即对于os.path.join("/home/xxx/project", "/etc/passwd")，结果是/etc/passwd。 看到这里，我们可以构造任意路径了，继续看代码，下面几行是过滤条件： 首先不允许./和..的存在，防止跳到上层目录，之后限定了文件名一定要以base_dir开头，而base_dir是base_dir = os.path.dirname(os.path.abspath(file))，接下来呢限定文件不能以py结尾且flag不出现在文件名中。 之后几行代码会对文件读取，如果是目录就列出目录中文件内容，如果是文件就会返回文件内容，否则返回找不到文件。 综合以上信息，我们只能访问以当前目录的上一层开头，并且不能是python源代码文件，于是很显然我们可以利用pyc文件，再反编译成py文件，进行源代码审计。 查看当前源代码网页url：http://127.0.0.1:5000/sandbox?url=file://sandbox/1.txt&token=<REDACTED_SECRET>

## Concept

首先访问网页，可以看到界面，hello user和一个超链接。 点击打开新世界大门会打开一个新网页，可以看到一部分源码如下。 分析代码可以看出，web接收url参数，并对其进行解析，分类出协议、主机名、路径等信息，如果协议是file时，会尝试解析文件。 关键代码在于parse_file函数： 首先os.path.join函数，查看原型/xxxx/python3.7/posixpath.py： 可以看出，当*p中某参数以分隔符开头时，路径会变成该参数，即对于os.path.join("/home/xxx/project", "/etc/passwd")，结果是/etc/passwd。 看到这里，我们可以构造任意路径了，继续看代码，下面几行是过滤条件： 首先不允许./和..的存在，防止跳到上层目录，之后限定了文件名一定要以base_dir开头，而base_dir是base_dir = os.path.dirname(os.path.abspath(file))，接下来呢限定文件不能以py结尾且flag不出现在文件名中。 之后几行代码会对文件读取，如果是目录就列出目录中文件内容，如果是文件就会返回文件内容，否则返回找不到文件。 综合以上信息，我们只能访问以当前目录的上一层开头，并且不能是python源代码文件，于是很显然我们可以利用pyc文件，再反编译成py文件，进行源代码审计。 查看当前源代码网页url：http://127.0.0.1:5000/sandbox?url=file://sandbox/1.txt&token=<REDACTED_SECRET>

## Objective

Reproduce the documented solution for L playground2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import re
import os
http_schema = re.compile(r"https?")
url_parser = re.compile(r"(\w+)://([\w\-@\.:]+)/?([\w/_\-@&\?\.=%()]+)?(#[\w\-@&_\?()/%]+)?")
base_dir = os.path.dirname(os.path.abspath(__file__))
sandbox_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sandbox")
def parse_file(path):
    filename = os.path.join(sandbox_dir, path)
    if "./" in filename or ".." in filename:
        return "invalid content in url"
    if not filename.startswith(base_dir):
        return "url have to start with %s" % base_dir
    if filename.endswith("py") or "flag" in filename:
        return "invalid content in filename"
    if os.path.isdir(filename):
        file_list = os.listdir(filename)
        return ", ".join(file_list)
    elif os.path.isfile(filename):
        with open(filename, "rb") as f:
            content = f.read()
        return content
    else:
        return "can't find file"
def parse(url):
    fragments = url_parser.findall(url)
    if len(fragments) != 1 or len(fragments[0]) != 4:
        return("invalid url")
    schema = fragments[0][0]
    host = fragments[0][1]
    path = fragments[0][2]
    if http_schema.match(schema):
        return "It's a valid http url"
    elif schema == "file":
        if host != "sandbox":
            return "wrong file path"
        return parse_file(path)
    else:
        return "unknown schema"

@app.route('/sandbox')
def render_static():
    url = request.args.get("url")
    try:
        if url is None or url == "":
            content = "no url input"
        else:
            content = parse(url)
        resp = make_response(content)
    except Exception:
        resp = make_response("url error")
    resp.mimetype = "text/plain"
    return resp
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
def parse_file(path):
    filename = os.path.join(sandbox_dir, path)
    if "./" in filename or ".." in filename:
        return "invalid content in url"
    if not filename.startswith(base_dir):
        return "url have to start with %s" % base_dir
    if filename.endswith("py") or "flag" in filename:
        return "invalid content in filename"
    if os.path.isdir(filename):
        file_list = os.listdir(filename)
        return ", ".join(file_list)
    elif os.path.isfile(filename):
        with open(filename, "rb") as f:
            content = f.read()
        return content
    else:
        return "can't find file"
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
# Join pathnames.
# Ignore the previous parts if a part is absolute.
# Insert a '/' unless the first part is empty or already ends in '/'.

def join(a, *p):
    """Join two or more pathname components, inserting '/' as needed.
    If any component is an absolute path, all previous path components
    will be discarded.  An empty last part will result in a path that
    ends with a separator."""
    a = os.fspath(a)
    sep = _get_sep(a)
    path = a
    try:
        if not p:
            path[:0] + sep  #23780: Ensure compatible data type even if p is null.
        for b in map(os.fspath, p):
            if b.startswith(sep):
                path = b
            elif not path or path.endswith(sep):
                path += b
            else:
                path += sep + b
    except (TypeError, AttributeError, BytesWarning):
        genericpath._check_arg_types('join', a, *p)
        raise
    return path
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
if "./" in filename or ".." in filename:
        return "invalid content in url"
    if not filename.startswith(base_dir):
        return "url have to start with %s" % base_dir
    if filename.endswith("py") or "flag" in filename:
        return "invalid content in filename"
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
from flag import FLAG

if username == "admin":
    content=escape(FLAG)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
from hash import MDA
from flag import seed

def encode(info):
    return str(base64.b32encode(bytes(info, 'utf-8')), 'utf-8')

def decode(info):
    return str(base64.b32decode(bytes(info, 'utf-8')), 'utf-8')

def hash_encode(info):
    md = MDA(seed)
    return md.grouping(info)

def hash_verify(hash_info, info):
    return hash_encode(info) == hash_info

def session_encode(info):
    return "%s.%s" % (encode(info), hash_encode(info))
```

## Source

- Repository: `LCTF/LCTF2018`
- Path: `Writeup/L playground2/README.md`
- Commit: `8247f7bd25e9d2e3b4e7fbc3932a8ce5291a3913`
- URL: https://github.com/LCTF/LCTF2018/blob/8247f7bd25e9d2e3b4e7fbc3932a8ce5291a3913/Writeup/L%20playground2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

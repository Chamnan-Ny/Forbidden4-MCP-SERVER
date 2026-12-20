# idek 2022 Web && Crypto Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3338E55249C0F0B1`
> Repository: r3kapig/writeup
> Original path: 20230120-idek2022-Web_Crypto/README.md
> Source: https://github.com/r3kapig/writeup/blob/619a9df412a98292627d4be46010065fe09f50b5/20230120-idek2022-Web_Crypto/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 20230120 Idek 2022 Web Crypto
**Difficulty:** 

## Description

本题当时没有做出来属于赛后复现,不过比较有意思 作者参考了部分来自以下文章的思路 https://blog.abdulrah33m.com/prototype-pollution-in-python/ 题目有点原型链污染的味道，也可以说是借鉴了pyjail的一些思路，很有意思的一道题目。 作者提供了对于 pydash.set_ 的封装，可以通过变量路径设置值，类似一个高级版的 setattr。比如：

## Concept

本题当时没有做出来属于赛后复现,不过比较有意思 作者参考了部分来自以下文章的思路 https://blog.abdulrah33m.com/prototype-pollution-in-python/ 题目有点原型链污染的味道，也可以说是借鉴了pyjail的一些思路，很有意思的一道题目。 作者提供了对于 pydash.set_ 的封装，可以通过变量路径设置值，类似一个高级版的 setattr。比如：

## Objective

Reproduce the documented solution for idek 2022 Web && Crypto Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Readme:
- Readme: (command 2)
- Readme: (command 3)
- SimpleFileServer:

## Tools

netcat, python, pwntools, file, gmpy2, pycryptodome, sage

## Phases

### analysis: Readme:

很简单签到题，算是个逻辑漏洞问题 这个程序中只有一个路由 首先简单看一下可以得出程序逻辑如果能成功走到justReadIt函数最下方就能获得flag 我们一点一点来看，首先是接受了一个传来的json数据，解析保存到reqData当中，从下面可以看出只接受一个完全由数字组成的int数组，字段名叫orders 之后会用randomData初始化一个reader 而这个randomData则是由initRandomData函数初始化，记住这个password复制在了12625之后 初始化之后会遍历reqData.Orders 调用CheckReadOrder检查oders中的int值范围是否在0-100 之后根据数值读出指定位数的值 这个函数功能就是读32位，之后与password比较，成功返回true，而我们前面说过这个password复制在了12625之后，并且oders数组容量最多只能有10个数字 就算全取最大100，10个也才1000，距离我们的12625还差很远 再往前看发现read之前 有这样一个调用，如果size大于等于100会调用一个bufio.NewReader 这个def

```go
http.HandleFunc("/just-read-it", justReadIt)
```

### analysis: Readme: (command 2)

很简单签到题，算是个逻辑漏洞问题 这个程序中只有一个路由 首先简单看一下可以得出程序逻辑如果能成功走到justReadIt函数最下方就能获得flag 我们一点一点来看，首先是接受了一个传来的json数据，解析保存到reqData当中，从下面可以看出只接受一个完全由数字组成的int数组，字段名叫orders 之后会用randomData初始化一个reader 而这个randomData则是由initRandomData函数初始化，记住这个password复制在了12625之后 初始化之后会遍历reqData.Orders 调用CheckReadOrder检查oders中的int值范围是否在0-100 之后根据数值读出指定位数的值 这个函数功能就是读32位，之后与password比较，成功返回true，而我们前面说过这个password复制在了12625之后，并且oders数组容量最多只能有10个数字 就算全取最大100，10个也才1000，距离我们的12625还差很远 再往前看发现read之前 有这样一个调用，如果size大于等于100会调用一个bufio.NewReader 这个def

```go
func justReadIt(w http.ResponseWriter, r *http.Request) {
        defer r.Body.Close()

        body, err := ioutil.ReadAll(r.Body)
        if err != nil {
                w.WriteHeader(500)
                w.Write([]byte("bad request\n"))
                return
        }

        reqData := ReadOrderReq{}
        if err := json.Unmarshal(body, &reqData); err != nil {
                w.WriteHeader(500)
                w.Write([]byte("invalid body\n"))
                return
        }

        if len(reqData.Orders) > MaxOrders {
                w.WriteHeader(500)
                w.Write([]byte("whoa there, max 10 orders!\n"))
                return
        }

        reader := bytes.NewReader(randomData)
        validator := NewValidator()

        ctx := context.Background()
        for _, o := range reqData.Orders {
                if err := validator.CheckReadOrder(o); err != nil {
                        w.WriteHeader(500)
                        w.Write([]byte(fmt.Sprintf("error: %v\n", err)))
                        return
                }

                ctx = WithValidatorCtx(ctx, reader, int(o))
                _, err := validator.Read(ctx)
                if err != nil {
                        w.WriteHeader(500)
                        w.Write([]byte(fmt.Sprintf("failed to read: %v\n", err)))
                        return
                }
        }

        if err := validator.Validate(ctx); err != nil {
                w.WriteHeader(500)
                w.Write([]byte(fmt.Sprintf("validation failed: %v\n", err)))
                return
        }

        w.WriteHeader(200)
        w.Write([]byte(os.Getenv("FLAG")))
}
```

### analysis: Readme: (command 3)

很简单签到题，算是个逻辑漏洞问题 这个程序中只有一个路由 首先简单看一下可以得出程序逻辑如果能成功走到justReadIt函数最下方就能获得flag 我们一点一点来看，首先是接受了一个传来的json数据，解析保存到reqData当中，从下面可以看出只接受一个完全由数字组成的int数组，字段名叫orders 之后会用randomData初始化一个reader 而这个randomData则是由initRandomData函数初始化，记住这个password复制在了12625之后 初始化之后会遍历reqData.Orders 调用CheckReadOrder检查oders中的int值范围是否在0-100 之后根据数值读出指定位数的值 这个函数功能就是读32位，之后与password比较，成功返回true，而我们前面说过这个password复制在了12625之后，并且oders数组容量最多只能有10个数字 就算全取最大100，10个也才1000，距离我们的12625还差很远 再往前看发现read之前 有这样一个调用，如果size大于等于100会调用一个bufio.NewReader 这个def

```go
type ReadOrderReq struct {
        Orders []int `json:"orders"`
}
```

### analysis: SimpleFileServer:

也是python的flask的题目 可以看到获得flag的条件，那就是成为admin，所以很容易猜测到考点是session伪造，而flask里面这个session的生成通常和变量app.config["SECRET_KEY"]息息相关 因此一切的前提是我们能获得这个SECRET_KEY 而这部分生成在config.py当中 要爆破这部分很明显一是我们需要知道这个time.time()的值，另一个还需要知道SECRET_OFFSET的偏移 除开注册与登录路由，upoad支持上传一个zip文件并解压到指定目录 uploads/xxx路由支持我们之间读取上传解压后的文件内容 这个读文件部分按理说只能读取uploads下的文件，看看底层实现用的是safe_join不支持跨目录读取 可以看到在这里获取路径path后，最终调用open打开文件并返回内容 解决方法是可以配合symlink软连接实现任意文件读，这样我们一方面可以读config.py获取SECRET_OFFSET 另一方面为了得到时间 可以看到题目很良心的在server.log当中输出了time 不过这个时间不是精确的，通过转换为时间戳

```python
@app.route("/flag")
def flag():
    if not session.get("admin"):
        return "Unauthorized!"
    return subprocess.run("./flag", shell=True, stdout=subprocess.PIPE).stdout.decode("utf-8")
```

### analysis: SimpleFileServer: (command 2)

也是python的flask的题目 可以看到获得flag的条件，那就是成为admin，所以很容易猜测到考点是session伪造，而flask里面这个session的生成通常和变量app.config["SECRET_KEY"]息息相关 因此一切的前提是我们能获得这个SECRET_KEY 而这部分生成在config.py当中 要爆破这部分很明显一是我们需要知道这个time.time()的值，另一个还需要知道SECRET_OFFSET的偏移 除开注册与登录路由，upoad支持上传一个zip文件并解压到指定目录 uploads/xxx路由支持我们之间读取上传解压后的文件内容 这个读文件部分按理说只能读取uploads下的文件，看看底层实现用的是safe_join不支持跨目录读取 可以看到在这里获取路径path后，最终调用open打开文件并返回内容 解决方法是可以配合symlink软连接实现任意文件读，这样我们一方面可以读config.py获取SECRET_OFFSET 另一方面为了得到时间 可以看到题目很良心的在server.log当中输出了time 不过这个时间不是精确的，通过转换为时间戳

```python
app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
```

### analysis: SimpleFileServer: (command 3)

也是python的flask的题目 可以看到获得flag的条件，那就是成为admin，所以很容易猜测到考点是session伪造，而flask里面这个session的生成通常和变量app.config["SECRET_KEY"]息息相关 因此一切的前提是我们能获得这个SECRET_KEY 而这部分生成在config.py当中 要爆破这部分很明显一是我们需要知道这个time.time()的值，另一个还需要知道SECRET_OFFSET的偏移 除开注册与登录路由，upoad支持上传一个zip文件并解压到指定目录 uploads/xxx路由支持我们之间读取上传解压后的文件内容 这个读文件部分按理说只能读取uploads下的文件，看看底层实现用的是safe_join不支持跨目录读取 可以看到在这里获取路径path后，最终调用open打开文件并返回内容 解决方法是可以配合symlink软连接实现任意文件读，这样我们一方面可以读config.py获取SECRET_OFFSET 另一方面为了得到时间 可以看到题目很良心的在server.log当中输出了time 不过这个时间不是精确的，通过转换为时间戳

```python
@app.route("/upload", methods=["GET", "POST"])
def upload():
    if not session.get("uid"):
        return redirect("/login")
    if request.method == "GET":
        return render_template("upload.html")

    if "file" not in request.files:
        flash("You didn't upload a file!", "danger")
        return render_template("upload.html")
    
    file = request.files["file"]
    uuidpath = str(uuid.uuid4())
    filename = f"{DATA_DIR}uploadraw/{uuidpath}.zip"
    file.save(filename)
    subprocess.call(["unzip", filename, "-d", f"{DATA_DIR}uploads/{uuidpath}"])    
    flash(f'Your unique ID is {uuidpath}!', "success")
    logger.info(f"User {session.get('uid')} uploaded file {uuidpath}")
    return redirect("/upload")
```

### analysis: JSON Beautifier:

关键点在于 outputBox.innerHTML是没过滤的 可以看到csp是 script-src 'unsafe-eval' 'self'; object-src 'none'; beautify 中，如果设置了 config.debug JSON.stringify(userJson, null, cols)的输出会被eval() 只要能控制 cols 就可以 但是现在的问题是传统的clobbering不生效的 所以我翻了一些标签 https://portswigger.net/research/dom-clobbering-strikes-back 找到了frameset 这样就能get到一个xss了 但我们现在有一个问题 首先刚才说的东西 eval()都在beautify()里面触发 只有beautify函数被加载时候才会生效 所以需要用户输入和DOMCharacterDataModified事件被触发 但我们可以做到一个事情 首先在我们将上面属性都破坏的前提下 再加载一下main.js即可 poc大概如下

Documented artifact:
&quot;>'>

**Expected:** {"xxx":"[-3]&quot;>'>"}

### analysis: Paywall:

想看原理的移步陆队之前写的，由于有现成的工具直接当脚本小子即可 https://tttang.com/archive/1395/#toc_iconv-filter-chain 本题是用php实现的一个blog系统，除开样式读取核心代码非常简单 可以看到，对于文章内容前是PREMIUM的不能读取，FREE的则可以读 很可惜我们的flag文件恰好前面也是PREMIUM，那么要想读取这个文件很显然我们可以配合php的filter构造出FREE四个字母也就可以实现读取了 下面是工具 https://github.com/synacktiv/php_filter_chain_generator https://github.com/WAY29/php_filter_chain_generator 发现直接生成出来的虽然有FREE，但是都无法看了 然而发现把每个环节的convert.iconv.UTF8.UTF7去掉 就可以变成明文了，脚本小子表示很神奇，最后为了不丢失符号(毕竟Base64字符里面没有一些特殊符号!{}!之类的)，因此第一步事先base64enccode一下 最终得到payloa

```php
$article_content";
                die();
            }
            else {
                die('nothing here');
            }
        }
           
    ?>
```

### analysis: Paywall: (command 2)

想看原理的移步陆队之前写的，由于有现成的工具直接当脚本小子即可 https://tttang.com/archive/1395/#toc_iconv-filter-chain 本题是用php实现的一个blog系统，除开样式读取核心代码非常简单 可以看到，对于文章内容前是PREMIUM的不能读取，FREE的则可以读 很可惜我们的flag文件恰好前面也是PREMIUM，那么要想读取这个文件很显然我们可以配合php的filter构造出FREE四个字母也就可以实现读取了 下面是工具 https://github.com/synacktiv/php_filter_chain_generator https://github.com/WAY29/php_filter_chain_generator 发现直接生成出来的虽然有FREE，但是都无法看了 然而发现把每个环节的convert.iconv.UTF8.UTF7去掉 就可以变成明文了，脚本小子表示很神奇，最后为了不丢失符号(毕竟Base64字符里面没有一些特殊符号!{}!之类的)，因此第一步事先base64enccode一下 最终得到payloa

Documented artifact:
FREE�B�5$TԕT���FV��F�F��U�E�7V'65##�u�C��W%��7w5�W"����>==�@C������>==�@

### analysis: Paywall: (command 3)

想看原理的移步陆队之前写的，由于有现成的工具直接当脚本小子即可 https://tttang.com/archive/1395/#toc_iconv-filter-chain 本题是用php实现的一个blog系统，除开样式读取核心代码非常简单 可以看到，对于文章内容前是PREMIUM的不能读取，FREE的则可以读 很可惜我们的flag文件恰好前面也是PREMIUM，那么要想读取这个文件很显然我们可以配合php的filter构造出FREE四个字母也就可以实现读取了 下面是工具 https://github.com/synacktiv/php_filter_chain_generator https://github.com/WAY29/php_filter_chain_generator 发现直接生成出来的虽然有FREE，但是都无法看了 然而发现把每个环节的convert.iconv.UTF8.UTF7去掉 就可以变成明文了，脚本小子表示很神奇，最后为了不丢失符号(毕竟Base64字符里面没有一些特殊符号!{}!之类的)，因此第一步事先base64enccode一下 最终得到payloa

Documented artifact:
http://127.0.0.1/?p=php://filter/convert.base64-encode|convert.iconv.IBM860.UTF16|convert.iconv.ISO-IR-143.ISO2022CNEXT|convert.base64-decode|convert.base64-encode|convert.iconv.IBM860.UTF16|convert.iconv.ISO-IR-143.ISO2022CNEXT|convert.base64-decode|convert.base64-encode|convert.iconv.PT.UTF32|convert.iconv.KOI8-U.IBM-932|convert.iconv.SJIS.EUCJP-WIN|convert.iconv.L10.UCS4|convert.base64-decode|convert.base64-encode|convert.iconv.L5.UTF-32|convert.iconv.ISO88594.GB13000|convert.iconv.CP950.SHIFT_JISX0213|convert.iconv.UHC.JOHAB|convert.base64-decode|convert.base64-encode/resource=flag

### analysis: task manager:

本题当时没有做出来属于赛后复现,不过比较有意思 作者参考了部分来自以下文章的思路 https://blog.abdulrah33m.com/prototype-pollution-in-python/ 题目有点原型链污染的味道，也可以说是借鉴了pyjail的一些思路，很有意思的一道题目。 作者提供了对于 pydash.set_ 的封装，可以通过变量路径设置值，类似一个高级版的 setattr。比如：

**Expected:** >>> pydash.set_({"A":{"B":"C"}}, "A.B", "D")
{'A': {'B': 'D'}}

### analysis: 寻找访问 app 的方法:

在 taskmanager.py 里面调用 pydash.set_() 可以通过实例化的 TaskManager 对象利用特殊属性实现对 app 对象的修改：

Documented artifact:
pydash.set_(
    TaskManager(),
    '__init__.__globals__.__loader__.__init__.__globals__.sys.modules.__main__.app.xxx',
    'xxx'
)

## Source

- Repository: `r3kapig/writeup`
- Path: `20230120-idek2022-Web_Crypto/README.md`
- Commit: `619a9df412a98292627d4be46010065fe09f50b5`
- URL: https://github.com/r3kapig/writeup/blob/619a9df412a98292627d4be46010065fe09f50b5/20230120-idek2022-Web_Crypto/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

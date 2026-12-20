# Private Browsing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68DA12E72682EC85`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 Pre-exam 2022/Private Browsing/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/Private%20Browsing/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** AIS 3 Pre Exam 2022
**Difficulty:** 

## Description

I built my own browser-based private browsing service, it proxies your traffic and ensures no JavaSrcipt get executed to protect your privacy! Execute /readflag to get flag. Recommended readings: https://github.com/splitline/How-to-Hack-Websites

## Concept

I built my own browser-based private browsing service, it proxies your traffic and ensures no JavaSrcipt get executed to protect your privacy! Execute /readflag to get flag. Recommended readings: https://github.com/splitline/How-to-Hack-Websites

## Objective

Reproduce the documented solution for Private Browsing and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

它是使用 /api.php?action=view&url=... 來使用伺服器來 fetch 其他網站的，所以直覺上就知道可能有 SSRF。 測試 file:///etc/passwd 也能成功任意讀檔，所以只要能猜中 server 網站的目錄就能讀到 source code。若有在 Debian 系的系統上面架過網頁的經驗或是 Google 一下常見的網頁目錄應能猜中檔案是放在 /var/www/html，所以用 file:///var/www/html/api.php 就能看到 api.php 的原始碼。不過這邊也有個不用猜目錄也能讀檔的方法: file:///proc/self/cwd/api.php。 讀了一下 api.php 可知它有使用 session 來記錄瀏覽過的歷史紀錄，而 session 處理的部分都放在 session.php 之中，所以一樣去讀檔看看有沒有可利用的點。 從 session.php 可知它使用了 redis 作為 session store，但是處理 session 的部分是使用自己的 class 來處理而非 php 本身的 redis sess

```php
connect('redis', 6379);
class SessionManager
{
    function __construct($redis, $sessid, $fallback, $encode = 'serialize', $decode = 'unserialize')
    {
        $this->redis = $redis;
        $this->sessid = $sessid;
        $this->encode = $encode;
        $this->decode = $decode;
        $this->fallback = $fallback;
        $this->val = null;
    }

    function get()
    {
        if ($this->val !== null) {
            return $this->val;
        }
        if ($this->redis->exists($this->sessid)) {
            $this->val = ($this->decode)($this->redis->get($this->sessid));
        } else {
            $this->val = ($this->fallback)();
        }
        return $this->val;
    }

    function __destruct()
    {
        global $redis;
        if ($this->val !== null) {
            $redis->set($this->sessid, ($this->encode)($this->val));
        }
    }

    function __call($name, $arguments)
    {
        return $this->get()->{$name}(...$arguments);
    }

    static function load_from_cookie($name, $fallback)
    {
        global $redis;
        if (isset($_COOKIE[$name])) {
            $sessid = $_COOKIE[$name];
        } else {
            $sessid = bin2hex(random_bytes(10));
            setcookie($name, $sessid);
        }
        return new SessionManager($redis, $sessid, $fallback);
    }
}

// in api.php:
$session = SessionManager::load_from_cookie('sess_id', ['BrowsingSession', 'new']);
```

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 Pre-exam 2022/Private Browsing/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/Private%20Browsing/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

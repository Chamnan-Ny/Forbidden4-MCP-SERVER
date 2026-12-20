# 萌萌哒的报名系统

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0807B7653ED52224`
> Repository: LCTF/LCTF2017
> Original path: src/web/萌萌哒的报名系统/README.md
> Source: https://github.com/LCTF/LCTF2017/blob/b29ea3d1e772f5ad164da7759358a2808a574f4e/src/web/萌萌哒的报名系统/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** LCTF 2017
**Difficulty:** 

## Description

wp 这题提示给了IDE，那么我们可以想到PHP有款强大的IDE叫做PHPSTORM，他新建项目的时候会生成一个.idea文件夹，访问发现有一个workspace.xml文件，访问里面发现了一个xdcms2333.zip。 下载可得到整站源码 但是str_shuffle是不可预测的，不知道有没有人在这里被我坑到XD.但是真正的思路不在这里。 下面说说我在后台审计中看到了很多人用的非预期解--条件竞争。 语句执行之前登陆上去就可以绕过第一层。 其实正解是通过pre_match函数的资源消耗来绕过，因为pre_match在匹配的时候会消耗较大的资源，并且默认存在贪婪匹配，所以通过喂一个超长的字符串去给pre_match吃，导致pre_match消耗大量资源从而导致php超时，后面的php语句就不会执行。 然后再登陆既可以绕过第一层。

## Concept

wp 这题提示给了IDE，那么我们可以想到PHP有款强大的IDE叫做PHPSTORM，他新建项目的时候会生成一个.idea文件夹，访问发现有一个workspace.xml文件，访问里面发现了一个xdcms2333.zip。 下载可得到整站源码 但是str_shuffle是不可预测的，不知道有没有人在这里被我坑到XD.但是真正的思路不在这里。 下面说说我在后台审计中看到了很多人用的非预期解--条件竞争。 语句执行之前登陆上去就可以绕过第一层。 其实正解是通过pre_match函数的资源消耗来绕过，因为pre_match在匹配的时候会消耗较大的资源，并且默认存在贪婪匹配，所以通过喂一个超长的字符串去给pre_match吃，导致pre_match消耗大量资源从而导致php超时，后面的php语句就不会执行。 然后再登陆既可以绕过第一层。

## Objective

Reproduce the documented solution for 萌萌哒的报名系统 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```php
16 || strlen($username) > 16) {
        die('Invalid input');
    }

    $sth = $pdo->prepare('SELECT username FROM users WHERE username = :username');
    $sth->execute([':username' => $username]);
    if ($sth->fetch() !== false) {
        die('username has been registered');
    }

    $sth = $pdo->prepare('INSERT INTO users (username, password) VALUES (:username, :password)');
    $sth->execute([':username' => $username, ':password' => $password]);

    preg_match('/^(xdsec)((?:###|\w)+)$/i', $code, $matches);
    if (count($matches) === 3 && $admin === $matches[0]) {
        $sth = $pdo->prepare('INSERT INTO identities (username, identity) VALUES (:username, :identity)');
        $sth->execute([':username' => $username, ':identity' => $matches[1]]);
    } else {
        $sth = $pdo->prepare('INSERT INTO identities (username, identity) VALUES (:username, "GUEST")');
        $sth->execute([':username' => $username]);
    }
	echo 'alert("register success");location.href="./index.html"';
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```php
32 || strlen($password) > 32) {
        die('Invalid input');
    }

    $sth = $pdo->prepare('SELECT password FROM users WHERE username = :username');
    $sth->execute([':username' => $username]);
    if ($sth->fetch()[0] !== $password) {
        die('wrong password');
    }
    $_SESSION['username'] = $username;
	unset($_SESSION['is_logined']);
	unset($_SESSION['is_guest']);
	#echo $username;
	header("Location: member.php");
?>
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```php
prepare('SELECT identity FROM identities WHERE username = :username');
    $sth->execute([':username' => $_SESSION['username']]);
    if ($sth->fetch()[0] === 'GUEST') {
        $_SESSION['is_guest'] = true;
    }

    $_SESSION['is_logined'] = true;
	if (isset($_SESSION['is_logined']) === false || isset($_SESSION['is_guest']) === true) {
        
    }else{
		if(isset($_GET['file'])===false)
			echo "None";
		elseif(is_file($_GET['file']))
			echo "you cannot give me a file";
		else
			readfile($_GET['file']);
	}
?>
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
$admin = $admin = "xdsec"."###".str_shuffle('you_are_the_member_of_xdsec_here_is_your_flag');

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** preg_match('/^(xdsec)((?:###|\w)+)$/i', $code, $matches);

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
if ($sth->fetch()[0] === 'GUEST') {
        $_SESSION['is_guest'] = true;
    }

## Source

- Repository: `LCTF/LCTF2017`
- Path: `src/web/萌萌哒的报名系统/README.md`
- Commit: `b29ea3d1e772f5ad164da7759358a2808a574f4e`
- URL: https://github.com/LCTF/LCTF2017/blob/b29ea3d1e772f5ad164da7759358a2808a574f4e/src/web/萌萌哒的报名系统/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

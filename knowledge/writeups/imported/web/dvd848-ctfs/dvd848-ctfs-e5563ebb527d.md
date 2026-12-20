# High School Project

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CE7A8108EFE89E6`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/High_School_Project.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/High_School_Project.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

Here's my high school project, an online forum. It's so good that people actually use it. You can join, too. Since I'm the admin, I can also post secret stuff that only I can read. How cool is that!

## Concept

Here's my high school project, an online forum. It's so good that people actually use it. You can join, too. Since I'm the admin, I can also post secret stuff that only I can read. How cool is that!

## Objective

Reproduce the documented solution for High School Project and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python, pwntools, file

## Phases

### exploitation: Solution

Visiting the attached website, we arrive to a forum with many categories and posts. The first category is called "Secrets" and is described as the "Admin's secret place". In the "Secrets" category, there's a topic titled "Flag". However, if we try to view it, we get an error: "Only an admin can view this topic". The forum allows users to sign up by selecting a username / password combination and entering their email. Later, they can sign in with their username and password. Another feature that

```php
$sql = "INSERT INTO
                    users(user_name, user_pass, user_email ,user_date, user_level)
                VALUES('" . mysqli_real_escape_string($conn, $_POST['user_name']) . "',
                       '" . sha1($_POST['user_pass']) . "',
                       '" . mysqli_real_escape_string($conn, $_POST['user_email']) . "',
                        NOW(),
                        0)";

        $result = mysqli_query($conn ,$sql);
        if(!$result)
        {
            //something went wrong, display the error
            echo 'Something went wrong while registering. Please try again later.';
            echo mysqli_error($conn); //debugging purposes, uncomment when needed
        }
        else
        {
            echo 'Successfully registered. You can now sign in and start posting! :-)';
        }
```

**Expected:** root@kali:/media/sf_CTFs/technion/High_School_Project# python3 solve.py
[+] Leaking password field for user 4: Done
[+] Admin password: <REDACTED_SECRET>

### exploitation: Solution (command 2)

Visiting the attached website, we arrive to a forum with many categories and posts. The first category is called "Secrets" and is described as the "Admin's secret place". In the "Secrets" category, there's a topic titled "Flag". However, if we try to view it, we get an error: "Only an admin can view this topic". The forum allows users to sign up by selecting a username / password combination and entering their email. Later, they can sign in with their username and password. Another feature that

```php
//the form has been posted without errors, so save it
//notice the use of mysql_real_escape_string, keep everything safe!
//also notice the sha1 function which hashes the password
$sql = "SELECT
            user_id,
            user_name,
            user_pass,
            user_level
        FROM
            users
        WHERE
            user_name = '" . mysqli_real_escape_string($conn, $_POST['user_name']) . "'
        AND
            user_pass = '" . sha1($_POST['user_pass']) . "'";

$result = mysqli_query($conn, $sql);
if(!$result)
{
    //something went wrong, display the error
    echo 'Something went wrong while signing in. Please try again later.';
    //echo mysql_error(); //debugging purposes, uncomment when needed
}
else
{
    //the query was successfully executed, there are 2 possibilities
    //1. the query returned data, the user can be signed in
    //2. the query returned an empty result set, the credentials were wrong
    if(mysqli_num_rows($result) == 0)
    {
        echo 'You have supplied a wrong user/password combination. Please try again.';
    }
    else
    {
        //we put the user_id, user_name and user_pass values in cookies, so we can use it at various pages
        while($row = mysqli_fetch_assoc($result))
        {
            setcookie('user_id', $row['user_id']);
            setcookie('user_name', $row['user_name']);
            setcookie('user_pass', $row['user_pass']);

            echo 'Welcome, ' . $row['user_name'] . '. Proceed to the forum overview.';
        }
    }
}
```

**Expected:** root@kali:/media/sf_CTFs/technion/High_School_Project# python3 solve.py
[+] Leaking password field for user 4: Done
[+] Admin password: <REDACTED_SECRET>

### exploitation: Solution (command 3)

Visiting the attached website, we arrive to a forum with many categories and posts. The first category is called "Secrets" and is described as the "Admin's secret place". In the "Secrets" category, there's a topic titled "Flag". However, if we try to view it, we get an error: "Only an admin can view this topic". The forum allows users to sign up by selecting a username / password combination and entering their email. Later, they can sign in with their username and password. Another feature that

```php
$user = null;
    if(isset($_COOKIE['user_id'], $_COOKIE['user_name'], $_COOKIE['user_pass']))
    {
    $sql = "SELECT
                user_id,
                user_name,
                user_level
            FROM
                users
            WHERE
                user_id = " . mysqli_real_escape_string($conn, $_COOKIE['user_id']) . "
            AND
                user_name = '" . mysqli_real_escape_string($conn, $_COOKIE['user_name']) . "'
            AND
                user_pass = '" . mysqli_real_escape_string($conn, $_COOKIE['user_pass']) . "'";

    $result = mysqli_query($conn, $sql);
    if($result)
    {
        //we also put the user_id and user_name values in the $user, so we can use it at various pages
        while($row = mysqli_fetch_assoc($result))
        {
            $user = array();
            $user['user_id']    = $row['user_id'];
            $user['user_name']  = $row['user_name'];
            $user['user_level'] = $row['user_level'];
        }
    }
    }

    if($user)
    {
        echo 'Hello ' . $user['user_name'] . '! Not you? Sign out';
    }
    else
    {
        echo 'Sign in or create an account.';
    }
```

**Expected:** root@kali:/media/sf_CTFs/technion/High_School_Project# python3 solve.py
[+] Leaking password field for user 4: Done
[+] Admin password: <REDACTED_SECRET>

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/High_School_Project.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/High_School_Project.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

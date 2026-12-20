# october2

> Imported from `/tmp/opencode/htb_archives/oscp/OSCP Writeups/October 43_55 - Linux/october2.pdf`
> Category: `misc`

## Page 1

If Want More Contact on Telegram @Mackdroid

Vulnerability Exploited: October CMS 1.0.412 - Multiple Vulnerabilities & nfsen priv-
esc.

System Vulnerable: 192.168.x.43

Vulnerability Explanation:

Vulnerability Fix:

Severity: Critical

Exploit-db:

          https://www.exploit-db.com/exploits/41936

          https://www.exploit-db.com/exploits/42305

          Github: https://github.com/patrickfreed/nfsen-exploit



Nmap Results Screenshot:




If Want More Contact on Telegram @Mackdroid

## Page 2

If Want More Contact on Telegram @Mackdroid

Step by step procedure to exploit:

   Step 1.    Looking at nmap result on port 80 http service running.




   Step 2.
       I Used Gobuster and found directory “October”




If Want More Contact on Telegram @Mackdroid

## Page 3

If Want More Contact on Telegram @Mackdroid




 Step 3.
    Inside October directory I found login page in backend directory.




If Want More Contact on Telegram @Mackdroid

## Page 4

If Want More Contact on Telegram @Mackdroid

 Step 4.
    Searched for October exploit on internet and found all vulnerabilities with authentication. So
    I decided to brute force on login page. Found username and password from source code of
    October directory as Fyodor/Picard.




 Step 5.    Successfully logged in with Fyodor:Picard.




 Step 6.
    As per exploit I can upload php file with extension of php5. So I uploaded 4374k webshell.


If Want More Contact on Telegram @Mackdroid

## Page 5

If Want More Contact on Telegram @Mackdroid




 Step 7.
    Got the reverse shell to netcat via b374k web-shell it has feature for that.




If Want More Contact on Telegram @Mackdroid

## Page 6

If Want More Contact on Telegram @Mackdroid




 Step 8.    Local.txt with ifconfig.




 Step 9.
    Found interesting hosted folder nfsen.




If Want More Contact on Telegram @Mackdroid

## Page 7

If Want More Contact on Telegram @Mackdroid




 Step 10.
    Searched for exploit for nfsen and found privilege escalation exploit.

    Exploit-db has local exploit for that but I decided to used remote exploit for that found on
    github: https://github.com/patrickfreed/nfsen-exploit




 Step 11. Executed exploit with required arguments and got the root shell.




If Want More Contact on Telegram @Mackdroid

## Page 8

If Want More Contact on Telegram @Mackdroid




If Want More Contact on Telegram @Mackdroid

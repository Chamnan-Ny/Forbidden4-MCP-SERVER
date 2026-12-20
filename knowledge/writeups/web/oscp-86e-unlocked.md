# 86e unlocked

> Imported from `/tmp/opencode/htb_archives/oscp/OSCP Writeups/86e-unlocked.pdf`
> Category: `misc`

. 86----- cyber_trad3r#4922

Enumerate all ports and you will see http.
Get in the website. Login user is admin and password you can bypass it by sql injection.

https://github.com/mrpostman02/Pic-A-Point
Here you can see how the website is made and you can dump sql databases

Sql injections after admin login:
https://www.exploit-db.com/exploits/47427

# 25point tomcat

> Imported from `/tmp/opencode/htb_archives/oscp/OSCP Writeups/25point-tomcat.pdf`
> Category: `web`

## Page 1

Nmap:




Gobuster:

## Page 2

On endpoint:

http://192.168.35.101/orders/orders

this is strust.

Using exploit script:

https://github.com/LightC0der/Apache-Struts-0Day-Exploit


download and run => got RCE:

## Page 3

Running linpeas.sh => got hashed password




Search online on google => got the password: adminPass1234

Then you can ssh tomcat@192.168.35.101

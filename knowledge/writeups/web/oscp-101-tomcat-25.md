# 101 tomcat 25

> Imported from `/tmp/opencode/htb_archives/oscp/OSCP Writeups/101-tomcat_25.pdf`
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

Then you can ssh tomcat8@192.168.35.101

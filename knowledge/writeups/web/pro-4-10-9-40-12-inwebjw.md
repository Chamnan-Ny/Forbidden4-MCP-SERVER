# 4. 10.9.40.12 (INWEBJW)

> Imported from `/tmp/opencode/htb_archives/pro/CyberNatic/CyberNatic/4._INCEPTION/4. INCEPTION/4. 10.9.40.12 (INWEBJW).pdf`
> Category: `web`

## Page 1

4. 10.9.40.12 (INWEBJW)

10.9.40.12 (INWEBJW)

Get the flag in Admin's Desktop

 Cyb3rN3t1C5{G!tl@bRC3}


Abusing READGMSAPassword permission




   Group Managed Service Accounts are a special type of Active Directory object, where the
   password for that object is mananaged by and automatically changed by Domain Controllers
   on a set interval (check the MSDS-ManagedPasswordInterval attribute).

## Page 2

Since we have the password hash, we can authenticate as svc_gitlab_rn$ computer account onto
INDC with evil-winrm


 proxychains evil-winrm -i 10.9.40.5 -u 'INCEPTION\svc_gitlab_rn$' -H
 '5C118477A2FEB64633A7444ADB3ECCF5'

# os commerce

> Imported from `/tmp/opencode/htb_archives/oscp/OSCP Writeups/XAMPP/os_commerce.pdf`
> Category: `misc`

## Page 1

Run nmap



Nmap found 8811 and 8812 using http protocol.

Sourcecode links were pointing to local in the url. So, we will add it in the /etc/hosts file.




Found running on port 8811




                                                                              Hovering over the image the
version oscommerce-2.3.4




Proof of Concept Code: https://www.exploit-db.com/exploits/44374

## Page 2

Modify exploit with windows shell: https://github.com/Dhayalanb/windows-
phpreverseshell/blob/master/Reverse%20Shell.php

Run exploit




Start listener and receive shell

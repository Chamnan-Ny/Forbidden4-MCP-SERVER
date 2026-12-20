# 106

> Imported from `/tmp/opencode/htb_archives/oscp/OSCP Writeups/106.pdf`
> Category: `misc`

## Page 1

Eidolon .106 writeup




                                                                      ©
  No part of this publication, in whole or in part, may be reproduced, copied, transferred or any other right reserved to its copyright owner,
including photocopying and all other copying, any transfer or transmission using any network or other means of communication, any broadcast
   for distant learning, in any form or by any means such as any information storage, transmission or retrieval system, without prior written
                                                         permission from.




Enumerating:

Nmap scan




                                                                                                                                      1 | Page

## Page 2

We found




           2 | Page

## Page 3

We tried to see the mounting points and it shows that /var/backups is accessible to everyone.




Now we mounted it




The mounted folder contains:


                                                                                     3 | Page

## Page 4

root$6$1212MBGGHgjsjbsjkhdkhhdkhdsjhsdyuHYGJHKxFDgkshxxihskCharlie theres

another hash "frank$6$212mGjhjkskdhkhdshskGGjhs



We look into Spwn.db:




                                                                     4 | Page

## Page 5

We can’t identify the hash of frank: frank$6$212mGjhjkskdhkhdshskGGjhs

 then we added “:” to frank:$6$ the same as the root one and put them in a file to crack with
john




Now cracking the hashes with john


Frank hash is crackable

Password is sn00py




                                                                                     5 | Page

## Page 6

Now connecting with ssh




And we successfully got the frank user




                                         6 | Page

## Page 7

We noticed that the machine is running with freebsd and the kernel version is

12.0




We searched for exploit for that kernel.




                                                                                7 | Page

## Page 8

We found a local privilege escalation exploit



https://www.exploit-db.com/exploits/47081



Download it then upload the exploit to the box

chmod +x exploit.sh

Then execute it




once it finished we will get the root.


                                                 ©

                                                     8 | Page

## Page 9

9 | Page

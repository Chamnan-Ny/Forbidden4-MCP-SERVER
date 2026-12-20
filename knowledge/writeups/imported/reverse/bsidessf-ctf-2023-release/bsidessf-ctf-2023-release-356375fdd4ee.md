# writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7AA58E957F35793F`
> Repository: BSidesSF/ctf-2023-release
> Original path: files/writeup/Files.md
> Source: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/files/writeup/Files.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF 2023 Release
**Difficulty:** 

## Description

Files is a binary exploitation challenge which allows a user to upload and download text files from a database. The upload command contains a format string vulnerability which can be used to leak a memory address of a user controlled buffer. The download command is vulnerable to a buffer overflow vulnerability since the downloaded file is placed into a buffer with a size of 1000 bytes but the maximum size of a file that can be uploaded is 2000 bytes. These two vulnerabilities together allow for remote code execution by first leaking a memory address with the upload command and uploading our payload, then downloading our payload and returning to the leaked memory address which stores our shellcode.

## Concept

Files is a binary exploitation challenge which allows a user to upload and download text files from a database. The upload command contains a format string vulnerability which can be used to leak a memory address of a user controlled buffer. The download command is vulnerable to a buffer overflow vulnerability since the downloaded file is placed into a buffer with a size of 1000 bytes but the maximum size of a file that can be uploaded is 2000 bytes. These two vulnerabilities together allow for remote code execution by first leaking a memory address with the upload command and uploading our payload, then downloading our payload and returning to the leaked memory address which stores our shellcode.

## Objective

Reproduce the documented solution for writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, pwntools, gdb, strings, file, ghidra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
┌─[kali@kali]-[~/Documents/CTF/BSidesSF2023/ctf-2023/challenges/files/distfiles]
└─━ [*]$ ./files
Please enter a valid command 
> help
Unkown command: help
Please enter a valid command 
>

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
┌─[kali@kali]-[~/Documents/CTF/BSidesSF2023/ctf-2023/challenges/files/distfiles]
└─━ [*]$ strings files
/lib64/ld-linux-x86-64.so.2
__gmon_start__
_ITM_deregisterTMCloneTable

...

u+UH
Please enter a valid command 
%10000s
upload
download
exit
Unkown command: 
sqlite.db

...

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
1 undefined8 main(void)
2 
3 {
4   initDB();
5   processCommand();
6   return 0;
7 }
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
1 void processCommand(void)
 2 
 3 {
 4   int iVar1;
 5   char *pcVar2;
 6   long lVar3;
 7   undefined8 *puVar4;
 8   byte bVar5;
 9   undefined8 uStack104136;
10   undefined8 uStack104128;
11   undefined8 auStack104120 [248];
12   undefined8 uStack102136;
13   undefined8 uStack102128;
14   undefined8 auStack102120 [248];
15   undefined8 uStack100136;
16   undefined8 uStack100128;
17   undefined8 uStack100120;
18   undefined8 uStack100112;
19   undefined8 uStack100104;
20   undefined8 uStack100096;
21   undefined8 uStack100088;
22   undefined8 uStack100080;
23   undefined8 uStack100072;
24   undefined8 uStack100064;
25   undefined8 uStack100056;
26   undefined8 uStack100048;
27   undefined4 uStack100040;
28   undefined8 uStack100024;
29   undefined8 uStack100016;
30   undefined auStack100008 [100000];
31   
32   bVar5 = 0;
33   uStack100024 = 0;
34   uStack100016 = 0;
35   memset(auStack100008,0,0x18690);
36   uStack100136 = 0;
37   uStack100128 = 0;
38   uStack100120 = 0;
39   uStack100112 = 0;
40   uStack100104 = 0;
41   uStack100096 = 0;
42   uStack100088 = 0;
43   uStack100080 = 0;
44   uStack100072 = 0;
45   uStack100064 = 0;
46   uStack100056 = 0;
47   uStack100048 = 0;
48   uStack100040 = 0;
49   uStack102136 = 0;
50   uStack102128 = 0;
51   puVar4 = auStack102120;
52   for (lVar3 = 0xf8; lVar3 != 0; lVar3 = lVar3 + -1) {
53     *puVar4 = 0;
54     puVar4 = puVar4 + (ulong)bVar5 * -2 + 1;
55   }
56   uStack104136 = 0;
57   uStack104128 = 0;
58   puVar4 = auStack104120;
59   for (lVar3 = 0xf8; lVar3 != 0; lVar3 = lVar3 + -1) {
60     *puVar4 = 0;
61     puVar4 = puVar4 + (ulong)bVar5 * -2 + 1;
62   }
63   while (iVar1 = strcmp((char *)&uStack100136,"exit"), iVar1 != 0) {
64     puts("Please enter a valid command ");
65     printf("> ");
66     __isoc99_scanf("%10000s",&uStack100024);
67     pcVar2 = strtok((char *)&uStack100024,",");
68     strncpy((char *)&uStack100136,pcVar2,100);
69     pcVar2 = strtok((char *)0x0,",");
70     if (pcVar2 != (char *)0x0) {
71       strncpy((char *)&uStack102136,pcVar2,2000);
72       pcVar2 = strtok((char *)0x0,",");
73       if (pcVar2 != (char *)0x0) {
74         strncpy((char *)&uStack104136,pcVar2,2000);
75       }
76     }
77     iVar1 = strcmp((char *)&uStack100136,"upload");
78     if (iVar1 == 0) {
79       upload(&uStack102136,&uStack104136);
80     }
81     else {
82       iVar1 = strcmp((char *)&uStack100136,"download");
83       if (iVar1 == 0) {
84         download(&uStack102136);
85       }
86       else {
87         printUnknownCommand(&uStack100136);
88       }
89     }
90   }
91   return;
92 }
93
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```c
1 void upload(char *param_1,char *param_2)
 2 
 3 {
 4   size_t sVar1;
 5   undefined8 local_28;
 6   undefined8 local_20;
 7   undefined4 local_14;
 8   char *local_10;
 9   
10   sqlite3_open("sqlite.db",&local_20);
11   printf("Uploading file with the following name: ");
12   printf(param_1);
13   putchar(10);
14   local_10 = "INSERT INTO files (name, data) VALUES (?, ?);";
15   local_14 = sqlite3_prepare_v2(local_20,"INSERT INTO files (name, data) VALUES (?, ?);",0xffffffff,
16                                 &local_28,0);
17   sVar1 = strlen(param_1);
18   local_14 = sqlite3_bind_text(local_28,1,param_1,sVar1 & 0xffffffff,0);
19   sVar1 = strlen(param_2);
20   local_14 = sqlite3_bind_blob(local_28,2,param_2,sVar1 & 0xffffffff,0);
21   local_14 = sqlite3_step(local_28);
22   local_14 = sqlite3_finalize(local_28);
23   sqlite3_close(local_20);
24   return;
25 }
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
┌─[kali@kali]-[~/Documents/CTF/BSidesSF2023/ctf-2023/challenges/files/distfiles]
└─━ [*]$ ./files
Please enter a valid command 
> upload,a%p,b%p
Uploading file with the following name: a0x5635948d30e0
Please enter a valid command 
>

## Source

- Repository: `BSidesSF/ctf-2023-release`
- Path: `files/writeup/Files.md`
- Commit: `d70810417443c014be4496ece97787db2d75e7ee`
- URL: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/files/writeup/Files.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

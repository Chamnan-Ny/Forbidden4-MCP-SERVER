# HITCON CTF 2014: overthere

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EC5661CE44581961`
> Repository: ctfs/write-ups-2014
> Original path: hitcon-ctf-2014/overthere/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/overthere/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hitcon CTF 2014
**Difficulty:** 

## Description

Cool, a shell! Okay, so a lot of things work. However, there are some problems. For example, you can’t directly cat a file: Output redirection doesn’t work the way you’d expect it to: When we type exit we see the following: We can see that at exit the current working directory is passed as arguments to the zip command. Using touch to create a new file that will be used as commandline arguments to exit seems like a viable option. A good thing to do is to leverage the -T/--test and -TT options of the zip command which do the following: With this we see that we can force the zip archive to be tested and even provide the command to test with. The hard part about this attack is that we need to be

## Concept

Cool, a shell! Okay, so a lot of things work. However, there are some problems. For example, you can’t directly cat a file: Output redirection doesn’t work the way you’d expect it to: When we type exit we see the following: We can see that at exit the current working directory is passed as arguments to the zip command. Using touch to create a new file that will be used as commandline arguments to exit seems like a viable option. A good thing to do is to leverage the -T/--test and -TT options of the zip command which do the following: With this we see that we can force the zip archive to be tested and even provide the command to test with. The hard part about this attack is that we need to be

## Objective

Reproduce the documented solution for HITCON CTF 2014: overthere and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, file

## Phases

### analysis: Write-up

Cool, a shell! Okay, so a lot of things work. However, there are some problems. For example, you can’t directly cat a file: Output redirection doesn’t work the way you’d expect it to: When we type exit we see the following: We can see that at exit the current working directory is passed as arguments to the zip command. Using touch to create a new file that will be used as commandline arguments to exit seems like a viable option. A good thing to do is to leverage the -T/--test and -TT options of

```bash
root@kali:~# nc {target_ip} 4994

 **      ** ** **********   ******    *******   ****     **   **     **
/**     /**/**/////**///   **////**  **/////** /**/**   /**  //**   **
/**     /**/**    /**     **    //  **     //**/**//**  /**   //** **
/**********/**    /**    /**       /**      /**/** //** /**    //***
/**//////**/**    /**    /**       /**      /**/**  //**/**     **/**
/**     /**/**    /**    //**    **//**     ** /**   //****    ** //**
/**     /**/**    /**     //******  //*******  /**    //***   **   //**
//      // //     //       //////    ///////   //      ///   //     //
                                                            by oldtrick

Welcome to my shell. Just pwn to own.

$
```

**Expected:** Output redirection doesn’t work the way you’d expect it to: When we type exit we see the following: We can see that at exit the current working directory is passed as arguments to the zip command.

### analysis: Write-up (command 2)

Cool, a shell! Okay, so a lot of things work. However, there are some problems. For example, you can’t directly cat a file: Output redirection doesn’t work the way you’d expect it to: When we type exit we see the following: We can see that at exit the current working directory is passed as arguments to the zip command. Using touch to create a new file that will be used as commandline arguments to exit seems like a viable option. A good thing to do is to leverage the -T/--test and -TT options of

```bash
ls -lha
total 120K
drwxrwxrwx    2 2137755712 overthere 4.0K Aug 18 01:01 .
drwx-wx-wx 1270 root       root      108K Aug 18 01:01 ..
-rw-r--r--    1 2137755712 overthere    0 Aug 18 01:01 atdog_said_it's_easy
-rw-r--r--    1 2137755712 overthere   34 Aug 18 01:01 flag

help
Command:
	echo, exit, touch, cat, ls
id - return user identity
uname - display information about the system
echo - write arguments to the standard output
touch - change file access and modification times
ls - list directory contents
cat - concatenate and print files
exit - backup your files and exit

id
uid=2137755712 gid=1001(overthere)

uname
Linux

uname -a
Linux ctf 3.13.0-30-generic #54-Ubuntu SMP Mon Jun 9 22:45:01 UTC 2014 x86_64 x86_64 x86_64 GNU/Linux
```

**Expected:** Output redirection doesn’t work the way you’d expect it to: When we type exit we see the following: We can see that at exit the current working directory is passed as arguments to the zip command.

### analysis: Write-up (command 3)

Cool, a shell! Okay, so a lot of things work. However, there are some problems. For example, you can’t directly cat a file: Output redirection doesn’t work the way you’d expect it to: When we type exit we see the following: We can see that at exit the current working directory is passed as arguments to the zip command. Using touch to create a new file that will be used as commandline arguments to exit seems like a viable option. A good thing to do is to leverage the -T/--test and -TT options of

```bash
cat flag
Serious? Are you kidding me?!
touch test
cat test
Serious? Are you kidding me?!
```

**Expected:** Output redirection doesn’t work the way you’d expect it to: When we type exit we see the following: We can see that at exit the current working directory is passed as arguments to the zip command.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hitcon-ctf-2014/overthere/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/overthere/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

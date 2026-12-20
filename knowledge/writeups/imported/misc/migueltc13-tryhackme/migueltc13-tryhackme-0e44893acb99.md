# Linux PrivEsc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-32096077BF03FD99`
> Repository: migueltc13/TryHackMe
> Original path: write-ups/level2/Linux PrivEsc/README.md
> Source: https://github.com/migueltc13/TryHackMe/blob/8fb919cacbb383a53c34f8f3dc20c5e82af2760a/write-ups/level2/Linux%20PrivEsc/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The /etc/shadow file contains user password hashes and is usually readable only by the root user. Note that the /etc/shadow file on the VM is world-readable: View the contents of the /etc/shadow file: Each line of the file represents a user. A user's password hash (if they have one) can be found between the first and second colons (:) of each line. Save the root user's hash to a file called hash.txt on your Kali VM and use john the ripper to crack it. You may have to unzip /usr/share/wordlists/rockyou.txt.gz first and run the command using sudo depending on your version of Kali: Switch to the root user, using the cracked password:

## Concept

The /etc/shadow file contains user password hashes and is usually readable only by the root user. Note that the /etc/shadow file on the VM is world-readable: View the contents of the /etc/shadow file: Each line of the file represents a user. A user's password hash (if they have one) can be found between the first and second colons (:) of each line. Save the root user's hash to a file called hash.txt on your Kali VM and use john the ripper to crack it. You may have to unzip /usr/share/wordlists/rockyou.txt.gz first and run the command using sudo depending on your version of Kali: Switch to the root user, using the cracked password:

## Objective

The /etc/shadow file contains user password hashes and is usually readable only by the root user. Note that the /etc/shadow file on the VM is world-readable: View the contents of the /etc/shadow file: Each line of the file represents a user. A user's password hash (if they have one) can be found between the first and second colons (:) of each line. Save the root user's hash to a file called hash.txt on your Kali VM and use john the ripper to crack it. You may have to unzip /usr/share/wordlists/rockyou.txt.gz first and run the command using sudo depending on your version of Kali: Switch to the root user, using the cracked password:

## Prerequisites

- Sudo can be configured to inherit certain environment variables from the user's environment. Check which environment variables are inherited (look for the env_keep options): LD_PRELOAD and LD_LIBRARY_PATH are both inherited from the user's environment. LD_PRELOAD loads a shared object before any others when a program is run. LD_LIBRARY_PATH provides a list of directories where shared libraries are

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Connect to the vulnerable machine
- 2. Service Exploits
- 2. Service Exploits (command 2)
- 2. Service Exploits (command 3)

## Tools

wget, netcat, strings, file, john, openssl, strace

## Phases

### analysis: 1. Connect to the vulnerable machine

Connect to the machine using the credentials provided in the challenge description.

```bash
export IP={target_ip} # Change this to the IP of the vulnerable machine
ssh -oHostKeyAlgorithms=+ssh-rsa user@$IP
```

### exploitation: 2. Service Exploits

The MySQL service is running as root and the "root" user for the service does not have a password assigned. We can use a popular exploit that takes advantage of User Defined Functions (UDFs) to run system commands as root via the MySQL service. Change into the /home/user/tools/mysql-udf directory: Compile the raptor_udf2.c exploit code using the following commands: Connect to the MySQL service as the root user with a blank password: <REDACTED_SECRET> the following commands on the MySQL shell to create a U

```bash
cd /home/user/tools/mysql-udf
```

### exploitation: 2. Service Exploits (command 2)

The MySQL service is running as root and the "root" user for the service does not have a password assigned. We can use a popular exploit that takes advantage of User Defined Functions (UDFs) to run system commands as root via the MySQL service. Change into the /home/user/tools/mysql-udf directory: Compile the raptor_udf2.c exploit code using the following commands: Connect to the MySQL service as the root user with a blank password: <REDACTED_SECRET> the following commands on the MySQL shell to create a U

```bash
gcc -g -c raptor_udf2.c -fPIC
gcc -g -shared -Wl,-soname,raptor_udf2.so -o raptor_udf2.so raptor_udf2.o -lc
```

### exploitation: 2. Service Exploits (command 3)

The MySQL service is running as root and the "root" user for the service does not have a password assigned. We can use a popular exploit that takes advantage of User Defined Functions (UDFs) to run system commands as root via the MySQL service. Change into the /home/user/tools/mysql-udf directory: Compile the raptor_udf2.c exploit code using the following commands: Connect to the MySQL service as the root user with a blank password: <REDACTED_SECRET> the following commands on the MySQL shell to create a U

```bash
mysql -u root
```

### analysis: 3. Weak File Permissions - Readable /etc/shadow

The /etc/shadow file contains user password hashes and is usually readable only by the root user. Note that the /etc/shadow file on the VM is world-readable: View the contents of the /etc/shadow file: Each line of the file represents a user. A user's password hash (if they have one) can be found between the first and second colons (:) of each line. Save the root user's hash to a file called hash.txt on your Kali VM and use john the ripper to crack it. You may have to unzip /usr/share/wordlists/r

```bash
ls -l /etc/shadow
```

### analysis: 3. Weak File Permissions - Readable /etc/shadow (command 2)

The /etc/shadow file contains user password hashes and is usually readable only by the root user. Note that the /etc/shadow file on the VM is world-readable: View the contents of the /etc/shadow file: Each line of the file represents a user. A user's password hash (if they have one) can be found between the first and second colons (:) of each line. Save the root user's hash to a file called hash.txt on your Kali VM and use john the ripper to crack it. You may have to unzip /usr/share/wordlists/r

```bash
cat /etc/shadow
```

### analysis: 3. Weak File Permissions - Readable /etc/shadow (command 3)

The /etc/shadow file contains user password hashes and is usually readable only by the root user. Note that the /etc/shadow file on the VM is world-readable: View the contents of the /etc/shadow file: Each line of the file represents a user. A user's password hash (if they have one) can be found between the first and second colons (:) of each line. Save the root user's hash to a file called hash.txt on your Kali VM and use john the ripper to crack it. You may have to unzip /usr/share/wordlists/r

```bash
john --wordlist=/usr/share/wordlists/rockyou.txt hash.txt
```

### analysis: 4. Weak File Permissions - Writable /etc/shadow

The /etc/shadow file contains user password hashes and is usually readable only by the root user. Note that the /etc/shadow file on the VM is world-writable: Generate a new password hash with a password of your choice: Edit the /etc/shadow file and replace the original root user's password hash with the one you just generated. Switch to the root user, using the new password:

```bash
ls -l /etc/shadow
```

### analysis: 4. Weak File Permissions - Writable /etc/shadow (command 2)

The /etc/shadow file contains user password hashes and is usually readable only by the root user. Note that the /etc/shadow file on the VM is world-writable: Generate a new password hash with a password of your choice: Edit the /etc/shadow file and replace the original root user's password hash with the one you just generated. Switch to the root user, using the new password:

```bash
mkpasswd -m sha-512 newpasswordhere
```

### analysis: 4. Weak File Permissions - Writable /etc/shadow (command 3)

The /etc/shadow file contains user password hashes and is usually readable only by the root user. Note that the /etc/shadow file on the VM is world-writable: Generate a new password hash with a password of your choice: Edit the /etc/shadow file and replace the original root user's password hash with the one you just generated. Switch to the root user, using the new password:

```bash
su root
```

### analysis: 5. Weak File Permissions - Writable /etc/passwd

The /etc/passwd file contains information about user accounts. It is world-readable, but usually only writable by the root user. Historically, the /etc/passwd file contained user password hashes, and some versions of Linux will still allow password hashes to be stored there. Note that the /etc/passwd file is world-writable: Generate a new password hash with a password of your choice: Edit the /etc/passwd file and place the generated password hash between the first and second colon (:) of the roo

```bash
ls -l /etc/passwd
```

### analysis: 5. Weak File Permissions - Writable /etc/passwd (command 2)

The /etc/passwd file contains information about user accounts. It is world-readable, but usually only writable by the root user. Historically, the /etc/passwd file contained user password hashes, and some versions of Linux will still allow password hashes to be stored there. Note that the /etc/passwd file is world-writable: Generate a new password hash with a password of your choice: Edit the /etc/passwd file and place the generated password hash between the first and second colon (:) of the roo

```bash
openssl passwd newpasswordhere
```

## Source

- Repository: `migueltc13/TryHackMe`
- Path: `write-ups/level2/Linux PrivEsc/README.md`
- Commit: `8fb919cacbb383a53c34f8f3dc20c5e82af2760a`
- URL: https://github.com/migueltc13/TryHackMe/blob/8fb919cacbb383a53c34f8f3dc20c5e82af2760a/write-ups/level2/Linux%20PrivEsc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

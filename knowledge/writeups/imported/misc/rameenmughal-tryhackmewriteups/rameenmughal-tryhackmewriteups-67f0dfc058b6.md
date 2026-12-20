# Bash Scripting

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-428C5C95D5AEA95F`
> Repository: RameenMughal/TryHackMeWriteups
> Original path: Scripting/Bash Scripting.md
> Source: https://github.com/RameenMughal/TryHackMeWriteups/blob/3b3c5f288d76cc331ff7270f1f010863868a9580/Scripting/Bash%20Scripting.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

Bash is a scripting language that runs within the terminal on most Linux distros, as well as MacOS. Shell scripts are a sequence of bash commands within a file, combined together to achieve more complex tasks than simple one-liner and are especially useful when it comes to automating sysadmin tasks such as backups. Bash Scripting Cheatsheet

## Concept

Bash is a scripting language that runs within the terminal on most Linux distros, as well as MacOS. Shell scripts are a sequence of bash commands within a file, combined together to achieve more complex tasks than simple one-liner and are especially useful when it comes to automating sysadmin tasks such as backups. Bash Scripting Cheatsheet

## Objective

Reproduce the documented solution for Bash Scripting and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Variables
- Variables (command 2)
- Parameters
- Parameters (command 2)

## Tools

python, file

## Phases

### analysis: Variables

name="Jammy" Where we give the value of Jammy and assign it to the variable name. Please note that for variables to work you cannot leave a space between the variable name, the ”=” and the value. They cannot have spaces in. We have to add a $ onto front of our variable name in order to use it. echo $name Debugging is a very important part of programming so we should get used to problem solving and fixing errors as early as possible. And bash has a few built in features that make our life simple.

```bash
echo "hi"
set -x
# This section of code will be checked for debugging
set +x
```

**Expected:** output a - on that line this makes it easy to spot where you have gone wrong so you can fix them.

### analysis: Variables (command 2)

name="Jammy" Where we give the value of Jammy and assign it to the variable name. Please note that for variables to work you cannot leave a space between the variable name, the ”=” and the value. They cannot have spaces in. We have to add a $ onto front of our variable name in order to use it. echo $name Debugging is a very important part of programming so we should get used to problem solving and fixing errors as early as possible. And bash has a few built in features that make our life simple.

Documented artifact:
name=Jammy
age=21
echo "$name is $age years old"

**Expected:** output a - on that line this makes it easy to spot where you have gone wrong so you can fix them.

### analysis: Parameters

We will firstly look at parameters specified using the command line when running the file. These come in many forms but often have the "$" prefix because a parameter is still a variable. We now run our script with ./example.sh Alex And sure enough we get returned with “Alex” So what if we wanted the 2nd argument? Well the process is very simple and we simply add a $2 instead of name=$1 Then run with ./example.sh Alex Tony It would return Tony What if we didn't want to supply them like this howev

Documented artifact:
name=$1
echo $name

**Expected:** returned with “Alex” So what if we wanted the 2nd argument? Well the process is very simple and we simply add a $2 instead of name=$1 Then run with .

### analysis: Parameters (command 2)

We will firstly look at parameters specified using the command line when running the file. These come in many forms but often have the "$" prefix because a parameter is still a variable. We now run our script with ./example.sh Alex And sure enough we get returned with “Alex” So what if we wanted the 2nd argument? Well the process is very simple and we simply add a $2 instead of name=$1 Then run with ./example.sh Alex Tony It would return Tony What if we didn't want to supply them like this howev

```bash
echo Enter your name
read name
echo "Your name is $name"
```

**Expected:** returned with “Alex” So what if we wanted the 2nd argument? Well the process is very simple and we simply add a $2 instead of name=$1 Then run with .

### analysis: Conditionals

When we talk about conditionals it means that a certain piece of code relies on a condition being met, this is often determined with relational operators, such as equal to, greater than, and less than. If statements always use a pair of brackets and in the case of the [] we need to leave a space on both sides of the text(the bash syntax). We also always need to end the if statement with fi The -eq is one way of doing this, you could also use “=” Description of some operators: eq: Checks if the v

Documented artifact:
#!/bin/bash
count=10
if [ $count -eq 10 ]
then
        echo "true"
else
        echo "false"
fi

### analysis: Conditionals (command 2)

When we talk about conditionals it means that a certain piece of code relies on a condition being met, this is often determined with relational operators, such as equal to, greater than, and less than. If statements always use a pair of brackets and in the case of the [] we need to leave a space on both sides of the text(the bash syntax). We also always need to end the if statement with fi The -eq is one way of doing this, you could also use “=” Description of some operators: eq: Checks if the v

Documented artifact:
#!/bin/bash
filename=$1
if [ -f "$filename" ] && [ -w "$filename" ]
then
        echo "hello" > $filename
else
        touch "$filename"
        echo "hello" > $filename
fi

## Source

- Repository: `RameenMughal/TryHackMeWriteups`
- Path: `Scripting/Bash Scripting.md`
- Commit: `3b3c5f288d76cc331ff7270f1f010863868a9580`
- URL: https://github.com/RameenMughal/TryHackMeWriteups/blob/3b3c5f288d76cc331ff7270f1f010863868a9580/Scripting/Bash%20Scripting.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

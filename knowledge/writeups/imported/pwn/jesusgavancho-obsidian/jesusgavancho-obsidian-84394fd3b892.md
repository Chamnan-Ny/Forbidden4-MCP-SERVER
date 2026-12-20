# Buckeye CTF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5E4CF5A707B16998`
> Repository: jesusgavancho/obsidian
> Original path: writeups/2021/buckeye/README.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/writeups/2021/buckeye/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Unknown
**Difficulty:** 

## Description

We are given two files in this challenge: BASIC.8xp and ti84plus.rom. The first file is apparently a program that can be run on a TI calculator while the second file is the ROM for the calculator itself. We don't need to analyze the second file. We first install this tool to decompile the .8xp files: Then, with this command, we decompile the program: Looking at the program, I've extracted some key lines: It can be seen that it is a simple mapping between an array of indices and a string. We can now write a simple Python program to get the target string. Flag: <REDACTED_FLAG>

## Concept

We are given two files in this challenge: BASIC.8xp and ti84plus.rom. The first file is apparently a program that can be run on a TI calculator while the second file is the ROM for the calculator itself. We don't need to analyze the second file. We first install this tool to decompile the .8xp files: Then, with this command, we decompile the program: Looking at the program, I've extracted some key lines: It can be seen that it is a simple mapping between an array of indices and a string. We can now write a simple Python program to get the target string. Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Buckeye CTF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- BASIC
- BASIC (command 2)
- Buttons
- Buttons (command 2)

## Tools

python, file

## Phases

### analysis: BASIC

We are given two files in this challenge: BASIC.8xp and ti84plus.rom. The first file is apparently a program that can be run on a TI calculator while the second file is the ROM for the calculator itself. We don't need to analyze the second file. We first install this tool to decompile the .8xp files: Then, with this command, we decompile the program: Looking at the program, I've extracted some key lines: It can be seen that it is a simple mapping between an array of indices and a string. We can

```bash
pip3 install basically-ti-basic
```

**Expected:** Get ready to go back to high school cause we're breaking out those graphing
calculators! The ROM file is just to help run the challenge, you shouldn't
have to reverse any of it. P.S. Remember that flags are case sensitive!
...
$ basically-ti-basic -d -i BASIC.8xp -o BASIC.txt
...
"<REDACTED_FLAG>O3G59UB–ZAWV8S2YI1CD"→Str2
{26,25,38,10,6,35,6,12,13,2,14,17,27,38,18,29,23,23,27,30,2,33,27,26,11,16,37,7,22,19}→l4

-snip-

For I,1,30,1)
If sub(Str7,I,1)!=sub(Str2,l4(I),1)

### analysis: BASIC (command 2)

We are given two files in this challenge: BASIC.8xp and ti84plus.rom. The first file is apparently a program that can be run on a TI calculator while the second file is the ROM for the calculator itself. We don't need to analyze the second file. We first install this tool to decompile the .8xp files: Then, with this command, we decompile the program: Looking at the program, I've extracted some key lines: It can be seen that it is a simple mapping between an array of indices and a string. We can

Documented artifact:
Str2 = "<REDACTED_FLAG>O3G59UB–ZAWV8S2YI1CD"
l4 = [26, 25, 38, 10, 6, 35, 6, 12, 13, 2, 14, 17, 27, 38, 18, 29, 23, 23,
        27, 30, 2, 33, 27, 26, 11, 16, 37, 7, 22, 19]

ans = ""
for i in range(30):
    ans += Str2[l4[i]-1]

print(ans)

**Expected:** Get ready to go back to high school cause we're breaking out those graphing
calculators! The ROM file is just to help run the challenge, you shouldn't
have to reverse any of it. P.S. Remember that flags are case sensitive!
...
$ basically-ti-basic -d -i BASIC.8xp -o BASIC.txt
...
"<REDACTED_FLAG>O3G59UB–ZAWV8S2YI1CD"→Str2
{26,25,38,10,6,35,6,12,13,2,14,17,27,38,18,29,23,23,27,30,2,33,27,26,11,16,37,7,22,19}→l4

-snip-

For I,1,30,1)
If sub(Str7,I,1)!=sub(Str2,l4(I),1)

### analysis: Buttons

In this challenge we are given a .jar file. We can run the file using the following command: When we run the file, we see a GUI program with lots of buttons on the screen. Apparently, we need to click the buttons in a particular order to get the flag. We can see the underlying logic by using any Java decompiler. Going through the code, it was observed that the order in which we click the buttons is used to decrypt the flag. The correct order is stored in a two dimensional array which resembles t

```bash
java -jar Buttons.jar
```

**Expected:** $ javac Buttons.java
$ java Buttons

### analysis: Buttons (command 2)

In this challenge we are given a .jar file. We can run the file using the following command: When we run the file, we see a GUI program with lots of buttons on the screen. Apparently, we need to click the buttons in a particular order to get the flag. We can see the underlying logic by using any Java decompiler. Going through the code, it was observed that the order in which we click the buttons is used to decrypt the flag. The correct order is stored in a two dimensional array which resembles t

Documented artifact:
this.buttons[b][b1] = new JButton(Integer.toString(this.grid[b][b1]));

**Expected:** $ javac Buttons.java
$ java Buttons

### analysis: Headless Horseman

This is an interesting challenge in which we are given split up binaries in various architectures. The first file is easy to reverse to get the number which answers the question. After we reverse it, we see that the program requires us to input 0xFACEDEAD and when we enter that, we get a bunch of new files dumped on us ending with the suffix _head. On inspecting the files, it seemed that we needed to concatenating files in the body bag with the files in the head bag. I wrote a Python file to sti

Documented artifact:
heads = ["dessicated", "fetid", "moldy", "putrid", "shrunken", "swollen"]
bodies = ["bloated", "decomposing", "rotting"]

for head in heads:
    for body in bodies:
        infile_paths = [head + '_head', body + '_body']
        outfile_path = head + '_' + body

        with open(outfile_path, 'wb') as outfile:
            for infile_path in infile_paths:
                with open(infile_path, 'rb') as infile:
                    outfile.write(infile.read())

**Expected:** What should Katrina use as the decryption key? Sleepy Hollow

### analysis: Headless Horseman (command 2)

This is an interesting challenge in which we are given split up binaries in various architectures. The first file is easy to reverse to get the number which answers the question. After we reverse it, we see that the program requires us to input 0xFACEDEAD and when we enter that, we get a bunch of new files dumped on us ending with the suffix _head. On inspecting the files, it seemed that we needed to concatenating files in the body bag with the files in the head bag. I wrote a Python file to sti

```bash
file *
```

**Expected:** What should Katrina use as the decryption key? Sleepy Hollow

### analysis: Staff

I wasn't able to solve this challenge during the CTF, but it was an interesting solution so I am mentioning it here. In the challenge, we didn't exploit any overflow. We simply had two functions that had two local variables. If we call the find_course function first, it fills up both the variables. Then if we call find_instructor the offset of course matches the offset of instructor in the previously called function. This variable is printed in the end. Looking at the given text file, we need to

Documented artifact:
static void find_instructor(struct Course *courses, int course_count) {
    char instructor[0x20];
    char course[0x20];
    -snip-
}

static void find_course(struct Course *courses, int course_count) {
    char course[0x20];
    char instructor[0x20];
    -snip-
}

### analysis: ret4win

I was not able to solve this challenge during the CTF. But I found this challenge interesting so I am going to write it up here. The challenge code looks like this: So we can go to the win function. However we also need to satisfy all those arguments. I first thought we could do this by finding ROP gadgets that move stuff into the registers corresponding to those arguments. But I couldn't find enough of those gadgets to solve it that way. That was when I gave up. After the CTF ended, I looked at

Documented artifact:
void win(int arg0, int arg1, int arg2, int arg3, int arg4, int arg5) {
    char* cmd = "cat flag.txt";
    if (arg0 == 0xdeadbeef && arg1 == 0xcafebabe && arg2 == 0xbeeeeeef &&
        arg3 == 0x13333337 && arg4 == 0x12345678 && arg5 == 0xabcdefed) {
        system(cmd);
    }
}

void vuln() {
    char buf[32];
    puts("Please leave a message at the tone: **beep**");
    read(0, buf, 32 + 8 + 16);
    close(0);
}

int main() {
    vuln();
    return 0;
}

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `writeups/2021/buckeye/README.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/writeups/2021/buckeye/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

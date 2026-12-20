# heap 0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EDF432A8C14DAD04`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/Binary_Exploitation/heap_0.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Binary_Exploitation/heap_0.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/438

## Concept

Challenge link: https://learn.cylabacademy.org/library/438

## Objective

Reproduce the documented solution for heap 0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyse the C file
- Analyse the C file (command 2)
- Run the binary locally

## Tools

netcat, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/438

**Expected:** Level: Easy
Points: 50
Tags: picoCTF 2024, Binary Exploitation, browser_webshell_solvable, heap
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: ABRXS, PR1OR1TYQ

Description:
Are overflows just a stack concern?

Download the binary here.
Download the source here.

Connect with the challenge instance here:
nc tethys.picoctf.net 59346
 
Hints:
1. What part of the heap do you have control over and how far is it from the safe_var?

### analysis: Analyse the C file

We start by analysing the rather long C source code. First the main function. Main basically does the following: Initialize the heap by calling the init function Print the contents of the heap with the print_heap function Print the menu with the print_menu function Read the menu choice, basically 1-4, and do different things based on the choice The check_win function (menu choice 4) will print the flag for us if we have managed to change the contents of the safe_var variable Let's skip the rest

```c
int main(void) {

    // Setup
    init();
    print_heap();

    int choice;

    while (1) {
        print_menu();
        int rval = scanf("%d", &choice);
        if (rval == EOF){
            exit(0);
        }
        if (rval != 1) {
            //printf("Invalid input. Please enter a valid choice.\n");
            //fflush(stdout);
            // Clear input buffer
            //while (getchar() != '\n');
            //continue;
            exit(0);
        }

        switch (choice) {
        case 1:
            // print heap
            print_heap();
            break;
        case 2:
            write_buffer();
            break;
        case 3:
            // print safe_var
            printf("\n\nTake a look at my variable: safe_var = %s\n\n",
                   safe_var);
            fflush(stdout);
            break;
        case 4:
            // Check for win condition
            check_win();
            break;
        case 5:
            // exit
            return 0;
        default:
            printf("Invalid choice\n");
            fflush(stdout);
        }
    }
}
```

### analysis: Analyse the C file (command 2)

We start by analysing the rather long C source code. First the main function. Main basically does the following: Initialize the heap by calling the init function Print the contents of the heap with the print_heap function Print the menu with the print_menu function Read the menu choice, basically 1-4, and do different things based on the choice The check_win function (menu choice 4) will print the flag for us if we have managed to change the contents of the safe_var variable Let's skip the rest

```c
void check_win() {
    if (strcmp(safe_var, "bico") != 0) {
        printf("\nYOU WIN\n");

        // Print flag
        char buf[FLAGSIZE_MAX];
        FILE *fd = fopen("flag.txt", "r");
        fgets(buf, FLAGSIZE_MAX, fd);
        printf("%s\n", buf);
        fflush(stdout);

        exit(0);
    } else {
        printf("Looks like everything is still secure!\n");
        printf("\nNo flage for you :(\n");
        fflush(stdout);
    }
}
```

### analysis: Run the binary locally

Next, we run the binary The difference between the memory positions is 32 bytes. Let's write say 40 bytes of data and see if we can overwrite safe_var. Success, we managed to overwrite safe_var. The segmentation fault error is due to the fact that no flag.txt file exists in the directory. The cause is the unbounded use of scanf (scanf("%s", input_data);) in the write_buffer function.

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Binary_Exploitation/heap_0]
└─$ ./chall    

Welcome to heap0!
I put my data on the heap so it should be safe from any tampering.
Since my data isn't on the stack I'll even let you write whatever info you want to the heap, I already took care of using malloc for you.

Heap State:
+-------------+----------------+
[*] Address   ->   Heap Data   
+-------------+----------------+
[*]   0x556e508826b0  ->   pico
+-------------+----------------+
[*]   0x556e508826d0  ->   bico
+-------------+----------------+

1. Print Heap:          (print the current state of the heap)
2. Write to buffer:     (write to your own personal block of data on the heap)
3. Print safe_var:      (I'll even let you look at my variable on the heap, I'm confident it can't be modified)
4. Print Flag:          (Try to print the flag, good luck)
5. Exit

Enter your choice:
...
Enter your choice: 2
Data for buffer: aaaaaaaaaabbbbbbbbbbccccccccccdddddddddd

1. Print Heap:          (print the current state of the heap)
2. Write to buffer:     (write to your own personal block of data on the heap)
3. Print safe_var:      (I'll even let you look at my variable on the heap, I'm c

### flag_recovery: Get the flag

Finally, we connect to the site vith netcat and follow the same procedure For additional information, please see the references below.

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Binary_Exploitation/heap_0]
└─$ nc tethys.picoctf.net 59346

Welcome to heap0!
I put my data on the heap so it should be safe from any tampering.
Since my data isn't on the stack I'll even let you write whatever info you want to the heap, I already took care of using malloc for you.

Heap State:
+-------------+----------------+
[*] Address   ->   Heap Data   
+-------------+----------------+
[*]   0x5c1bede962b0  ->   pico
+-------------+----------------+
[*]   0x5c1bede962d0  ->   bico
+-------------+----------------+

1. Print Heap:          (print the current state of the heap)
2. Write to buffer:     (write to your own personal block of data on the heap)
3. Print safe_var:      (I'll even let you look at my variable on the heap, I'm confident it can't be modified)
4. Print Flag:          (Try to print the flag, good luck)
5. Exit

Enter your choice: 2
Data for buffer: aaaaaaaaaabbbbbbbbbbccccccccccdddddddddd

1. Print Heap:          (prin

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/439

**Expected:** Level: Easy
Points: 100
Tags: picoCTF 2024, Binary Exploitation, browser_webshell_solvable, heap
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: ABRXS, PR1OR1TYQ

Description:
Can you control your overflow?

Download the binary here.
Download the source here.

Connect with the challenge instance here:
nc tethys.picoctf.net 51438
 
Hints:
1. How can you tell where safe_var starts?

### analysis: Analyse the C file

We start by analysing the rather long C source code. First the main function. Main basically does the following: Initialize the heap by calling the init function Print the contents of the heap with the print_heap function Print the menu with the print_menu function Read the menu choice, basically 1-4, and do different things based on the choice The check_win function (menu choice 4) will print the flag for us if we have managed to change the contents of the safe_var variable to pico Let's skip t

```c
int main(void) {

    // Setup
    init();
    print_heap();

    int choice;

    while (1) {
        print_menu();
        if (scanf("%d", &choice) != 1) exit(0);

        switch (choice) {
        case 1:
            // print heap
            print_heap();
            break;
        case 2:
            write_buffer();
            break;
        case 3:
            // print safe_var
            printf("\n\nTake a look at my variable: safe_var = %s\n\n",
                   safe_var);
            fflush(stdout);
            break;
        case 4:
            // Check for win condition
            check_win();
            break;
        case 5:
            // exit
            return 0;
        default:
            printf("Invalid choice\n");
            fflush(stdout);
        }
    }
}
```

### analysis: Analyse the C file (command 2)

We start by analysing the rather long C source code. First the main function. Main basically does the following: Initialize the heap by calling the init function Print the contents of the heap with the print_heap function Print the menu with the print_menu function Read the menu choice, basically 1-4, and do different things based on the choice The check_win function (menu choice 4) will print the flag for us if we have managed to change the contents of the safe_var variable to pico Let's skip t

```c
void check_win() {
    if (!strcmp(safe_var, "pico")) {
        printf("\nYOU WIN\n");

        // Print flag
        char buf[FLAGSIZE_MAX];
        FILE *fd = fopen("flag.txt", "r");
        fgets(buf, FLAGSIZE_MAX, fd);
        printf("%s\n", buf);
        fflush(stdout);

        exit(0);
    } else {
        printf("Looks like everything is still secure!\n");
        printf("\nNo flage for you :(\n");
        fflush(stdout);
    }
}
```

### analysis: Run the binary locally

Next, we run the binary The difference between the memory positions is 32 bytes. Let's write say 32 bytes of junk data followed by pico Success, we managed to overwrite safe_var with the correct value. The segmentation fault error is due to the fact that no flag.txt file exists in the directory. The cause is the unbounded use of scanf (scanf("%s", input_data);) in the write_buffer function.

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Binary_Exploitation/heap_1]
└─$ ./chall

Welcome to heap1!
I put my data on the heap so it should be safe from any tampering.
Since my data isn't on the stack I'll even let you write whatever info you want to the heap, I already took care of using malloc for you.

Heap State:
+-------------+----------------+
[*] Address   ->   Heap Data   
+-------------+----------------+
[*]   0x5623223f06b0  ->   pico
+-------------+----------------+
[*]   0x5623223f06d0  ->   bico
+-------------+----------------+

1. Print Heap:          (print the current state of the heap)
2. Write to buffer:     (write to your own personal block of data on the heap)
3. Print safe_var:      (I'll even let you look at my variable on the heap, I'm confident it can't be modified)
4. Print Flag:          (Try to print the flag, good luck)
5. Exit

Enter your choice:
...
Enter your choice: 2
Data for buffer: AAAAAAAAAABBBBBBBBBBCCCCCCCCCCDDpico

1. Print Heap:          (print the current state of the heap)
2. Write to buffer:     (write to your own personal block of data on the heap)
3. Print safe_var:      (I'll even let you look at my variable on the heap, I'm confident

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/Binary_Exploitation/heap_0.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Binary_Exploitation/heap_0.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Binary_Exploitation/heap_1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

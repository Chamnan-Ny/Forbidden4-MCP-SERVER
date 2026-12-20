# PyGulag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96DEB28B9BB6F962`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Misc/pygulag/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Misc/pygulag/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

You've escaped from jail. But you're not the smartest guy out there, and got caught again. This time, you were sent to the gulag. Good luck escaping that one... If you're stuck, look in the past, it might hold some ideas. NB: The pyjail is running on python3 Deploy on deploy.heroctf.fr Format : <REDACTED_FLAG> Author : Log_s

## Concept

You've escaped from jail. But you're not the smartest guy out there, and got caught again. This time, you were sent to the gulag. Good luck escaping that one... If you're stuck, look in the past, it might hold some ideas. NB: The pyjail is running on python3 Deploy on deploy.heroctf.fr Format : <REDACTED_FLAG> Author : Log_s

## Objective

Reproduce the documented solution for PyGulag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Finding the flag function
- Finding the flag function** (command 2)
- Finding the flag function** (command 3)
- Decompiler

## Tools

python, file

## Phases

### flag_recovery: **Finding the flag function**

After some experimentations, we determine that we can use print, and that's about it. There is no indications on how the jail is structured. A fairly solid guess is that there is a main function. This didn't trigger any error. Let's now see what this function calls upon. KeyboardInterrupt and print are classic python functions. jail however, is not. Let's repeat this step to see what it calls upon. Once more, pretty standard functions, except for the one called ImTheFlagFunction9876543210. If we

```python
>> print(main.__code__)
```

### flag_recovery: **Finding the flag function** (command 2)

After some experimentations, we determine that we can use print, and that's about it. There is no indications on how the jail is structured. A fairly solid guess is that there is a main function. This didn't trigger any error. Let's now see what this function calls upon. KeyboardInterrupt and print are classic python functions. jail however, is not. Let's repeat this step to see what it calls upon. Once more, pretty standard functions, except for the one called ImTheFlagFunction9876543210. If we

```python
>> print(main.__code__.co_names)
('jail', 'KeyboardInterrupt', 'print')
```

### flag_recovery: **Finding the flag function** (command 3)

After some experimentations, we determine that we can use print, and that's about it. There is no indications on how the jail is structured. A fairly solid guess is that there is a main function. This didn't trigger any error. Let's now see what this function calls upon. KeyboardInterrupt and print are classic python functions. jail however, is not. Let's repeat this step to see what it calls upon. Once more, pretty standard functions, except for the one called ImTheFlagFunction9876543210. If we

```python
>> print(jail.__code__.co_names)
('input', 'print', 'ord', 'exec', 'ImTheFlagFunction9876543210', 'main', 'jail')
```

### analysis: **Decompiler**

After some tests and by reading some documentation, you can build a basic decompiler. Here is one example. I'm going to go over each part to reconstruct the function from scratch, but here is the complete output : assembly.txt

```python
import dis

code = b'd\x01}\x01d\x02d\x00d\x00d\x03\x85\x03\x19\x00}\x02d\x04}\x03d\x05}\x04d\x06D\x00]\x0e}\x05|\x03t\x00|\x05|\x04A\x00\x83\x017\x00}\x03|\x04d\x077\x00}\x04q\x0f|\x00d\x07\x19\x00}\x00t\x00t\x01|\x00\x83\x01t\x01|\x00\x83\x01\x1a\x00d\x08\x14\x00\x83\x01}\x06d\t}\x07|\x01|\x02\x17\x00|\x03\x17\x00|\x06\x17\x00|\x07\x17\x00}\x08d\nS\x00'
consts = [None, 'Hero{4', '33e8e40da5bec09', -1, '', 12, b'?;9ms!w$ -.. ++', 1, 48, '}', '<REDACTED_FLAG>']
varnames = ['key', 'p1', 'p2', 'p3', 'x', 'c', 'p4', 'p5', 'flag']
names = ['chr', 'ord']

def dissect(code, consts, varnames, names):

    state = "opcode"
    
    for index, op in enumerate(code):
        op = op

        if state == "opcode":
            print()
            end = "\n"
            if op > dis.HAVE_ARGUMENT:
                state = "arg1"
                end = "\n\t "
            print(f"{index}.\t[{hex(op)}]{dis.opname[op]}", end=end)

        elif state == "arg1":
            arg = None
            
            if last.startswith("STORE"):
                if last.endswith("FAST"):
                    arg = "Saving in "+varnames[op]

            elif last.startswith("LOAD"):
                if last.endswith("FAST"):
                    arg = "Loading from "+varnames[op]
                elif last.endswith("CONST"):
                    arg = consts[op]
                elif last.endswith("METHOD") or last.endswith("GLOBAL"):
                    arg = names[op]
            print(f"[{hex(op)}]{arg}")
            state = "opcode"

        last = dis.opname[op]

dissect(code, consts, varnames, names)
```

**Expected:** output : assembly.

### analysis: **Part 1**

Let's start with the end. The last instructions are these ones: The function is loading five variables, p1 to p5, adding them together, and storing the result in the flag variable. So we can deduce that each px variable is one part. Here, we are simply loading the constant "Hero{4", and storing it in p1.

**Expected:** 96.	[0x7c]LOAD_FAST
	 [0x1]Loading from p1

98.	[0x7c]LOAD_FAST
	 [0x2]Loading from p2

100.	[0x17]BINARY_ADD

101.	[0x0]

102.	[0x7c]LOAD_FAST
		 [0x3]Loading from p3

104.	[0x17]BINARY_ADD

105.	[0x0]

106.	[0x7c]LOAD_FAST
		 [0x6]Loading from p4

108.	[0x17]BINARY_ADD

109.	[0x0]

110.	[0x7c]LOAD_FAST
		 [0x7]Loading from p5

112.	[0x17]BINARY_ADD

113.	[0x0]

114.	[0x7d]STORE_FAST
		 [0x8]Saving in flag
...
0.		[0x64]LOAD_CONST
		 [0x1]Hero{4

2.		[0x7d]STORE_FAST
		 [0x1]Saving in p1

### analysis: **Part 2**

To understand this part better, I'm going to model what the stack looks like after instruction 10. The documentation tells us the following about the BUILD_SLICE instruction: Note that TOS means Top Of Stack. So after instruction 12, the stack looks like this. Finally, BINARY_SUBSCR implements TOS = TOS1[TOS]. The python line probably looked like this:

Documented artifact:
0x3 	-1
0x2 	None
0x1 	None
0x0		33e8e40da5bec09

**Expected:** 4.		[0x64]LOAD_CONST
		 [0x2]33e8e40da5bec09

6.		[0x64]LOAD_CONST
		 [0x0]None

8.		[0x64]LOAD_CONST
		 [0x0]None

10.		[0x64]LOAD_CONST
		 [0x3]-1

12.		[0x85]BUILD_SLICE
		 [0x3]None

14.		[0x19]BINARY_SUBSCR

15.		[0x0]

16.		[0x7d]STORE_FAST
		 [0x2]Saving in p2

### analysis: **Part 2** (command 2)

To understand this part better, I'm going to model what the stack looks like after instruction 10. The documentation tells us the following about the BUILD_SLICE instruction: Note that TOS means Top Of Stack. So after instruction 12, the stack looks like this. Finally, BINARY_SUBSCR implements TOS = TOS1[TOS]. The python line probably looked like this:

Documented artifact:
BUILD_SLICE(argc)
	Pushes a slice object on the stack. argc must be 2 or 3. If it is 2, slice(TOS1, TOS) is pushed; if it is 3, slice(TOS2, TOS1, TOS) is pushed. See the slice() built-in function for more information.

**Expected:** 4.		[0x64]LOAD_CONST
		 [0x2]33e8e40da5bec09

6.		[0x64]LOAD_CONST
		 [0x0]None

8.		[0x64]LOAD_CONST
		 [0x0]None

10.		[0x64]LOAD_CONST
		 [0x3]-1

12.		[0x85]BUILD_SLICE
		 [0x3]None

14.		[0x19]BINARY_SUBSCR

15.		[0x0]

16.		[0x7d]STORE_FAST
		 [0x2]Saving in p2

### analysis: **Part 2** (command 3)

To understand this part better, I'm going to model what the stack looks like after instruction 10. The documentation tells us the following about the BUILD_SLICE instruction: Note that TOS means Top Of Stack. So after instruction 12, the stack looks like this. Finally, BINARY_SUBSCR implements TOS = TOS1[TOS]. The python line probably looked like this:

Documented artifact:
0x1 	[None, None, -1]
0x0 	33e8e40da5bec09

**Expected:** 4.		[0x64]LOAD_CONST
		 [0x2]33e8e40da5bec09

6.		[0x64]LOAD_CONST
		 [0x0]None

8.		[0x64]LOAD_CONST
		 [0x0]None

10.		[0x64]LOAD_CONST
		 [0x3]-1

12.		[0x85]BUILD_SLICE
		 [0x3]None

14.		[0x19]BINARY_SUBSCR

15.		[0x0]

16.		[0x7d]STORE_FAST
		 [0x2]Saving in p2

### analysis: **Part 3**

This part is quite long, so I won't go over each instruction individually. Instead, I'll explain the main logic. Part 4 of the flag will be explained in more depth, and will help you understand this part yourself if you need to. Instructions 18 to 24 setup the variables. Instructions 26 to 32 setup the iterator. Instructions 34 to 48 are doing the main logic (inside the loop setup earlier). Finally, instructions 50 to 56 are incrementing x. All put together:

```python
p3 = ""
x = 12
```

**Expected:** 18.		[0x64]LOAD_CONST
	 	 [0x4]

20.		[0x7d]STORE_FAST
	 	 [0x3]Saving in p3

22.		[0x64]LOAD_CONST
		 [0x5]12

24.		[0x7d]STORE_FAST
	 	 [0x4]Saving in x

26.		[0x64]LOAD_CONST
	 	 [0x6]b'?;9ms!w$ -.. ++'

28.		[0x44]GET_ITER

29.		[0x0]

30.		[0x5d]FOR_ITER
		 [0xe]None

32.		[0x7d]STORE_FAST
		 [0x5]Saving in c

34.		[0x7c]LOAD_FAST
		 [0x3]Loading from p3

36.		[0x74]LOAD_GLOBAL
	 	 [0x0]chr

38.		[0x7c]LOAD_FAST
	 	 [0x5]Loading from c

40.		[0x7c]LOAD_FAST
	 	 [0x4]Loading from x

42.		[0x41]BINARY_XOR

43.		[0x0]

44.		[0x83]CALL_FUNCTION
	 	 [0x1]None

46.		[0x37]INPLACE_ADD

47.		[0x0]

48.		[0x7d]STORE_FAST
	 	 [0x3]Saving in p3

50.		[0x7c]LOAD_FAST
	 	 [0x4]Loading from x

52.		[0x64]LOAD_CONST
	 	 [0x7]1

54.		[0x37]INPLACE_ADD

55.		[0x0]

56.		[0x7d]STORE_FAST
	 	 [0x4]Saving in x

58.		[0x71]JUMP_ABSOLUTE
	 	 [0xf]None

### analysis: **Part 3** (command 2)

This part is quite long, so I won't go over each instruction individually. Instead, I'll explain the main logic. Part 4 of the flag will be explained in more depth, and will help you understand this part yourself if you need to. Instructions 18 to 24 setup the variables. Instructions 26 to 32 setup the iterator. Instructions 34 to 48 are doing the main logic (inside the loop setup earlier). Finally, instructions 50 to 56 are incrementing x. All put together:

```python
for c in b'?;9ms!w$ -.. ++':
	...
```

**Expected:** 18.		[0x64]LOAD_CONST
	 	 [0x4]

20.		[0x7d]STORE_FAST
	 	 [0x3]Saving in p3

22.		[0x64]LOAD_CONST
		 [0x5]12

24.		[0x7d]STORE_FAST
	 	 [0x4]Saving in x

26.		[0x64]LOAD_CONST
	 	 [0x6]b'?;9ms!w$ -.. ++'

28.		[0x44]GET_ITER

29.		[0x0]

30.		[0x5d]FOR_ITER
		 [0xe]None

32.		[0x7d]STORE_FAST
		 [0x5]Saving in c

34.		[0x7c]LOAD_FAST
		 [0x3]Loading from p3

36.		[0x74]LOAD_GLOBAL
	 	 [0x0]chr

38.		[0x7c]LOAD_FAST
	 	 [0x5]Loading from c

40.		[0x7c]LOAD_FAST
	 	 [0x4]Loading from x

42.		[0x41]BINARY_XOR

43.		[0x0]

44.		[0x83]CALL_FUNCTION
	 	 [0x1]None

46.		[0x37]INPLACE_ADD

47.		[0x0]

48.		[0x7d]STORE_FAST
	 	 [0x3]Saving in p3

50.		[0x7c]LOAD_FAST
	 	 [0x4]Loading from x

52.		[0x64]LOAD_CONST
	 	 [0x7]1

54.		[0x37]INPLACE_ADD

55.		[0x0]

56.		[0x7d]STORE_FAST
	 	 [0x4]Saving in x

58.		[0x71]JUMP_ABSOLUTE
	 	 [0xf]None

### analysis: **Part 3** (command 3)

This part is quite long, so I won't go over each instruction individually. Instead, I'll explain the main logic. Part 4 of the flag will be explained in more depth, and will help you understand this part yourself if you need to. Instructions 18 to 24 setup the variables. Instructions 26 to 32 setup the iterator. Instructions 34 to 48 are doing the main logic (inside the loop setup earlier). Finally, instructions 50 to 56 are incrementing x. All put together:

```python
p3 += chr(c ^ x)
```

**Expected:** 18.		[0x64]LOAD_CONST
	 	 [0x4]

20.		[0x7d]STORE_FAST
	 	 [0x3]Saving in p3

22.		[0x64]LOAD_CONST
		 [0x5]12

24.		[0x7d]STORE_FAST
	 	 [0x4]Saving in x

26.		[0x64]LOAD_CONST
	 	 [0x6]b'?;9ms!w$ -.. ++'

28.		[0x44]GET_ITER

29.		[0x0]

30.		[0x5d]FOR_ITER
		 [0xe]None

32.		[0x7d]STORE_FAST
		 [0x5]Saving in c

34.		[0x7c]LOAD_FAST
		 [0x3]Loading from p3

36.		[0x74]LOAD_GLOBAL
	 	 [0x0]chr

38.		[0x7c]LOAD_FAST
	 	 [0x5]Loading from c

40.		[0x7c]LOAD_FAST
	 	 [0x4]Loading from x

42.		[0x41]BINARY_XOR

43.		[0x0]

44.		[0x83]CALL_FUNCTION
	 	 [0x1]None

46.		[0x37]INPLACE_ADD

47.		[0x0]

48.		[0x7d]STORE_FAST
	 	 [0x3]Saving in p3

50.		[0x7c]LOAD_FAST
	 	 [0x4]Loading from x

52.		[0x64]LOAD_CONST
	 	 [0x7]1

54.		[0x37]INPLACE_ADD

55.		[0x0]

56.		[0x7d]STORE_FAST
	 	 [0x4]Saving in x

58.		[0x71]JUMP_ABSOLUTE
	 	 [0xf]None

### analysis: **Part 4**

The instructions from 60 to 66 are the equivalent to: The explanation is the same as for part 2. Let's take a look at the stack before the first call to CALL_FUNCTION. CALL_FUNCTION's argument indicates how many arguments should be poped from the stack before reaching the function. CALL_FUNCTION 74. takes 1 argument. So it pops 1 value from the stack (key), and uses it as the argument for the function (ord). Here is the stack after each step until the save in p4. This easily translates to: So pa

```python
key = key[1]
```

**Expected:** 60.		[0x7c]LOAD_FAST
		 [0x0]Loading from key

62.		[0x64]LOAD_CONST
	 	 [0x7]1

64.		[0x19]BINARY_SUBSCR

65.		[0x0]

66.		[0x7d]STORE_FAST
	 	 [0x0]Saving in key

68.		[0x74]LOAD_GLOBAL
	 	 [0x0]chr

70.		[0x74]LOAD_GLOBAL
	 	 [0x1]ord

72.		[0x7c]LOAD_FAST
	 	 [0x0]Loading from key

74.		[0x83]CALL_FUNCTION
	 	 [0x1]None

76.		[0x74]LOAD_GLOBAL
	 	 [0x1]ord

78.		[0x7c]LOAD_FAST
	 	 [0x0]Loading from key

80.		[0x83]CALL_FUNCTION
	 	 [0x1]None

82.		[0x1a]BINARY_FLOOR_DIVIDE

83.		[0x0]

84.		[0x64]LOAD_CONST
	 	 [0x8]48

86.		[0x14]BINARY_MULTIPLY

87.		[0x0]

88.		[0x83]CALL_FUNCTION
	 	 [0x1]None

90.		[0x7d]STORE_FAST
	 	 [0x6]Saving in p4

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Misc/pygulag/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Misc/pygulag/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

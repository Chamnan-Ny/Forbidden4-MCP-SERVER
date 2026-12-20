# Ph0wn CTF: Weather station stage 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D30B2851930F94B7`
> Repository: ctfs/write-ups-2017
> Original path: ph0wn-ctf-2017/exploit/weather-station-stage3-300/README.md
> Source: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/ph0wn-ctf-2017/exploit/weather-station-stage3-300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ph 0 Wn CTF 2017
**Difficulty:** 

## Description

Now you can play with the OEM setup menu. Someone told me developers are eternal kids. They've include an easter egg when Winter Is Coming. Just found it in the firmware, find a way to call it and see what happen on screen. Advice 1: The serial function is a little buggy, you should send your payload by packet of 16 bytes, and do a little 10ms pause, and then continue sending the next chunk. Advice 2 : The firmware is provided in .elf and .bin format. It's the same version, it's up to you to use your preferred format, but a strong advice is to use the .elf file. Advice 3: The function at @ 0x800CA88 is only here to hide the flag. Solve this task will never ask you to reverse this complex obfuscation function. If you do, you'll lose time and all the interest of the challenge. To score this challenge please enter a flag in the form of <REDACTED_FLAG>. Author: Phil

## Concept

Now you can play with the OEM setup menu. Someone told me developers are eternal kids. They've include an easter egg when Winter Is Coming. Just found it in the firmware, find a way to call it and see what happen on screen. Advice 1: The serial function is a little buggy, you should send your payload by packet of 16 bytes, and do a little 10ms pause, and then continue sending the next chunk. Advice 2 : The firmware is provided in .elf and .bin format. It's the same version, it's up to you to use your preferred format, but a strong advice is to use the .elf file. Advice 3: The function at @ 0x800CA88 is only here to hide the flag. Solve this task will never ask you to reverse this complex obfuscation function. If you do, you'll lose time and all the interest of the challenge. To score this challenge please enter a flag in the form of <REDACTED_FLAG>. Author: Phil

## Objective

Reproduce the documented solution for Ph0wn CTF: Weather station stage 3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Testing brand menu
- Testing brand menu (command 2)
- Testing brand menu (command 3)
- Reversing brand menu

## Tools

python, file, radare2

## Phases

### analysis: Testing brand menu

Once stage 2 is completed, we access a hidden OEM menu, where we can change temperature unit for the weather station, pressure unit, or the display name on the top of the screen. If we select Setup Brand Name, we end up into another menu: The first 3 choices setup a pre-defined manufacturer for the weather station. The last one is more interesting because we can customize the manufacturer's name. The manufacturer's name is said to be limited to 8 characters, but if we enter more we crash the wea

Documented artifact:
************************
**** OEM Setup Menu ****
************************
-1- Setup Temperature Unit.
-2- Setup Pressure Unit.
-3- Setup Brand Name.

### analysis: Testing brand menu (command 2)

Once stage 2 is completed, we access a hidden OEM menu, where we can change temperature unit for the weather station, pressure unit, or the display name on the top of the screen. If we select Setup Brand Name, we end up into another menu: The first 3 choices setup a pre-defined manufacturer for the weather station. The last one is more interesting because we can customize the manufacturer's name. The manufacturer's name is said to be limited to 8 characters, but if we enter more we crash the wea

Documented artifact:
**************************
**** Brand Name Setup ****
**************************

-1- eSAME manufacturer.
-2- Fortinet manufacturer.
-3- GreHack manufacturer.
-4- Custom

-0- Exit to main

### analysis: Testing brand menu (command 3)

Once stage 2 is completed, we access a hidden OEM menu, where we can change temperature unit for the weather station, pressure unit, or the display name on the top of the screen. If we select Setup Brand Name, we end up into another menu: The first 3 choices setup a pre-defined manufacturer for the weather station. The last one is more interesting because we can customize the manufacturer's name. The manufacturer's name is said to be limited to 8 characters, but if we enter more we crash the wea

Documented artifact:
Enter a new manufacturer name (MAX 8 chars !) : aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
***      CRASH      ***
SP = 0x20017e87
*** Program Stopped ***

### analysis: Reversing brand menu

Let's have a look at the function that gets the manufacturer's name. We locate the string Enter a new manufacturer name (MAX 8 chars !) It is used by 0x800d8f8, which is inside a function starting at 0x0800d8bc: Basically, this is how the function works: 1. It reads selection for brand menu (between 0 and 4) 2. In the case we select 4 (custom brand), it reads the custom name character by character, waiting for a 0x0D character (carriage return). This is incorrect because we can specify far more

**Expected:** [0x0800f520]> f~manu
0x08015cd0 115 str._1__eSAME_manufacturer._r_n_2__Fortinet_manufacturer._r_n_3__GreHack_manufacturer._r_n_4__Custom._r_n_r_n_0__Exit_to_main._r_n
0x08015d44 51 str._r_nEnter_a_new_manufacturer_name__MAX_8_chars____:
0x08015cd0 114 str._1__eSAME_manufacturer.___2__Fortinet_manufacturer.___3__GreHack_manufacturer.___4__Custom._____0__Exit_to_main.
0x08015d44 50 str.Enter_a_new_manufacturer_name__MAX_8_chars____:
...
[0x0800f520]> axt str.Enter_a_new_manufacturer_name__MAX_8_chars____:
(nofunc) 0x800da10 [null] ldrb r4, [r0, r5]
(nofunc) 0x800d8f8 [data] ldr r5, str._r_nEnter_a_new_manufacturer_name__MAX_8_chars____:
...
[0x0800f520]> s 0x800d8f8
[0x0800d8f8]> pd 20
            0x0800d8f8      454d           ldr r5, str._r_nEnter_a_new_manufacturer_name__MAX_8_chars____: ; [0x8015d44:4]=0x6e450a0d ; "\r\nEnter a new manufacturer name (MAX 8 chars !) : "
            0x0800d8fa      0fcd           ldm r5!, {r0, r1, r2, r3}

### analysis: Winter function

The challenge description mentions Winter Is Coming. This string is located at 0x08015e54 and it is used in function fcn.0800dfe0 So, we want to craft a long custom brand name, which will overwrite the stack, and in particular the return address from the brand name setup routine to go to fcn.0800dfe0.

**Expected:** [0x0800f520]> f~Winter
0x08015e54 19 str.Winter_Is_Coming
[0x0800f520]> axt 0x08015e54
fcn.0800dfe0 0x800e032 [data] ldr r0, str.Winter_Is_Coming

### analysis: Writing a program that pilots the weather station

We need to: 1. Connect to the weather station's serial port 2. Unlock the OEM menu by specifying the password we found at stage 2 3. Select the brand menu 4. Select the setup of a custom brand name 5. Enter a special custom brand name (exploit) 6. Return from the function We implement a program to do this. To connect to the weather station's serial port, we import serial and specify the connection setup: Then, basically, we need to read data from the serial port. I implemented a function that re

```python
ser = serial.Serial(
    port='/dev/ttyUSB0',
    baudrate=19200,
    timeout=3 # wait up to 3 seconds to read info
)

ser.isOpen()
```

**Expected:** Return from the function We implement a program to do this.

### analysis: Writing a program that pilots the weather station (command 2)

We need to: 1. Connect to the weather station's serial port 2. Unlock the OEM menu by specifying the password we found at stage 2 3. Select the brand menu 4. Select the setup of a custom brand name 5. Enter a special custom brand name (exploit) 6. Return from the function We implement a program to do this. To connect to the weather station's serial port, we import serial and specify the connection setup: Then, basically, we need to read data from the serial port. I implemented a function that re

```python
def readUntil(keywords, debug=False):
    '''Read until we find one of the keywords, 
    Then we print what we got, stop reading, and return the message
    
    keywords is a list of words: [ 'Password' ]
    '''
    out = ''
    while True:
        c = ser.read(1)
        out = out + c
        if debug:
            print c
        for keyword in keywords:
            if keyword in out:
                print out
                print '[+] Located %s ' % (keyword)
                return out, keyword
        if ser.inWaiting() <= 0:
            print '[-] Sleeping 1 sec'
            time.sleep(1)
```

**Expected:** Return from the function We implement a program to do this.

### analysis: Writing a program that pilots the weather station (command 3)

We need to: 1. Connect to the weather station's serial port 2. Unlock the OEM menu by specifying the password we found at stage 2 3. Select the brand menu 4. Select the setup of a custom brand name 5. Enter a special custom brand name (exploit) 6. Return from the function We implement a program to do this. To connect to the weather station's serial port, we import serial and specify the connection setup: Then, basically, we need to read data from the serial port. I implemented a function that re

```python
def writeNotTooQuick(message, timeout=0.2, debug=False):
    for i in range(0, len(message)):
        ser.write(message[i])
        if debug:
            print "[+] writing: %s" % (message[i])
        time.sleep(timeout)
```

**Expected:** Return from the function We implement a program to do this.

## Source

- Repository: `ctfs/write-ups-2017`
- Path: `ph0wn-ctf-2017/exploit/weather-station-stage3-300/README.md`
- Commit: `29056b28ac3afdc026f36f00a597652149ef3225`
- URL: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/ph0wn-ctf-2017/exploit/weather-station-stage3-300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

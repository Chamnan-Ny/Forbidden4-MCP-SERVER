# EX5

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-24E3A62957876166`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/meepwn-ctf-2018-quals/EX5/solve.py
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/meepwn-ctf-2018-quals/EX5/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

#screenWidth, screenHeight = pyautogui.size() #currentMouseX, currentMouseY = pyautogui.position() #pyautogui.moveTo(100, 150) #pyautogui.click() #pyautogui.moveTo(700, 150) import pyscreenshot as ImageGrab

## Concept

#screenWidth, screenHeight = pyautogui.size() #currentMouseX, currentMouseY = pyautogui.position() #pyautogui.moveTo(100, 150) #pyautogui.click() #pyautogui.moveTo(700, 150) import pyscreenshot as ImageGrab

## Objective

Use the documented EX5 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- EX5
- miscellaneous

## Phases

### analysis: Review the documented script

#screenWidth, screenHeight = pyautogui.size() #currentMouseX, currentMouseY = pyautogui.position() #pyautogui.moveTo(100, 150) #pyautogui.click() #pyautogui.moveTo(700, 150) import pyscreenshot as ImageGrab

**Expected:** The script's inputs and assumptions match the target.

### exploitation: EX5

Run the documented EX5 script with challenge-specific values.

```python
import pyautogui, os
from pykeyboard import PyKeyboard
##screenWidth, screenHeight = pyautogui.size()
##currentMouseX, currentMouseY = pyautogui.position()
##pyautogui.moveTo(100, 150)
##pyautogui.click()
##pyautogui.moveTo(700, 150)
#import pyscreenshot as ImageGrab
import time, thread, pytesseract
from PIL import Image
import string

keyboard = PyKeyboard()

inputs = (106, 1041)
settings = (46, 1041)
start = (1829, 1012)
flaginp = (1642, 840)
xbutton = (1870, 15)

screenWidth, screenHeight = pyautogui.size()

def move(asdf):
    pyautogui.moveTo(asdf)

def click():
    pyautogui.click()
    time.sleep(0.2)

def doubclick():
    pyautogui.click(clicks=2)
    time.sleep(0.2)

def typeflag(flag):
    for i in flag:
        keyboard.press_key(i)
        time.sleep(0.03)
        keyboard.release_key(i)

flag = "<REDACTED_FLAG>{!@#$%^&*()-_=+[]:;?|\\/.,><":
        move(settings)
        click()
        move(inputs)
        click()
        move(flaginp)
        doubclick()
        typeflag(flag + i)
        move(settings)
        click()
        move(start)
        click()
        time.sleep(5)
        prev = pyautogui.screenshot(region=(325, 900, 721-400, 1019-855))
        prev.save("temp.jpg")
        text = pytesseract.image_to_string(Image.open("temp.jpg"))
        print flag + i
        move(xbutton)
        click()
        time.sleep(0.1)
        if "flag" in text.encode("UTF-8") or "Your" in text.encode("UTF-8"):
            flag += i
            break
exit()
        

pyautogui.moveTo(100, 150)
pyautogui.click
#<REDACTED_FLAG>
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/meepwn-ctf-2018-quals/EX5/solve.py`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/meepwn-ctf-2018-quals/EX5/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

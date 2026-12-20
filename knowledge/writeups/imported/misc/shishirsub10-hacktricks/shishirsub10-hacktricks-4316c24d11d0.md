# Frida Tutorial 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8936E9F9302967B1`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/android-app-pentesting/frida-tutorial/frida-tutorial-1.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/frida-tutorial/frida-tutorial-1.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Frida allows you to insert JavaScript code inside functions of a running application. But you can use python to call the hooks and even to interact with the hooks. This is a easy python script that you can use with all the proposed examples in this tutorial: Call the script: It is useful to know how to use python with frida, but for this examples you could also call directly Frida using command line frida tools:

## Concept

Frida allows you to insert JavaScript code inside functions of a running application. But you can use python to call the hooks and even to interact with the hooks. This is a easy python script that you can use with all the proposed examples in this tutorial: Call the script: It is useful to know how to use python with frida, but for this examples you could also call directly Frida using command line frida tools:

## Objective

Reproduce the documented solution for Frida Tutorial 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Python
- Python (command 2)
- Python (command 3)
- Hook 1 - Boolean Bypass

## Tools

python, frida

## Phases

### analysis: Python

Frida allows you to insert JavaScript code inside functions of a running application. But you can use python to call the hooks and even to interact with the hooks. This is a easy python script that you can use with all the proposed examples in this tutorial: Call the script: It is useful to know how to use python with frida, but for this examples you could also call directly Frida using command line frida tools:

```python
#hooking.py
import frida, sys

with open(sys.argv[1], 'r') as f:
        jscode = f.read()
process = frida.get_usb_device().attach('infosecadventures.fridademo')
script = process.create_script(jscode)
print('[ * ] Running Frida Demo application')
script.load()
sys.stdin.read()
```

### analysis: Python (command 2)

Frida allows you to insert JavaScript code inside functions of a running application. But you can use python to call the hooks and even to interact with the hooks. This is a easy python script that you can use with all the proposed examples in this tutorial: Call the script: It is useful to know how to use python with frida, but for this examples you could also call directly Frida using command line frida tools:

```bash
python hooking.py
```

### analysis: Python (command 3)

Frida allows you to insert JavaScript code inside functions of a running application. But you can use python to call the hooks and even to interact with the hooks. This is a easy python script that you can use with all the proposed examples in this tutorial: Call the script: It is useful to know how to use python with frida, but for this examples you could also call directly Frida using command line frida tools:

```bash
frida -U --no-pause -l hookN.js -f infosecadventures.fridademo
```

### exploitation: Hook 1 - Boolean Bypass

Here you can see how to hook a boolean method (_checkPin_) from the class: _infosecadventures.fridademo.utils.PinUtil_ Mirar: La funcion recibe como parametro un String, no hace falta overload?

```javascript
//hook1.js
Java.perform(function() {
 console.log("[ * ] Starting implementation override...")
 var MainActivity = Java.use("infosecadventures.fridademo.utils.PinUtil");
 MainActivity.checkPin.implementation = function(pin){
     console.log("[ + ] PIN check successfully bypassed!")
     return true;
 }
});
```

### exploitation: Hook 1 - Boolean Bypass (command 2)

Here you can see how to hook a boolean method (_checkPin_) from the class: _infosecadventures.fridademo.utils.PinUtil_ Mirar: La funcion recibe como parametro un String, no hace falta overload?

```bash
python hooking.py hook1.js
```

### analysis: Non-Static Function

If you want to call a non-static function of a class, you first need a instance of that class. Then, you can use that instance to call the function.\ To do so, you could find and existing instance and use it: In this case this is not working as there isn't any instance and the function is Static

```javascript
Java.perform(function() {
 console.log("[ * ] Starting PIN Brute-force, please wait...");
 Java.choose("infosecadventures.fridademo.utils.PinUtil", {
  onMatch: function(instance) {
   console.log("[ * ] Instance found in memory: " + instance);
   for(var i = 1000; i < 9999; i++){
    if(instance.checkPin(i + "") == true){
     console.log("[ + ] Found correct PIN: " + i);
     break;
    }
   }
  },
  onComplete: function() { }
 });
});
```

### analysis: Static Function

If the function is static, you could just call it:

```javascript
//hook2.js
Java.perform(function () {
    console.log("[ * ] Starting PIN Brute-force, please wait...")
    var PinUtil = Java.use("infosecadventures.fridademo.utils.PinUtil");
 
    for(var i=1000; i < 9999; i++)
    {
        if(PinUtil.checkPin(i+"") == true){
            console.log("[ + ] Found correct PIN: " + i);
        }
    }
});
```

### analysis: Hook 3 - Retrieving arguments and return value

You could hook a function and make it print the value of the passed arguments and the value of the return value:

```javascript
//hook3.js
Java.perform(function() {
 console.log("[ * ] Starting implementation override...")
  
 var EncryptionUtil = Java.use("infosecadventures.fridademo.utils.EncryptionUtil");
 EncryptionUtil.encrypt.implementation = function(key, value){
     console.log("Key: " + key);
     console.log("Value: " + value);
     var encrypted_ret = this.encrypt(key, value); //Call the original function
     console.log("Encrypted value: " + encrypted_ret);
     return encrypted_ret;
 }
});
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/android-app-pentesting/frida-tutorial/frida-tutorial-1.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/frida-tutorial/frida-tutorial-1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

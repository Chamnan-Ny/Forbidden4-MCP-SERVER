---
id: challenge-frida-tutorial-1-e6d7f1
name: Frida Tutorial 1
description: Frida allows you to insert JavaScript code inside functions of a running application. But you can use python to call the hooks and even to interact with the hooks. This is a easy python script that you can use with all the proposed examples in this tutorial: Call the script: It is useful to know how to use python with frida, but for this examples you could also call directly Frida using command line frida tools:
category: misc
triggers: [frida tutorial 1, general, unknown, frida, tutorial]
tools: [python, frida]
artifacts: [.log]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-4316c24d11d0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Frida Tutorial 1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-4316c24d11d0.json` (`TECH-8936E9F9302967B1`)
**Source validation:** `imported`

## When to use

- Frida Tutorial 1
- general
- Unknown

## Steps

### 1. Python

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

### 2. Python (command 2)

Frida allows you to insert JavaScript code inside functions of a running application. But you can use python to call the hooks and even to interact with the hooks. This is a easy python script that you can use with all the proposed examples in this tutorial: Call the script: It is useful to know how to use python with frida, but for this examples you could also call directly Frida using command line frida tools:

```bash
python hooking.py
```

### 3. Python (command 3)

Frida allows you to insert JavaScript code inside functions of a running application. But you can use python to call the hooks and even to interact with the hooks. This is a easy python script that you can use with all the proposed examples in this tutorial: Call the script: It is useful to know how to use python with frida, but for this examples you could also call directly Frida using command line frida tools:

```bash
frida -U --no-pause -l hookN.js -f infosecadventures.fridademo
```

### 4. Hook 1 - Boolean Bypass

Here you can see how to hook a boolean method (_checkPin_) from the class: _infosecadventures.fridademo.utils.PinUtil_ Mirar: La funcion recibe como parametro un String, no hace falta overload?

```bash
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

### 5. Hook 1 - Boolean Bypass (command 2)

Here you can see how to hook a boolean method (_checkPin_) from the class: _infosecadventures.fridademo.utils.PinUtil_ Mirar: La funcion recibe como parametro un String, no hace falta overload?

```bash
python hooking.py hook1.js
```

### 6. Non-Static Function

If you want to call a non-static function of a class, you first need a instance of that class. Then, you can use that instance to call the function.\ To do so, you could find and existing instance and use it: In this case this is not working as there isn't any instance and the function is Static

```bash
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

### 7. Static Function

If the function is static, you could just call it:

```bash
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

### 8. Hook 3 - Retrieving arguments and return value

You could hook a function and make it print the value of the passed arguments and the value of the return value:

```bash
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

## Placeholders to review

`PIN`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

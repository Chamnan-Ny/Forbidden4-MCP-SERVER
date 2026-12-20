---
id: challenge-frida-tutorial-44263f
name: Frida Tutorial
description: Install frida tools: Download and install in the android the frida server (Download the latest release).\ One-liner to restart adb in root mode, connect to it, upload frida-server, give exec permissions and run it in backgroud: {% code overflow="wrap" %} Check if it is working:
category: crypto
triggers: [frida tutorial, aes, unknown, frida, tutorial]
tools: [python, frida]
artifacts: [.log]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-5f309bb65b43
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Frida Tutorial

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-5f309bb65b43.json` (`TECH-53F81A1CE39BCAB1`)
**Source validation:** `imported`

## When to use

- Frida Tutorial
- aes
- Unknown

## Steps

### 1. Installation

Install frida tools: Download and install in the android the frida server (Download the latest release).\ One-liner to restart adb in root mode, connect to it, upload frida-server, give exec permissions and run it in backgroud: {% code overflow="wrap" %} Check if it is working:

```bash
pip install frida-tools
pip install frida
```

### 2. Installation (command 2)

Install frida tools: Download and install in the android the frida server (Download the latest release).\ One-liner to restart adb in root mode, connect to it, upload frida-server, give exec permissions and run it in backgroud: {% code overflow="wrap" %} Check if it is working:

```bash
adb root; adb connect localhost:6000; sleep 1; adb push frida-server /data/local/tmp/; adb shell "chmod 755 /data/local/tmp/frida-server"; adb shell "/data/local/tmp/frida-server &"
```

### 3. Installation (command 3)

Install frida tools: Download and install in the android the frida server (Download the latest release).\ One-liner to restart adb in root mode, connect to it, upload frida-server, give exec permissions and run it in backgroud: {% code overflow="wrap" %} Check if it is working:

```bash
frida-ps -U #List packages and processes
frida-ps -U | grep -i  #Get all the package name
```

### 4. Hooking functions without parameters

Hook the function a() of the class sg.vantagepoint.a.c Hook java exit() Hook MainActivity .onStart() & .onCreate() Hook android .onCreate()

```bash
Java.perform(function () {
;  rootcheck1.a.overload().implementation = function() {
  rootcheck1.a.overload().implementation = function() {
    send("sg.vantagepoint.a.c.a()Z   Root check 1 HIT!  su.exists()");
    return false;
  };
});
```

### 5. Hooking functions without parameters (command 2)

Hook the function a() of the class sg.vantagepoint.a.c Hook java exit() Hook MainActivity .onStart() & .onCreate() Hook android .onCreate()

```bash
var sysexit = Java.use("java.lang.System");
  sysexit.exit.overload("int").implementation = function(var_0) {
    send("java.lang.System.exit(I)V  // We avoid exiting the application  :)");
  };
```

### 6. Hooking functions without parameters (command 3)

Hook the function a() of the class sg.vantagepoint.a.c Hook java exit() Hook MainActivity .onStart() & .onCreate() Hook android .onCreate()

```bash
var mainactivity = Java.use("sg.vantagepoint.uncrackable1.MainActivity");
  mainactivity.onStart.overload().implementation = function() {
    send("MainActivity.onStart() HIT!!!");
    var ret = this.onStart.overload().call(this);
  };
  mainactivity.onCreate.overload("android.os.Bundle").implementation = function(var_0) {
    send("MainActivity.onCreate() HIT!!!");
    var ret = this.onCreate.overload("android.os.Bundle").call(this,var_0);
  };
```

### 7. Hooking functions with parameters and retrieving the value

Hooking a decryption function. Print the input, call the original function decrypt the input and finally, print the plain data:

```bash
function getString(data){
      var ret = "";
      for (var i=0; i < data.length; i++){
          ret += data[i].toString();
        }
      return ret
    } 
  var aes_decrypt = Java.use("sg.vantagepoint.a.a");
  aes_decrypt.a.overload("[B","[B").implementation = function(var_0,var_1) {
    send("sg.vantagepoint.a.a.a([B[B)[B   doFinal(enc)  // AES/ECB/PKCS7Padding");
    send("Key       : " + getString(var_0));
    send("Encrypted : " + getString(var_1));
    var ret = this.a.overload("[B","[B").call(this,var_0,var_1);
    send("Decrypted : " + ret);

    var flag = "";
    for (var i=0; i < ret.length; i++){
      flag += String.fromCharCode(ret[i]);
    }
    send("Decrypted flag: " + flag);
    return ret; //[B
  };
```

### 8. Hooking functions and calling them with our input

Hook a function that receives a string and call it with other string (from here)

```bash
var string_class = Java.use("java.lang.String"); // get a JS wrapper for java's String class

my_class.fun.overload("java.lang.String").implementation = function(x){ //hooking the new function
  var my_string = string_class.$new("My TeSt String#####"); //creating a new String by using `new` operator 
  console.log("Original arg: " +x );
  var ret =  this.fun(my_string); // calling the original function with the new String, and putting its return value in ret variable
  console.log("Return value: "+ret);
  return ret;
};
```

### 9. Getting an already created object of a class

If you want to extract some attribute of a created object you can use this. In this example you are going to see how to get the object of the class my\_activity and how to call the function .secret() that will print a private attribute of the object:

```bash
Java.choose("com.example.a11x256.frida_test.my_activity" , {
  onMatch : function(instance){ //This function will be called for every instance found by frida
    console.log("Found instance: "+instance);
    console.log("Result of secret func: " + instance.secret());
  },
  onComplete:function(){}
});
```

## Placeholders to review

`HIT`, `ECB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

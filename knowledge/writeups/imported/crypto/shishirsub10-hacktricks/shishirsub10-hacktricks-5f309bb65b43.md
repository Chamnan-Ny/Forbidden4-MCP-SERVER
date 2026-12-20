# Frida Tutorial

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-53F81A1CE39BCAB1`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/android-app-pentesting/frida-tutorial/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/frida-tutorial/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Install frida tools: Download and install in the android the frida server (Download the latest release).\ One-liner to restart adb in root mode, connect to it, upload frida-server, give exec permissions and run it in backgroud: {% code overflow="wrap" %} Check if it is working:

## Concept

Install frida tools: Download and install in the android the frida server (Download the latest release).\ One-liner to restart adb in root mode, connect to it, upload frida-server, give exec permissions and run it in backgroud: {% code overflow="wrap" %} Check if it is working:

## Objective

Reproduce the documented solution for Frida Tutorial and recover the flag.

## Prerequisites

- Install: pip install frida-tools; pip install frida

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Installation
- Installation (command 2)
- Installation (command 3)
- Hooking functions without parameters

## Tools

python, frida

## Phases

### analysis: Installation

Install frida tools: Download and install in the android the frida server (Download the latest release).\ One-liner to restart adb in root mode, connect to it, upload frida-server, give exec permissions and run it in backgroud: {% code overflow="wrap" %} Check if it is working:

```bash
pip install frida-tools
pip install frida
```

### analysis: Installation (command 2)

Install frida tools: Download and install in the android the frida server (Download the latest release).\ One-liner to restart adb in root mode, connect to it, upload frida-server, give exec permissions and run it in backgroud: {% code overflow="wrap" %} Check if it is working:

```bash
adb root; adb connect localhost:6000; sleep 1; adb push frida-server /data/local/tmp/; adb shell "chmod 755 /data/local/tmp/frida-server"; adb shell "/data/local/tmp/frida-server &"
```

### analysis: Installation (command 3)

Install frida tools: Download and install in the android the frida server (Download the latest release).\ One-liner to restart adb in root mode, connect to it, upload frida-server, give exec permissions and run it in backgroud: {% code overflow="wrap" %} Check if it is working:

```bash
frida-ps -U #List packages and processes
frida-ps -U | grep -i  #Get all the package name
```

### analysis: Hooking functions without parameters

Hook the function a() of the class sg.vantagepoint.a.c Hook java exit() Hook MainActivity .onStart() & .onCreate() Hook android .onCreate()

```javascript
Java.perform(function () {
;  rootcheck1.a.overload().implementation = function() {
  rootcheck1.a.overload().implementation = function() {
    send("sg.vantagepoint.a.c.a()Z   Root check 1 HIT!  su.exists()");
    return false;
  };
});
```

### analysis: Hooking functions without parameters (command 2)

Hook the function a() of the class sg.vantagepoint.a.c Hook java exit() Hook MainActivity .onStart() & .onCreate() Hook android .onCreate()

```javascript
var sysexit = Java.use("java.lang.System");
  sysexit.exit.overload("int").implementation = function(var_0) {
    send("java.lang.System.exit(I)V  // We avoid exiting the application  :)");
  };
```

### analysis: Hooking functions without parameters (command 3)

Hook the function a() of the class sg.vantagepoint.a.c Hook java exit() Hook MainActivity .onStart() & .onCreate() Hook android .onCreate()

```javascript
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

### analysis: Hooking functions with parameters and retrieving the value

Hooking a decryption function. Print the input, call the original function decrypt the input and finally, print the plain data:

```javascript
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

### analysis: Hooking functions and calling them with our input

Hook a function that receives a string and call it with other string (from here)

```javascript
var string_class = Java.use("java.lang.String"); // get a JS wrapper for java's String class

my_class.fun.overload("java.lang.String").implementation = function(x){ //hooking the new function
  var my_string = string_class.$new("My TeSt String#####"); //creating a new String by using `new` operator 
  console.log("Original arg: " +x );
  var ret =  this.fun(my_string); // calling the original function with the new String, and putting its return value in ret variable
  console.log("Return value: "+ret);
  return ret;
};
```

### analysis: Getting an already created object of a class

If you want to extract some attribute of a created object you can use this. In this example you are going to see how to get the object of the class my\_activity and how to call the function .secret() that will print a private attribute of the object:

```javascript
Java.choose("com.example.a11x256.frida_test.my_activity" , {
  onMatch : function(instance){ //This function will be called for every instance found by frida
    console.log("Found instance: "+instance);
    console.log("Result of secret func: " + instance.secret());
  },
  onComplete:function(){}
});
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/android-app-pentesting/frida-tutorial/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/android-app-pentesting/frida-tutorial/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

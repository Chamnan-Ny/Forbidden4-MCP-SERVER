# Frida 0x3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-28B05FA28511B956`
> Repository: DERE-ad2001/Frida-Labs
> Original path: Frida_0x3/Solution/Solution.md
> Source: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x3/Solution/Solution.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** Unknown
**Difficulty:** 

## Description

Let's start with our apk. So let's install the application and take a look. The application has a button and a TextView. The TextView provides a hint about the flag. There's no EditText to input anything. If you click on the button, it says "TRY AGAIN." Let's stop wasting time analyzing this and move on to reversing it using JADX. Let's load the application into jadx. This time we have an extra class. Let's take a look at Checker. In this class, there's a static int variable called code assigned a value of 0. Additionally, there's a static method named increase(). This method simply adds two to the code variable when called. This method is not called anywhere in the application so the value of code variable won't get changed. Let's inspect the code inMainActivity. When the button is clicked, it checks whether the code variable in the Checker class is equal to 512. If this condition is me

## Concept

Let's start with our apk. So let's install the application and take a look. The application has a button and a TextView. The TextView provides a hint about the flag. There's no EditText to input anything. If you click on the button, it says "TRY AGAIN." Let's stop wasting time analyzing this and move on to reversing it using JADX. Let's load the application into jadx. This time we have an extra class. Let's take a look at Checker. In this class, there's a static int variable called code assigned a value of 0. Additionally, there's a static method named increase(). This method simply adds two to the code variable when called. This method is not called anywhere in the application so the value of code variable won't get changed. Let's inspect the code inMainActivity. When the button is clicked, it checks whether the code variable in the Checker class is equal to 512. If this condition is me

## Objective

Reproduce the documented solution for Frida 0x3 and recover the flag.

## Prerequisites

- Basics of Reverse Engineering using jadx. Proficiency in reading and understanding Java code. Capability to write small JavaScript snippets. Familiarity with adb. Rooted device.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 0x3
- Changing the value of code variable
- Changing the value of code variable (command 2)
- Changing the value of code variable (command 3)

## Tools

jadx, frida

## Phases

### analysis: Challenge 0x3

Let's start with our apk. So let's install the application and take a look. The application has a button and a TextView. The TextView provides a hint about the flag. There's no EditText to input anything. If you click on the button, it says "TRY AGAIN." Let's stop wasting time analyzing this and move on to reversing it using JADX. Let's load the application into jadx. This time we have an extra class. Let's take a look at Checker. In this class, there's a static int variable called code assigned

```java
btn.setOnClickListener(new View.OnClickListener() { // from class: com.ad2001.frida0x3.MainActivity.1
    @Override // android.view.View.OnClickListener
    public void onClick(View v) {
        if (Checker.code == 512) {
            ...
            ...
            ...
        }
        ...
    }
});
```

**Expected:** show a toast with the message "TRY AGAIN.

### analysis: Changing the value of code variable

To obtain the flag, we need to set the value of our code variable to 512. We can easily achieve this by changing the value of this variable using Frida. Let's show you a basic template. Let's change the value of the code variable. Package name : com.ad2001.frida0x3 Class name : Checker So let's start frida and inject this code. Before hooking, if you click the button, it displays the message "TRY AGAIN." Now, let's inject our code and see what happens. Let's click our button again. And we got th

```java
public class Checker {
    static int code = 0;

    public static void increase() {
        code += 2;
    }
}
```

**Expected:** show you a basic template.

### analysis: Changing the value of code variable (command 2)

To obtain the flag, we need to set the value of our code variable to 512. We can easily achieve this by changing the value of this variable using Frida. Let's show you a basic template. Let's change the value of the code variable. Package name : com.ad2001.frida0x3 Class name : Checker So let's start frida and inject this code. Before hooking, if you click the button, it displays the message "TRY AGAIN." Now, let's inject our code and see what happens. Let's click our button again. And we got th

```javascript
Java.perform(function (){

    var  = Java.use(".");
    ..value = ;

})
```

**Expected:** show you a basic template.

### analysis: Changing the value of code variable (command 3)

To obtain the flag, we need to set the value of our code variable to 512. We can easily achieve this by changing the value of this variable using Frida. Let's show you a basic template. Let's change the value of the code variable. Package name : com.ad2001.frida0x3 Class name : Checker So let's start frida and inject this code. Before hooking, if you click the button, it displays the message "TRY AGAIN." Now, let's inject our code and see what happens. Let's click our button again. And we got th

```javascript
Java.perform(function (){

    var a = Java.use("com.ad2001.frida0x3.Checker");  // class reference
    a.code.value = 512;

})
```

**Expected:** show you a basic template.

### analysis: Calling the increase() method

Another approach is to call the increase() method 256 times. Each invocation of this method increments the value of the code variable by 2. We already know how to invoke a method in Frida (as mentioned in the previous post), so to call the increase() method multiple times, we can simply use a loop. Let's write the frida script. Package name : com.ad2001.frida0x3 Class name : Checker Method name : increase() Let's close our application and open again. Now paste the script in the console. We can s

```javascript
Java.perform(function () {
    var a = Java.use("com.ad2001.frida0x3.Checker");  // class reference

    for (var i = 1; i <= 256; i++) {
        console.log("Calling increase() method " + i + " times");
        a.increase();
    }
});
```

### analysis: Calling the increase() method (command 2)

Another approach is to call the increase() method 256 times. Each invocation of this method increments the value of the code variable by 2. We already know how to invoke a method in Frida (as mentioned in the previous post), so to call the increase() method multiple times, we can simply use a loop. Let's write the frida script. Package name : com.ad2001.frida0x3 Class name : Checker Method name : increase() Let's close our application and open again. Now paste the script in the console. We can s

```bash
frida -U -f com.ad2001.frida0x3
```

## Source

- Repository: `DERE-ad2001/Frida-Labs`
- Path: `Frida_0x3/Solution/Solution.md`
- Commit: `4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310`
- URL: https://github.com/DERE-ad2001/Frida-Labs/blob/4b3cf7affeeb2c8cad1eaf8f51ab8b38c0d3d310/Frida_0x3/Solution/Solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

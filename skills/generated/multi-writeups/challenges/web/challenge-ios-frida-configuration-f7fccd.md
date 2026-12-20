---
id: challenge-ios-frida-configuration-f7fccd
name: iOS Frida Configuration
description: WhiteIntel is a dark-web fueled search engine that offers free functionalities to check if a company or its customers have been compromised by stealer malwares. Their primary goal of WhiteIntel is to combat account takeovers and ransomware attacks resulting from information-stealing malware. You can check their website and try their engine for free at: {% embed url="https://whiteintel.io" %}
category: web
triggers: [ios frida configuration, path_traversal, unknown, ios, frida, configuration]
tools: [wget, git, frida]
artifacts: [.log, .xz]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-2871beacb074
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# iOS Frida Configuration

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-2871beacb074.json` (`TECH-231F604A023AEA2B`)
**Source validation:** `imported`

## When to use

- iOS Frida Configuration
- path_traversal
- Unknown

## Steps

### 1. Frida Client Installation

Install frida tools: With the Frida server installed and the device running and connected, check if the client is working:

```bash
pip install frida-tools
pip install frida
```

### 2. Frida Client Installation (command 2)

Install frida tools: With the Frida server installed and the device running and connected, check if the client is working:

```bash
frida-ls-devices  # List devices
frida-ps -Uia     # Get running processes
```

### 3. Get all classes and methods

Auto complete: Just execute frida -U Get all available classes (filter by string) {% code title="/tmp/script.js" %} Get all methods of a class (filter by string) {% code title="/tmp/script.js" %} Call a function

```bash
// frida -U  -l /tmp/script.js

var filterClass = "filterstring";

if (ObjC.available) {
    for (var className in ObjC.classes) {
        if (ObjC.classes.hasOwnProperty(className)) {
            if (!filterClass || className.includes(filterClass)) {
                console.log(className);
            }
        }
    }
} else {
    console.log("Objective-C runtime is not available.");
}
```

### 4. Get all classes and methods (command 2)

Auto complete: Just execute frida -U Get all available classes (filter by string) {% code title="/tmp/script.js" %} Get all methods of a class (filter by string) {% code title="/tmp/script.js" %} Call a function

```bash
// frida -U  -l /tmp/script.js

var specificClass = "YourClassName";
var filterMethod = "filtermethod";

if (ObjC.available) {
    if (ObjC.classes.hasOwnProperty(specificClass)) {
        var methods = ObjC.classes[specificClass].$ownMethods;
        for (var i = 0; i < methods.length; i++) {
            if (!filterMethod || methods[i].includes(filterClass)) {
                console.log(specificClass + ': ' + methods[i]);
            }
        }
    } else {
        console.log("Class not found.");
    }
} else {
    console.log("Objective-C runtime is not available.");
}
```

### 5. Get all classes and methods (command 3)

Auto complete: Just execute frida -U Get all available classes (filter by string) {% code title="/tmp/script.js" %} Get all methods of a class (filter by string) {% code title="/tmp/script.js" %} Call a function

```bash
// Find the address of the function to call
const func_addr = Module.findExportByName("", "");
// Declare the function to call
const func = new NativeFunction(
   func_addr,
   "void", ["pointer", "pointer", "pointer"], {
});

var arg0 = null;

// In this case to call this function we need to intercept a call to it to copy arg0
Interceptor.attach(wg_log_addr, {
   onEnter: function(args) {
       arg0 = new NativePointer(args[0]);
   }
});

// Wait untill a call to the func occurs 
while (! arg0) {
   Thread.sleep(1);
   console.log("waiting for ptr");
}

var arg1 = Memory.allocUtf8String('arg1');
var txt = Memory.allocUtf8String('Some text for arg2');
wg_log(arg0, arg1, txt);

console.log("loaded");
```

### 6. Frida Stalker

From the docs: Stalker is Frida’s code tracing engine. It allows threads to be followed, capturing every function, every block, even every instruction which is executed. You have an example implementing Frida Stalker in https://github.com/poxyran/misc/blob/master/frida-stalker-example.py This is another example to attach Frida Stalker every time a function is called: {% hint style="danger" %} This is interesting from debugging purposes but for fuzzing, to be constantly .follow() and .unfollow()

```bash
console.log("loading");
const wg_log_addr = Module.findExportByName("", "");
const wg_log = new NativeFunction(
    wg_log_addr,
    "void", ["pointer", "pointer", "pointer"], {
});

Interceptor.attach(wg_log_addr, {
    onEnter: function(args) {
        console.log(`logging the following message: ${args[2].readCString()}`);
        
        Stalker.follow({ 
            events: {
                // only collect coverage for newly encountered blocks
                compile: true,
            },
            onReceive: function (events) {
                const bbs = Stalker.parse(events, {
                    stringify: false,
                    annotate: false
                });
                console.log("Stalker trace of write_msg_to_log: \n" + bbs.flat().map(DebugSymbol.fromAddress).join('\n'));
            }
        });
    },
    onLeave: function(retval) {
        Stalker.unfollow();
        Stalker.flush();  // this is important to get all events  
    }
});
```

### 7. [Fpicker](https://github.com/ttdennis/fpicker)

fpicker is a Frida-based fuzzing suite that offers a variety of fuzzing modes for in-process fuzzing, such as an AFL++ mode or a passive tracing mode. It should run on all platforms that are supported by Frida. Install fpicker & radamsa Prepare the FS: Fuzzer script (examples/wg-log/myfuzzer.js): {% code title="examples/wg-log/myfuzzer.js" %} Compile the fuzzer: Call fuzzer fpicker using radamsa: {% code overflow="wrap" %} {% hint style="danger" %} In this case we aren't restarting the app or re

```bash
# Get fpicker
git clone https://github.com/ttdennis/fpicker
cd fpicker

# Get Frida core devkit and prepare fpicker
wget https://github.com/frida/frida/releases/download/16.1.4/frida-core-devkit-16.1.4-[yourOS]-[yourarchitecture].tar.xz
# e.g. https://github.com/frida/frida/releases/download/16.1.4/frida-core-devkit-16.1.4-macos-arm64.tar.xz
tar -xf ./*tar.xz
cp libfrida-core.a libfrida-core-[yourOS].a #libfrida-core-macos.a

# Install fpicker
make fpicker-[yourOS] # fpicker-macos
# This generates ./fpicker

# Install radamsa (fuzzer generator)
brew install radamsa
```

### 8. [Fpicker](https://github.com/ttdennis/fpicker) (command 2)

fpicker is a Frida-based fuzzing suite that offers a variety of fuzzing modes for in-process fuzzing, such as an AFL++ mode or a passive tracing mode. It should run on all platforms that are supported by Frida. Install fpicker & radamsa Prepare the FS: Fuzzer script (examples/wg-log/myfuzzer.js): {% code title="examples/wg-log/myfuzzer.js" %} Compile the fuzzer: Call fuzzer fpicker using radamsa: {% code overflow="wrap" %} {% hint style="danger" %} In this case we aren't restarting the app or re

```bash
# From inside fpicker clone
mkdir -p examples/wg-log # Where the fuzzing script will be
mkdir -p examples/wg-log/out # For code coverage and crashes
mkdir -p examples/wg-log/in # For starting inputs

# Create at least 1 input for the fuzzer
echo Hello World > examples/wg-log/in/0
```

### 9. [Fpicker](https://github.com/ttdennis/fpicker) (command 3)

fpicker is a Frida-based fuzzing suite that offers a variety of fuzzing modes for in-process fuzzing, such as an AFL++ mode or a passive tracing mode. It should run on all platforms that are supported by Frida. Install fpicker & radamsa Prepare the FS: Fuzzer script (examples/wg-log/myfuzzer.js): {% code title="examples/wg-log/myfuzzer.js" %} Compile the fuzzer: Call fuzzer fpicker using radamsa: {% code overflow="wrap" %} {% hint style="danger" %} In this case we aren't restarting the app or re

```bash
// Import the fuzzer base class
import { Fuzzer } from "../../harness/fuzzer.js";

class WGLogFuzzer extends Fuzzer {

    constructor() {
        console.log("WGLogFuzzer constructor called")

        // Get and declare the function we are going to fuzz
        var wg_log_addr = Module.findExportByName("", "");
        var wg_log_func = new NativeFunction(
            wg_log_addr,
            "void", ["pointer", "pointer", "pointer"], {
        });

        // Initialize the object
        super("", wg_log_addr, wg_log_func);
        this.wg_log_addr = wg_log_addr; // We cannot use "this" before calling "super"
        
        console.log("WGLogFuzzer in the middle");
        
        // Prepare the second argument to pass to the fuzz function
        this.tag = Memory.allocUtf8String("arg2");
        
        // Get the first argument we need to pass from a call to the functino we want to fuzz
        var wg_log_global_ptr = null;
        console.log(this.wg_log_addr);
        Interceptor.attach(this.wg_log_addr, {
            onEnter: function(args) {
                console.log("Entering in the function to get the first argument");
                wg_log_global_ptr = new NativePointer(args[0]);
            }
         });

        while (! wg_log_global_ptr) {
            Thread.sleep(1)
        }
        this.wg_log_global_ptr = wg_log_global_ptr;
        console.log("WGLogFuzzer prepare ended")
    }

    // This function is called by the fuzzer with the first argument being a pointer into memory
    // where the payload is stored and the second the length of the input.
    fuzz(payload, len) {
        // Get a pointer to payload being a valid C string (with a null byte at the end)
        var payload_cstring = payload.readCString(len);
        this.payload = Memory.allocUtf8String(payload_cstring);

        // Debug and fuzz
        this.debug_log(this.payload, len);
        // Pass the 2 first arguments we know the function needs and finally the payload to fuzz
        this.target_function(this.wg_log_global_ptr, this.tag, this.payload);
    }
}

const f = new WGLogFuzzer();
rpc.exports.fuzzer = f;
```

### 10. Logs & Crashes

You can check the macOS console or the log cli to check macOS logs.\ You can check also the logs from iOS using idevicesyslog.\ Some logs will omit information adding . To show all the info you need to install some profile from https://developer.apple.com/bug-reporting/profiles-and-logs/ to enable that private info. If you don't know what to do: You can check the crashes in: iOS Settings → Privacy → Analytics & Improvements → Analytics Data /private/var/mobile/Library/Logs/CrashReporter/ macOS:

```bash
vim /Library/Preferences/Logging/com.apple.system.logging.plist

        Enable-Private-Data
        

killall -9 logd
```

**Expected:** show all the info you need to install some profile from https://developer.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

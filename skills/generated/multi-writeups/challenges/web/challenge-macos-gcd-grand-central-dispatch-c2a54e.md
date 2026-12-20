---
id: challenge-macos-gcd-grand-central-dispatch-c2a54e
name: macOS GCD - Grand Central Dispatch
description: In Objetive-C there are different functions to send a block to be executed in parallel: dispatch\_async: Submits a block for asynchronous execution on a dispatch queue and returns immediately. dispatch\_sync: Submits a block object for execution and returns after that block finishes executing. dispatch\_once: Executes a block object only once for the lifetime of an application. dispatch\_async\_and\_wait: Submits a work item for execution and returns only after it finishes executing. Unlike dispatch_sync, this function respects all attributes of the queue when it executes the block. These func
category: web
triggers: [macos gcd - grand central dispatch, path_traversal, unknown, macos, gcd, grand, central, dispatch]
tools: [file, frida]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-e62e396493f0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# macOS GCD - Grand Central Dispatch

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-e62e396493f0.json` (`TECH-7EF37D8E7576198E`)
**Source validation:** `imported`

## When to use

- macOS GCD - Grand Central Dispatch
- path_traversal
- Unknown

## Steps

### 1. Objective-C

In Objetive-C there are different functions to send a block to be executed in parallel: dispatch\_async: Submits a block for asynchronous execution on a dispatch queue and returns immediately. dispatch\_sync: Submits a block object for execution and returns after that block finishes executing. dispatch\_once: Executes a block object only once for the lifetime of an application. dispatch\_async\_and\_wait: Submits a work item for execution and returns only after it finishes executing. Unlike disp

```bash
struct Block {
   void *isa; // NSConcreteStackBlock,...
   int flags;
   int reserved;
   void *invoke;
   struct BlockDescriptor *descriptor;
   // captured variables go here
};
```

**Expected:** returns immediately.

### 2. Objective-C (command 2)

In Objetive-C there are different functions to send a block to be executed in parallel: dispatch\_async: Submits a block for asynchronous execution on a dispatch queue and returns immediately. dispatch\_sync: Submits a block object for execution and returns after that block finishes executing. dispatch\_once: Executes a block object only once for the lifetime of an application. dispatch\_async\_and\_wait: Submits a work item for execution and returns only after it finishes executing. Unlike disp Documented artifact: #import // Define a block void (^backgroundTask)(void) = ^{ // Code to be executed in the background for (int i = 0; i < 10; i++) { NSLog(@"Background task %d", i); sleep(1); // Simulate a long-running task } }; int main(int argc, const char * argv[]) { @autoreleasepool { // Create a dispatch queue dispatch_queue_t backgroundQueue = dispatch_queue_create("com.example.backgroundQueue", NULL); // Submit the block to the queue for asynchronous execution dispatch_async(backgrou

**Expected:** returns immediately.

### 3. Swift

libswiftDispatch is a library that provides Swift bindings to the Grand Central Dispatch (GCD) framework which is originally written in C.\ The libswiftDispatch library wraps the C GCD APIs in a more Swift-friendly interface, making it easier and more intuitive for Swift developers to work with GCD. DispatchQueue.global().<REDACTED_FLAG> DispatchQueue.global().<REDACTED_FLAG> let onceToken = DispatchOnce(); onceToken.perform { ... } async await var (data, response) = await URLSession.shared.data(from:

```bash
import Foundation

// Define a closure (the Swift equivalent of a block)
let backgroundTask: () -> Void = {
    for i in 0..<10 {
        print("Background task \(i)")
        sleep(1)  // Simulate a long-running task
    }
}

// Entry point
autoreleasepool {
    // Create a dispatch queue
    let backgroundQueue = DispatchQueue(label: "com.example.backgroundQueue")
    
    // Submit the closure to the queue for asynchronous execution
    backgroundQueue.async(execute: backgroundTask)
    
    // Continue with other work on the main queue
    for i in 0..<10 {
        print("Main task \(i)")
        sleep(1)  // Simulate a long-running task
    }
}
```

### 4. Frida

The following Frida script can be used to hook into several dispatch functions and extract the queue name, the backtrace and the block: https://github.com/seemoo-lab/frida-scripts/blob/main/scripts/libdispatch.js

```bash
frida -U  -l libdispatch.js

dispatch_sync
Calling queue: com.apple.UIKit._UIReusePool.reuseSetAccess
Callback function: 0x19e3a6488 UIKitCore!__26-[_UIReusePool addObject:]_block_invoke
Backtrace:
0x19e3a6460 UIKitCore!-[_UIReusePool addObject:]
0x19e3a5db8 UIKitCore!-[UIGraphicsRenderer _enqueueContextForReuse:]
0x19e3a57fc UIKitCore!+[UIGraphicsRenderer _destroyCGContext:withRenderer:]
[...]
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.

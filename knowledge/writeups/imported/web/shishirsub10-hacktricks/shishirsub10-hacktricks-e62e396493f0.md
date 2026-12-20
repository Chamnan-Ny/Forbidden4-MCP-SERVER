# macOS GCD - Grand Central Dispatch

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7EF37D8E7576198E`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-gcd-grand-central-dispatch.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-gcd-grand-central-dispatch.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

In Objetive-C there are different functions to send a block to be executed in parallel: dispatch\_async: Submits a block for asynchronous execution on a dispatch queue and returns immediately. dispatch\_sync: Submits a block object for execution and returns after that block finishes executing. dispatch\_once: Executes a block object only once for the lifetime of an application. dispatch\_async\_and\_wait: Submits a work item for execution and returns only after it finishes executing. Unlike dispatch_sync, this function respects all attributes of the queue when it executes the block. These functions expect these parameters: dispatch_queue_t queue, dispatch_block_t block This is the struct of

## Concept

In Objetive-C there are different functions to send a block to be executed in parallel: dispatch\_async: Submits a block for asynchronous execution on a dispatch queue and returns immediately. dispatch\_sync: Submits a block object for execution and returns after that block finishes executing. dispatch\_once: Executes a block object only once for the lifetime of an application. dispatch\_async\_and\_wait: Submits a work item for execution and returns only after it finishes executing. Unlike dispatch_sync, this function respects all attributes of the queue when it executes the block. These functions expect these parameters: dispatch_queue_t queue, dispatch_block_t block This is the struct of

## Objective

In Objetive-C there are different functions to send a block to be executed in parallel: dispatch\_async: Submits a block for asynchronous execution on a dispatch queue and returns immediately. dispatch\_sync: Submits a block object for execution and returns after that block finishes executing. dispatch\_once: Executes a block object only once for the lifetime of an application. dispatch\_async\_and\_wait: Submits a work item for execution and returns only after it finishes executing. Unlike dispatch_sync, this function respects all attributes of the queue when it executes the block. These functions expect these parameters: dispatch_queue_t queue, dispatch_block_t block This is the struct of

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Objective-C
- Objective-C (command 2)
- Swift
- Frida

## Tools

file, ghidra, frida

## Phases

### analysis: Objective-C

In Objetive-C there are different functions to send a block to be executed in parallel: dispatch\_async: Submits a block for asynchronous execution on a dispatch queue and returns immediately. dispatch\_sync: Submits a block object for execution and returns after that block finishes executing. dispatch\_once: Executes a block object only once for the lifetime of an application. dispatch\_async\_and\_wait: Submits a work item for execution and returns only after it finishes executing. Unlike disp

```c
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

### analysis: Objective-C (command 2)

In Objetive-C there are different functions to send a block to be executed in parallel: dispatch\_async: Submits a block for asynchronous execution on a dispatch queue and returns immediately. dispatch\_sync: Submits a block object for execution and returns after that block finishes executing. dispatch\_once: Executes a block object only once for the lifetime of an application. dispatch\_async\_and\_wait: Submits a work item for execution and returns only after it finishes executing. Unlike disp

Documented artifact:
#import 

// Define a block
void (^backgroundTask)(void) = ^{
    // Code to be executed in the background
    for (int i = 0; i < 10; i++) {
        NSLog(@"Background task %d", i);
        sleep(1);  // Simulate a long-running task
    }
};

int main(int argc, const char * argv[]) {
    @autoreleasepool {
        // Create a dispatch queue
        dispatch_queue_t backgroundQueue = dispatch_queue_create("com.example.backgroundQueue", NULL);
        
        // Submit the block to the queue for asynchronous execution
        dispatch_async(backgroundQueue, backgroundTask);
        
        // Continue with other work on the main queue or thread
        for (int i = 0; i < 10; i++) {
            NSLog(@"Main task %d", i);
            sleep(1);  // Simulate a long-running task
        }
    }
    return 0;
}

**Expected:** returns immediately.

### analysis: Swift

libswiftDispatch is a library that provides Swift bindings to the Grand Central Dispatch (GCD) framework which is originally written in C.\ The libswiftDispatch library wraps the C GCD APIs in a more Swift-friendly interface, making it easier and more intuitive for Swift developers to work with GCD. DispatchQueue.global().<REDACTED_FLAG> DispatchQueue.global().<REDACTED_FLAG> let onceToken = DispatchOnce(); onceToken.perform { ... } async await var (data, response) = await URLSession.shared.data(from:

```swift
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

### analysis: Frida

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

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-gcd-grand-central-dispatch.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-gcd-grand-central-dispatch.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

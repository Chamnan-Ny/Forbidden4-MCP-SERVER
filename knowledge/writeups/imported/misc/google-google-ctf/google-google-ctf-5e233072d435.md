# The DevMaster Sandboxed Programming Language

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9888C103CEF4E96F`
> Repository: google/google-ctf
> Original path: 2020/quals/sandbox-threading/attachments/language_docs.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2020/quals/sandbox-threading/attachments/language_docs.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2020
**Difficulty:** 

## Description

The following is a complete example of Hello World written in the DevMaster Sandboxed Programming Language.

## Concept

The following is a complete example of Hello World written in the DevMaster Sandboxed Programming Language.

## Objective

Reproduce the documented solution for The DevMaster Sandboxed Programming Language and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- On the Subject of Greeting the World
- On the Subject of Greeting the World (command 2)
- Compiling and Running
- A More In-Depth Example

## Tools

strings

## Phases

### analysis: On the Subject of Greeting the World

The following is a complete example of Hello World written in the DevMaster Sandboxed Programming Language.

```text
def int32 main() {
    print("Hello, World!\n");
    return 0;
}
```

**Expected:** print("Hello, World!\n");
...
return 0;

### analysis: On the Subject of Greeting the World (command 2)

The following is a complete example of Hello World written in the DevMaster Sandboxed Programming Language.

Documented artifact:
def int32 main() {

**Expected:** print("Hello, World!\n");
...
return 0;

### analysis: Compiling and Running

The examples in this document are available in the examples directly. You can compile and run them as follows

```bash
./compile.sh examples/hello_world.simp examples/hello_world
./examples/hello_world
```

### analysis: A More In-Depth Example

This is an example concatenation function: it takes two strings, and returns a string that is the two strings concatenated together. We are defining a function that returns a string called concatenate which takes two arguments, both of type string, called left and right. This line declares a new variable s of type string. make_string is a builtin function that takes an integer and returns a string of that length. (Contents not specified.) size is a builtin function that takes any type with "size

```text
def string concatenate(string left, string right) {
  string s = make_string(size(left) + size(right));
  int32 i = 0;
  while (i < size(left)) {
    s[i] = left[i];
    i = i + 1;
  }
  int32 j = 0;
  while(j < size(right)) {
    s[i] = right[j];
    i = i + 1;
    j = j + 1;
  }
  return s;
}
```

**Expected:** returns a string that is the two strings concatenated together.

### analysis: A More In-Depth Example (command 2)

This is an example concatenation function: it takes two strings, and returns a string that is the two strings concatenated together. We are defining a function that returns a string called concatenate which takes two arguments, both of type string, called left and right. This line declares a new variable s of type string. make_string is a builtin function that takes an integer and returns a string of that length. (Contents not specified.) size is a builtin function that takes any type with "size

Documented artifact:
def string concatenate(string left, string right) {

**Expected:** returns a string that is the two strings concatenated together.

### analysis: A More In-Depth Example (command 3)

This is an example concatenation function: it takes two strings, and returns a string that is the two strings concatenated together. We are defining a function that returns a string called concatenate which takes two arguments, both of type string, called left and right. This line declares a new variable s of type string. make_string is a builtin function that takes an integer and returns a string of that length. (Contents not specified.) size is a builtin function that takes any type with "size

Documented artifact:
string s = make_string(size(left) + size(right));

**Expected:** returns a string that is the two strings concatenated together.

### analysis: On the Subject of Dynamic Memory

In order to ensure safety, it is not possible to obtain a reference to a variable on the stack, or a variable in an array. However, it *is* possible to dynamically allocate an object, in which case a reference to that object is returned. Here's an example of references and dynamic allocation: The deref() function dereferences a ref, and is eqivalent to unary * in C. It is allowed to appear on the left side of an assignment. This line modifies the value pointed to by x, incrementing it by 1. This

```text
def void increment(ref x) {
  deref(x) = deref(x) + 1;
}

def int32 main() {
  ref y = new(4);
  increment(y);
  print(deref(y));
  print("\n");
  
  return 0;
}
```

**Expected:** returned.

### analysis: On the Subject of Dynamic Memory (command 2)

In order to ensure safety, it is not possible to obtain a reference to a variable on the stack, or a variable in an array. However, it *is* possible to dynamically allocate an object, in which case a reference to that object is returned. Here's an example of references and dynamic allocation: The deref() function dereferences a ref, and is eqivalent to unary * in C. It is allowed to appear on the left side of an assignment. This line modifies the value pointed to by x, incrementing it by 1. This

Documented artifact:
ref x

**Expected:** returned.

### analysis: On the Subject of Dynamic Memory (command 3)

In order to ensure safety, it is not possible to obtain a reference to a variable on the stack, or a variable in an array. However, it *is* possible to dynamically allocate an object, in which case a reference to that object is returned. Here's an example of references and dynamic allocation: The deref() function dereferences a ref, and is eqivalent to unary * in C. It is allowed to appear on the left side of an assignment. This line modifies the value pointed to by x, incrementing it by 1. This

Documented artifact:
deref(x) = deref(x) + 1;

**Expected:** returned.

### analysis: On the Subject of Arrays

Arrays can have their size specified at compile time or runtime. These two variations look like this: The first array is a compile-time array of size 4. The second array is a dynamically sized array, whose size is also specified to be 4 as the argument to make_array. These two variations behave analagously to std::array and std::vector in C++ respectively: a fixed-size array on the stack will have its data members located on the stack, whereas a dynamic array will always have its data members lo

Documented artifact:
array fixed_array;
array dynamic_array = make_array(4);

### analysis: On the Subject of Arrays (command 2)

Arrays can have their size specified at compile time or runtime. These two variations look like this: The first array is a compile-time array of size 4. The second array is a dynamically sized array, whose size is also specified to be 4 as the argument to make_array. These two variations behave analagously to std::array and std::vector in C++ respectively: a fixed-size array on the stack will have its data members located on the stack, whereas a dynamic array will always have its data members lo

```text
def int32 main() {
  array arr;
  arr[0] = 0;
  arr[1] = 1;
  arr[2] = 2;
  arr[3] = 3;
  
  int32 i = 0;
  array dyn_arr = make_array(size(arr));
  while (i < size(arr)) {
    dyn_arr[i] = arr[i];
    i = i + 1;
  }
  
  print(dyn_arr);
  print("\n");
  return 0;
}
```

### analysis: On the Subject of Threads

Threads in this language behave much like std::thread in C++. Threads are created with make_thread, which takes a function as its first argument, and any parameters to pass to that function as subsequent arguments. make_thread returns a thread object, which represents a handle to the started thread. This handle allows you to join the thread if you so choose. Unlike std::thread or pthreads, there's no need to call detach if you don't want to join; that will happen automatically when all copies of

```text
def void t_func(string arg) {
  print(arg);
}

def int32 main() {
  string message = "Hello, World!\n";
  thread t = make_thread(t_func, message);
  join(t);
  return 0;
}
```

**Expected:** returns a thread object, which represents a handle to the started thread.

## Source

- Repository: `google/google-ctf`
- Path: `2020/quals/sandbox-threading/attachments/language_docs.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2020/quals/sandbox-threading/attachments/language_docs.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

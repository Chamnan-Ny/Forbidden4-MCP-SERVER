# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2094DECB3ADE67EA`
> Repository: TCP1P/TCP1P-CTF-Special-Ramadhan-2025
> Original path: Reverse/ffiishy/solver/solve.py
> Source: https://github.com/TCP1P/TCP1P-CTF-Special-Ramadhan-2025/blob/3f9c899e896c517ff981599e894aee0ce3a11d75/Reverse/ffiishy/solver/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** TCP 1 P CTF Special Ramadhan 2025
**Difficulty:** 

## Description

Short writeup:
  - Decompile apk along with the dex file and see that MainActivity have so
    many calcN (calc0 ... calc299) functions

  - We can also see that there is one native calc function there and that its
    called when a button is clicked

  - We can also see data from the EditText is passed into the calc function

  - Analyze the binary (statically) in libs dir (choose any arch) then see the
    exposed calc function (since this is a shared lib) and im already generous
    enough to rewrite the code purely in C to make it easier lol

  - We can see that calc native function actually call one of the calcN functions
    where N will be randomized between 0-299, and then all these calcN functions
    will do some operations on the input, and then call the calc native function
    back again (recursion...)

  - By reading more on the decompiled code of the libfishy.so, we would

## Concept

Short writeup:
  - Decompile apk along with the dex file and see that MainActivity have so
    many calcN (calc0 ... calc299) functions

  - We can also see that there is one native calc function there and that its
    called when a button is clicked

  - We can also see data from the EditText is passed into the calc function

  - Analyze the binary (statically) in libs dir (choose any arch) then see the
    exposed calc function (since this is a shared lib) and im already generous
    enough to rewrite the code purely in C to make it easier lol

  - We can see that calc native function actually call one of the calcN functions
    where N will be randomized between 0-299, and then all these calcN functions
    will do some operations on the input, and then call the calc native function
    back again (recursion...)

  - By reading more on the decompiled code of the libfishy.so, we would

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- reverse_engineering
- Java

## Tools

file, pycryptodome, z3

## Phases

### analysis: Review the documented script

Short writeup:
  - Decompile apk along with the dex file and see that MainActivity have so
    many calcN (calc0 ... calc299) functions

  - We can also see that there is one native calc function there and that its
    called when a button is clicked

  - We can also see data from the EditText is passed into the calc function

  - Analyze the binary (statically) in libs dir (choose any arch) then see the
    exposed calc function (since this is a shared lib) and im already generous
    enough to rewrite the code purely in C to make it easier lol

  - We can see that calc native function actually call one of the calcN functions
    where N will be randomized between 0-299, and then all these calcN functions
    will do some operations on the input, and then call the calc native function
    back again (recursion...)

  - By reading more on the decompiled code of the libfishy.so, we would

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
"""
Short writeup:
  - Decompile apk along with the dex file and see that MainActivity have so
    many calcN (calc0 ... calc299) functions

  - We can also see that there is one native calc function there and that its
    called when a button is clicked

  - We can also see data from the EditText is passed into the calc function

  - Analyze the binary (statically) in libs dir (choose any arch) then see the
    exposed calc function (since this is a shared lib) and im already generous
    enough to rewrite the code purely in C to make it easier lol

  - We can see that calc native function actually call one of the calcN functions
    where N will be randomized between 0-299, and then all these calcN functions
    will do some operations on the input, and then call the calc native function
    back again (recursion...)

  - By reading more on the decompiled code of the libfishy.so, we would know that
    there exist a base case that will happen if calc native function is trying to
    call one of non-existing calcN function (e.g. calc300) in which case it will

    1. check if input argument == "133713371337", return "wrong" if incorrect
       otherwise continue
    2. grab a resource string named "flag" which is
       "you_really_think_this_is_the_flag_huh_????"
    3. then xor it with the value we supply in the EditText
    4. return the xor result (which is the actual flag)

  - It means that our main target now is to find out what value we have to supply
    to the EditText in such a way that the input will become "133713371337"

  - But before that, one thing we have to know is how do we reach the base case?
    and the answer is we need to find one of calc native function call where pos
    argument is given non-existing N (which is 300 or more in this case)

  - Then we know there are only two function that will reach this, so same question
    arise, how to reach any of these two functions? yep, we have to backtrack these
    two functions to get to the root fn (which should be the first fn call)

  - But we can also see that the pos argument in the calc native function call inside
    the button onClick is actually randomized, yeah this is another hassle where the
    hacker have to be able to change this such that they could pass in any value to
    the pos argument (there are sooo many ways to do this, so i'll leave this as an
    excercise)

  - Once we know which function to call first, we will understand that all these calcN
    functions are just doing arithmetic operations on the input value we supply in the
    EditText and so we can get the actual input we have to pass in by putting all these
    equations to an SMT Solver (z3, cvc5, etc) or not if you watch carefully (SMT Solver
    is not required at all to solve this challenge)

  - Pass in the correct input, and the correct pos argument, then win!

  NOTE: Most of the solution code here is written by chatgpt so if chatgpt can solve it,
        then you can too :wink:
"""

def split_arguments(arg_str):
    """
    Splits a string by commas that are not inside nested parentheses.
    """
    args = []
    current = ""
    nesting = 0
    for char in arg_str:
        if char == "," and nesting == 0:
            args.append(current.strip())
            current = ""
        else:
            if char == "(":
                nesting += 1
            elif char == ")":
                nesting -= 1
            current += char
    if current:
        args.append(current.strip())
    return args

def extract_calc_call_arguments(body):
    """
    Finds the "return calc(" call in the given function body,
    extracts the full argument string (handling nested parentheses),
    and returns the list of arguments.
    """
    marker = "return calc("
    start_index = body.find(marker)
    if start_index == -1:
        return []
    # start right after "return calc("
    i = start_index + len(marker)
    nesting = 1  # the initial '(' has been seen
    arg_chars = []
    while i  0:
        char = body[i]
        if char == "(":
            nesting += 1
        elif char == ")":
            nesting -= 1
            if nesting == 0:
                break  # reached the closing parenthesis of calc(...)
        arg_chars.append(char)
        i += 1
    arg_str = "".join(arg_chars).strip()
    return split_arguments(arg_str)

def parse_function_block(func_block):
    """
    Given a block of code for a function (starting with e.g. "0(String input..."),
    extract:
      - N (the digit right after "calc")
      - operation (the method called on "val", e.g. subtract, xor, multiply, etc.)
      - value (the numeric literal inside new BigInteger)
      - second_argument (the second argument to calc; may include "pos +" if present)
    """
    # Get N: assume the block begins with something like "0(String input, int pos)"
    header = func_block.split("(", 1)[0].strip()
    N = header  # e.g. "0" or "1", etc.

    # Find the operation on val.
    op_marker = "val."
    op_index = func_block.find(op_marker)
    if op_index == -1:
        operation = None
    else:
        # The operation name is after "val." until the next "("
        op_start = op_index + len(op_marker)
        op_end = func_block.find("(", op_start)
        operation = func_block[op_start:op_end].strip()

    # Extract the number inside new BigInteger for the operation.
    bigint_marker = "new BigInteger("
    bigint_index = func_block.find(bigint_marker, op_index)
    if bigint_index == -1:
        value = None
    else:
        # Find the first quoted string after the marker.
        quote_start = func_block.find('"', bigint_index)
        quote_end = func_block.find('"', quote_start + 1)
        value = func_block[quote_start + 1 : quote_end]

    # Extract second argument from the calc() call.
    args = extract_calc_call_arguments(func_block)
    second_argument = args[1] if len(args) >= 2 else None

    return {
        "N": N,
        "operation": operation,
        "value": value,
        "second_argument": second_argument,
    }

def effective_second_argument(obj):
    """Compute the effective second_argument:
    - If it starts with 'pos +', then effective value = int(N) + (number after 'pos +')
    - Otherwise, just convert the second_argument to an integer.
    """
    sec_arg = obj["second_argument"]
    if sec_arg.startswith("pos +"):
        return int(obj["N"]) + int(sec_arg.split("+")[1].strip())
    else:
        return int(sec_arg)

    from z3 import BitVec, BitVecVal, simplify

def simplify_chain(chain):
    """
    Remove cancelling operations from the chain.
    For now we implement cancellation for:
      - XOR: two consecutive XOR operations with the same value cancel each other.
      - Add/Subtract: an add immediately following a subtract with the same value cancels (and vice versa).
    (More complex cancellation could be implemented if needed.)
    """
    simplified = []
    for op in chain:
        # If there is a previous op, check if it cancels with the current one.
        if simplified:
            prev = simplified[-1]
            # XOR cancellation: a ^ a cancels.
            if op["operation"] == "xor" and prev["operation"] == "xor":
                if int(op["value"]) == int(prev["value"]):
                    simplified.pop()
                    continue
            # Add/Subtract cancellation:
            if (prev["operation"] == "subtract" and op["operation"] == "add") or (
                prev["operation"] == "add" and op["operation"] == "subtract"
            ):
                if int(prev["value"]) == int(op["value"]):
                    simplified.pop()
                    continue
        simplified.append(op)
    return simplified

def simplify_chain_mul_add_div(chain):
    """
    Look for a pattern in the chain where three consecutive operations occur:
      1. A "multiply" with value X.
      2. An "add" with value V.
      3. A "divide" with value X.

    Provided that V is divisible by X, this pattern is equivalent to just an "add" of (V//X).
    The resulting operation uses the "N" and "second_argument" of the add operation.
    """
    simplified = []
    i = 0
    while i   x = target + const_val
    x = target + const_val
elif op_type == "add":
    # Equation: x + const_val = target  =>  x = target - const_val
    x = target - const_val
elif op_type == "mul":
    # Equation: x * const_val = target  =>  x = target / const_val (must be integer)
    if target % const_val != 0:
        raise ValueError(
            "No integer solution: target is not divisible by the multiplier"
        )
    x = target // const_val
elif op_type == "div":
    # Equation: x / const_val = target  =>  x = target * const_val
    x = target * const_val
else:
    raise ValueError("Unsupported operation: " + op_type)

assert (
    x
    == 6036484293797524118214696477123119962732168204788163459286669969312814709765272252904636681889927242
)

from Crypto.Util.number import long_to_bytes

x_bytes = long_to_bytes(x)

# The key to XOR with.
key = "you_really_think_this_is_the_flag_huh_????"
key_bytes = key.encode("ascii")

# XOR each byte of x_bytes with the corresponding byte of the key (cycling the key).
result_bytes = bytes(b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(x_bytes))

flag = result_bytes.decode("ascii")
print("Flag: ", flag)

assert flag == "recursion_through_ffi_calls_to_confuse_you"
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TCP1P/TCP1P-CTF-Special-Ramadhan-2025`
- Path: `Reverse/ffiishy/solver/solve.py`
- Commit: `3f9c899e896c517ff981599e894aee0ce3a11d75`
- URL: https://github.com/TCP1P/TCP1P-CTF-Special-Ramadhan-2025/blob/3f9c899e896c517ff981599e894aee0ce3a11d75/Reverse/ffiishy/solver/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

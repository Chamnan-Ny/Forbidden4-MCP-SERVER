# CST - pwnable challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-119F2C51F8A64CD8`
> Repository: pwning/public-writeup
> Original path: codegate2023/cst/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2023/cst/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Codegate 2023
**Difficulty:** 

## Description

We are given an C++ x86\_64 Linux binary (with no PIE) that appears to be a custom C compiler frontend built on LLVM. The binary is run via a provided python wrapper which writes reads source code from us, verifies that it doesn't contain any '#' characters (i.e. no C preprocessor directives - note that trigraphs were also disabled), and runs the compiler frontend on it, sending back its stderr and stdout.

## Concept

We are given an C++ x86\_64 Linux binary (with no PIE) that appears to be a custom C compiler frontend built on LLVM. The binary is run via a provided python wrapper which writes reads source code from us, verifies that it doesn't contain any '#' characters (i.e. no C preprocessor directives - note that trigraphs were also disabled), and runs the compiler frontend on it, sending back its stderr and stdout.

## Objective

Reproduce the documented solution for CST - pwnable challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing
- Reversing (command 2)
- Reversing (command 3)

## Tools

python, strings

## Phases

### analysis: Reversing

When run on a C program, the binary dumps some information about its functions, as well as constucts such as for/while loops, if statements, and switch statements. Searching for references to those strings in the binary, we see that the binary contains a custom AST visitor class, MyASTVisitor. This class builds up some objects tracking the C constructs which are dumped. Reversing those functions, we recover the following class layout/methods for those objects: The notation field imediately stand

```cpp
class Block {
 public:
  virtual Block* clone();
  virtual void dump();
  virtual std::string getType() { return type; }
  virtual void setType(const std::string& new_type) { type = new_type; }
  virtual void setNotation(int size, const std::string& notation) {
    if (size  edges;
};

class WhileBlock : public Block {
 public:
  std::string condition;
};

// similar types for `FunctionBlock`, `ForBlock`, `IfBlock`,
// `SwitchBlock`, `CaseBlock`
```

**Expected:** we see that the binary contains a custom AST visitor class, MyASTVisitor.

### analysis: Reversing (command 2)

When run on a C program, the binary dumps some information about its functions, as well as constucts such as for/while loops, if statements, and switch statements. Searching for references to those strings in the binary, we see that the binary contains a custom AST visitor class, MyASTVisitor. This class builds up some objects tracking the C constructs which are dumped. Reversing those functions, we recover the following class layout/methods for those objects: The notation field imediately stand

```cpp
void MyASTVisitor::VisitWhileStmt(WhileStmt* while_stmt) {
  WhileBlock *while_block = new WhileBlock(/*type=*/"WhileBlock",
                                           /*notation=*/"");
  for (stmt : while_loop_body_statements) {
    ...
    if (call_expr = dyn_cast(expr)) {
      std::string callee_str = ...;  // name of function being called
      std::string args_str = ...;    // text of the arguments to the call
      if (callee_str == "annotation") {
        size_t length = arg_str.size();
        if (arg_str.front() == '"') {
          for (int i = 1; i setNotation(length, args_str);
      } else if (callee_str == "type" &&
                 args_str.size() setType(args_str);
      }
    }
    ...
  }
}
```

**Expected:** we see that the binary contains a custom AST visitor class, MyASTVisitor.

### analysis: Reversing (command 3)

When run on a C program, the binary dumps some information about its functions, as well as constucts such as for/while loops, if statements, and switch statements. Searching for references to those strings in the binary, we see that the binary contains a custom AST visitor class, MyASTVisitor. This class builds up some objects tracking the C constructs which are dumped. Reversing those functions, we recover the following class layout/methods for those objects: The notation field imediately stand

```c
void test() {
  while (1) {
    annotation("""AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA");
  }
}
```

**Expected:** we see that the binary contains a custom AST visitor class, MyASTVisitor.

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2023/cst/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2023/cst/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

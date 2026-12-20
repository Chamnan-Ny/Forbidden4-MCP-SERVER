# Rules and Grammars

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D798F2A07FBCEE74`
> Repository: qwaz/solved-hacking-problem
> Original path: GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Rules-and-Grammars.md
> Source: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Rules-and-Grammars.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** GoogleCTF
**Difficulty:** 

## Description

Combining Existing Rules Toy S-Expression Grammar Creating New Rules Simple Rules Complex Rules

## Concept

Combining Existing Rules Toy S-Expression Grammar Creating New Rules Simple Rules Complex Rules

## Objective

Reproduce the documented solution for Rules and Grammars and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Combining Existing Rules
- Combining Existing Rules (command 2)
- Toy S-Expression Grammar
- Simple Rules

## Tools

file

## Phases

### analysis: Combining Existing Rules

Combining existing rules is by far the more frequent way of creating new rules. Here is an example that shows how existing rules are combined into a new rule through inheritance: It defines a new rule named integer that is a sequence of two parts, an optional character that can be one of + or -, followed by a non-empty repetition of a digit. Using inheritance in this way incurs no run-time penalty. See the Rule Reference for a complete list of all rules and combinators included with the PEGTL. R

Documented artifact:
using namespace tao::pegtl;

struct integer
   : seq >,  // ('+'/'-')?
        plus            // digit+
     > {};

**Expected:** shows how existing rules are combined into a new rule through inheritance: It defines a new rule named integer that is a sequence of two parts, an optional character that can be one of + or -, followed by a non-empty repetition of a digit.

### analysis: Combining Existing Rules (command 2)

Combining existing rules is by far the more frequent way of creating new rules. Here is an example that shows how existing rules are combined into a new rule through inheritance: It defines a new rule named integer that is a sequence of two parts, an optional character that can be one of + or -, followed by a non-empty repetition of a digit. Using inheritance in this way incurs no run-time penalty. See the Rule Reference for a complete list of all rules and combinators included with the PEGTL. R

Documented artifact:
struct number
   : tao::pegtl::plus {};

struct addition;  // Forward declaration to break the cyclic dependency.

struct bracket
   : tao::pegtl::if_must, addition, tao::pegtl::one > {};

struct atomic
   : tao::pegtl::sor {};

struct addition
   : tao::pegtl::list > {};

**Expected:** shows how existing rules are combined into a new rule through inheritance: It defines a new rule named integer that is a sequence of two parts, an optional character that can be one of + or -, followed by a non-empty repetition of a digit.

### analysis: Toy S-Expression Grammar

To give another example of what a small real-world grammar might look like, below is the grammar for a toy-version of S-expressions. It only supports proper lists, symbols, comments and numbers. Numbers are non-empty sequences of ASCII digits. The rule named file is the intended top-level rule of the grammar, i.e. the rule that is supplied as template argument to the parse() function in order to start a parsing run with this grammar. In order to let a parsing run do more than verify whether an i

Documented artifact:
using namespace tao::pegtl;

struct line_comment
   : until {};

struct list;

struct list_comment
   : if_must, disable > > {};

struct comment
   : if_must, sor > {};

struct nothing
   : sor {};

struct number
   : plus {};

struct symbol
   : identifier {};

struct atom
   : sor {};

struct anything;

struct list
   : if_must, until, anything > > {};

struct something
   : sor {};

struct anything
   : sor {};

struct file
   : until {};

### analysis: Simple Rules

In the simplified rule, the match()-function is called with a single argument, the input. All rules' match()-method return a bool to indicate success or (local) failure. Rules with the simplified interface are called without the states as arguments. Here is an excerpt from the included example program src/example/pegtl/modulus_match.cpp that shows a simple custom rule. The - slightly artificial - rule my_rule uses three important input methods, 1. first size() to check whether the input is not e

Documented artifact:
struct simple_rule
{
   template
   static bool match( Input& in ) { ... }
};

**Expected:** return a bool to indicate success or (local) failure.

### analysis: Simple Rules (command 2)

In the simplified rule, the match()-function is called with a single argument, the input. All rules' match()-method return a bool to indicate success or (local) failure. Rules with the simplified interface are called without the states as arguments. Here is an excerpt from the included example program src/example/pegtl/modulus_match.cpp that shows a simple custom rule. The - slightly artificial - rule my_rule uses three important input methods, 1. first size() to check whether the input is not e

Documented artifact:
namespace modulus
{
   template
   struct my_rule
   {
      static_assert( M > 1, "Modulus must be greater than 1" );
      static_assert( R 
      static bool match( Input& in )
      {
         if( ! in.empty() ) {
            if( ( ( *in.begin() ) % M ) == R ) {
               in.bump( 1 );
               return true;
            }
         }
         return false;
      }
   };

   struct grammar
      : tao::pegtl::until > {};

}  // namespace modulus

int main( int argc, char* argv[] )
{
   if( argc > 1 ) {
      tao::pegtl::argv_input<> in( argv, 1 );
      tao::pegtl::parse( in );
   }
   return 0;
}

**Expected:** return a bool to indicate success or (local) failure.

### analysis: Complex Rules

The complex calling convention gives a rule's match()-method access to "everything", i.e. some modes, the action and control classes, and all state arguments. All of these parameters are required for custom rules that need to themselves call other rules for matching. The match()-method in a complex rule takes the following form.

**Expected:** struct complex_rule
{
   // Optional; explained in the section on Grammar Analysis:
   using analyze_t = ...;

   template class Action,
             template class Control,
             typename Input,
             typename... States >
   static bool match( Input& in, States&&... )
   { ... }
};

### analysis: Modes

The apply_mode can take the value apply_mode::ACTION or apply_mode::NOTHING, depending on whether actions are currently enabled or disabled. Most custom parsing rules will either ignore, or pass on the apply_mode unchanged; usually only the control interprets the apply_mode. The rewind_mode can take the value rewind_mode::ACTIVE, rewind_mode::REQUIRED or rewind_mode::DONTCARE. When M is rewind_mode::REQUIRED, the custom rule's match()-implementation must, on local failure, rewind the input to wh

Documented artifact:
template
struct seq
{
    template class Action,
              template class Control,
              typename Input,
              typename... States >
    static bool match( Input& in, States&&... st )
    {
       auto m = in.template mark();
       using m_t = decltype( m );
       return m( rule_conjunction::template
                 match( in, st... ) );
    }
};

**Expected:** return value of false from the match()-function, to global failure, an exception) the rewind_mode is DONTCARE.

**Fallback:** When M is rewind_mode::REQUIRED, the custom rule's match()-implementation must, on local failure, rewind the input to where it (the input) was when it (the match()-function) was first called.

### analysis: Example

The following excerpt from the included example program src/example/pegtl/dynamic_match.cpp shows a complex custom rule that itself makes use of a state argument. This is necessary to cleanly implement dynamic matching, i.e. where a (set of) string(s) that a rule is intended to match depends on some run-time data structure rather than some compile-time type (the latter of which includes all template arguments). The aim is to parse a kind of *long string literal*, an arbitrary string literal that

Documented artifact:
namespace dynamic
{
   struct long_literal_id
      : tao::pegtl::plus > {};

   struct long_literal_open
      : tao::pegtl::seq,
                         long_literal_id,
                         tao::pegtl::one > {};

**Expected:** shows a complex custom rule that itself makes use of a state argument.

### analysis: Example (command 2)

The following excerpt from the included example program src/example/pegtl/dynamic_match.cpp shows a complex custom rule that itself makes use of a state argument. This is necessary to cleanly implement dynamic matching, i.e. where a (set of) string(s) that a rule is intended to match depends on some run-time data structure rather than some compile-time type (the latter of which includes all template arguments). The aim is to parse a kind of *long string literal*, an arbitrary string literal that

Documented artifact:
template
   struct action
      : tao::pegtl::nothing {};

   template<>
   struct action
   {
      template
      static void apply( const Input& in,
                         std::string& id,
                         const std::string& )
      {
         id = in.string();
      }
   };

**Expected:** shows a complex custom rule that itself makes use of a state argument.

### analysis: Example (command 3)

The following excerpt from the included example program src/example/pegtl/dynamic_match.cpp shows a complex custom rule that itself makes use of a state argument. This is necessary to cleanly implement dynamic matching, i.e. where a (set of) string(s) that a rule is intended to match depends on some run-time data structure rather than some compile-time type (the latter of which includes all template arguments). The aim is to parse a kind of *long string literal*, an arbitrary string literal that

Documented artifact:
struct long_literal_close
      : tao::pegtl::seq,
                         long_literal_mark,
                         tao::pegtl::one > {};

**Expected:** shows a complex custom rule that itself makes use of a state argument.

## Source

- Repository: `qwaz/solved-hacking-problem`
- Path: `GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Rules-and-Grammars.md`
- Commit: `8de44f41759a4a87c3603258f72c932c6dee9483`
- URL: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Rules-and-Grammars.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# Actions and States

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-237F85FDF52FC512`
> Repository: qwaz/solved-hacking-problem
> Original path: GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Actions-and-States.md
> Source: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Actions-and-States.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** GoogleCTF
**Difficulty:** 

## Description

Actions Apply0 Apply States Action Specialisation Changing Actions Changing State No Switching Intrusive Switching External Switching Legacy Actions

## Concept

Actions Apply0 Apply States Action Specialisation Changing Actions Changing State No Switching Intrusive Switching External Switching Legacy Actions

## Objective

Reproduce the documented solution for Actions and States and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Actions
- Apply0
- Apply
- Apply (command 2)

## Phases

### analysis: Actions

Actions are implemented as static apply() or apply0()-method of specialisations of custom class templates (which is not quite as difficult as it sounds). First the default- or base-case of the action class template has to be defined: Inheriting from tao::pegtl::nothing indicates to the PEGTL that no action is attached to Rule, i.e. that no apply() or apply0()-method should be called for successful matches of Rule. To attach an action to Rule, this class template has to be specialised for Rule wi

Documented artifact:
template
struct my_actions
   : tao::pegtl::nothing {};

**Expected:** returns void or bool.

### analysis: Apply0

In cases where the matched part of the input is not required, an action method named apply0() is implemented. This allows for some optimisations compared to the apply() method which receives the matched input as first argument. When the return type is bool, the action can determine whether matching the rule to which it was attached, and which already returned with success, should be retro-actively considered a (local) failure. For the overall parsing run, there is no difference between a rule or

Documented artifact:
template<>
struct my_actions >
{
   static void apply0( /* all the states */ )
   {
      // Called whenever a call to tao::pegtl::plus
      // in the grammar succeeds.
   }

   // OR ALTERNATIVELY

   static bool apply0( /* all the states */ )
   {
      // Called whenever a call to tao::pegtl::plus
      // in the grammar succeeds.
      return // see below
   }
}

**Expected:** return type is bool, the action can determine whether matching the rule to which it was attached, and which already returned with success, should be retro-actively considered a (local) failure.

### analysis: Apply

When the action method is called apply(), it receives a const-reference to an instance of an input class as first argument. The exact type of the input class passed to an action's apply()-method is not specified. It is currently best practice to "template over" the type of the input as shown above. Actions can then assume that the input provides (at least) the following members. The Input template parameter is set to the class of the input used at the point in the parsing run where the action is

Documented artifact:
template<>
struct my_actions >
{
   template
   static void apply( const Input& in, /* all the states */ )
   {
      // Called whenever a call to tao::pegtl::plus
      // in the grammar succeeds. The argument named 'in' represents the
      // matched part of the input.
   }

   // OR ALTERNATIVELY

   template
   static bool apply( const Input& in, /* all the states */ )
   {
      // Called whenever a call to tao::pegtl::plus
      // in the grammar succeeds. The argument named 'in' represents the
      // matched part of the input.
      return // see description for apply0() above
   }
}

**Expected:** shown above.

### analysis: Apply (command 2)

When the action method is called apply(), it receives a const-reference to an instance of an input class as first argument. The exact type of the input class passed to an action's apply()-method is not specified. It is currently best practice to "template over" the type of the input as shown above. Actions can then assume that the input provides (at least) the following members. The Input template parameter is set to the class of the input used at the point in the parsing run where the action is

```c++
template
class action_input
{
public:
   using input_t = Input;
   using iterator_t = typename Input::iterator_t;

   bool empty() const noexcept;
   std::size_t size() const noexcept;

   const char* begin() const noexcept;  // Non-owning pointer!
   const char* end() const noexcept;  // Non-owning pointer!

   std::string string() const;  // { return std::string( begin(), end() ); }

   char peek_char( const std::size_t offset = 0 ) const noexcept;   // { return begin()[ offset ]; }
   unsigned char peek_byte( const std::size_t offset = 0 ) const noexcept;  // As above with cast.

   pegtl::position position() const noexcept;  // Not efficient with LAZY inputs.

   const Input& input() const noexcept;  // The input from the parsing run.

   const iterator_t& iterator() const noexcept;
};
```

**Expected:** shown above.

### analysis: States

In most applications, the actions also need some kind of data or user-defined (parser/action) *state* to operate on. Since the apply() and apply0()-methods are static, they do not have an instance of the class of which they are a member function available for this purpose. Therefore the *state(s)* are an arbitrary collection of objects that are passed by the user as additional arguments to the parse()-function that starts a parsing run, and then passed by the PEGTL as additional arguments to all

Documented artifact:
template<> struct my_actions >
{
   template
   static void apply( const Input& in,
                      std::vector& digit_strings )
   {
      digit_strings.push_back( in.string() );
   }
}

### analysis: States (command 2)

In most applications, the actions also need some kind of data or user-defined (parser/action) *state* to operate on. Since the apply() and apply0()-methods are static, they do not have an instance of the class of which they are a member function available for this purpose. Therefore the *state(s)* are an arbitrary collection of objects that are passed by the user as additional arguments to the parse()-function that starts a parsing run, and then passed by the PEGTL as additional arguments to all

Documented artifact:
const std::string parsed_data = ...;
std::vector digit_strings;

tao::pegtl::memory_input<> in( parsed_data, "data-source-name" );
tao::pegtl::parse( in, digit_strings );

### analysis: Action Specialisation

The rule class for which the action class template is specialised *must* exactly match how the rule is defined and referenced in the grammar. For example given the rule an action class template can be specialised for foo or for tao::pegtl::one, but *not* for tao::pegtl::plus > because that is not the rule class name whose match()-method is called. (The method is called on class foo, which happens to inherit match() from tao::pegtl::plus >, however base classes are not taken into consideration by

Documented artifact:
struct foo : tao::pegtl::plus > {};

### analysis: Action Specialisation (command 2)

The rule class for which the action class template is specialised *must* exactly match how the rule is defined and referenced in the grammar. For example given the rule an action class template can be specialised for foo or for tao::pegtl::one, but *not* for tao::pegtl::plus > because that is not the rule class name whose match()-method is called. (The method is called on class foo, which happens to inherit match() from tao::pegtl::plus >, however base classes are not taken into consideration by

Documented artifact:
tao::pegtl::parse( ... );

### analysis: Changing Actions

Within a grammar, the action class template can be changed, enabled or disabled using the action<>, enable<> and disable<> rules. The following two lines effectively do the same thing, namely parse with my_grammar as top-level parsing rule without invoking actions (unless actions are enabled again somewhere within the grammar). Similarly the following two lines both start parsing my_grammar with my_actions (again with the caveat that something might change somewhere in the grammar). In other wor

Documented artifact:
tao::pegtl::parse( ... );
tao::pegtl::parse, my_actions >( ... );

### analysis: Changing Actions (command 2)

Within a grammar, the action class template can be changed, enabled or disabled using the action<>, enable<> and disable<> rules. The following two lines effectively do the same thing, namely parse with my_grammar as top-level parsing rule without invoking actions (unless actions are enabled again somewhere within the grammar). Similarly the following two lines both start parsing my_grammar with my_actions (again with the caveat that something might change somewhere in the grammar). In other wor

Documented artifact:
tao::pegtl::parse( ... );
tao::pegtl::parse >( ... );

### analysis: Changing Actions (command 3)

Within a grammar, the action class template can be changed, enabled or disabled using the action<>, enable<> and disable<> rules. The following two lines effectively do the same thing, namely parse with my_grammar as top-level parsing rule without invoking actions (unless actions are enabled again somewhere within the grammar). Similarly the following two lines both start parsing my_grammar with my_actions (again with the caveat that something might change somewhere in the grammar). In other wor

Documented artifact:
struct comment
   : tao::pegtl::seq, tao::pegtl::disable > {};

## Source

- Repository: `qwaz/solved-hacking-problem`
- Path: `GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Actions-and-States.md`
- Commit: `8de44f41759a4a87c3603258f72c932c6dee9483`
- URL: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Actions-and-States.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

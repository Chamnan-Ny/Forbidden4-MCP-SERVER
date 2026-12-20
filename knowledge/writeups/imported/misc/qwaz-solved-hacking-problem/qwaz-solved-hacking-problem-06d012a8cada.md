# Inputs and Parsing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8071BD9B3E946777`
> Repository: qwaz/solved-hacking-problem
> Original path: GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Inputs-and-Parsing.md
> Source: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Inputs-and-Parsing.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** GoogleCTF
**Difficulty:** 

## Description

Tracking Mode Line Ending Source File Input Memory Input String Input Stream Inputs Argument Input Parse Function Nested Parsing Incremental Input Grammars and Buffering Custom Data Sources

## Concept

Tracking Mode Line Ending Source File Input Memory Input String Input Stream Inputs Argument Input Parse Function Nested Parsing Incremental Input Grammars and Buffering Custom Data Sources

## Objective

Reproduce the documented solution for Inputs and Parsing and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- File Input
- Memory Input
- String Input
- Stream Inputs

## Tools

file

## Phases

### analysis: File Input

The classes file_input<>, read_input<> and, on supported platforms, mmap_input<>, can be used to parse the contents of a file. read_input<> uses C "stdio" facilities to read the file. mmap_input<> uses mmap(2) and is available on POSIX compliant systems. file_input<> is a type alias for mmap_input<> when available, and read_input<> otherwise. All file input classes take a single argument, the filename, which can be supplied as std::string or const char*. They immediately make available the compl

Documented artifact:
template
struct read_input
{
   explicit read_input( const char* filename );
   explicit read_input( const std::string& filename );
};

template
struct mmap_input  // Only on POSIX compliant systems.
{
   explicit mmap_input( const char* filename );
   explicit mmap_input( const std::string& filename );
};

template
using file_input = mmap_input;  // Or read_input when no mmap_input available.

**Expected:** shown.

### analysis: Memory Input

The class memory_input<> can be used to parse existing contiguous blocks of memory like the contents of a std::string. The input neither copies the data nor takes ownership, it only keeps pointers. The various constructors accept the to-be-parsed data and the source in different formats. The constructors that only takes a const char* begin for the data uses std::strlen() to determine the length. It will therefore *only* work correctly with data that is terminated with a 0-byte (and does not cont

```c++
template
class memory_input
{
   template
   memory_input( const internal::iterator& iter, const char* end, T&& source ) noexcept(...);

   template
   memory_input( const char* begin, const char* end, T&& source ) noexcept(...);

   template
   memory_input( const char* begin, const std::size_t size, T&& source ) noexcept(...);

   template
   memory_input( const std::string& string, T&& source ) noexcept(...);

   template
   memory_input( const char* begin, T&& source ) noexcept(...);

   template
   memory_input( const char* begin, const char* end, T&& source,
                 const std::size_t byte, const std::size_t line, const std::size_t byte_in_line ) noexcept(...);
};
```

**Expected:** shown.

### analysis: String Input

The class string_input<> can also be used to parse a std::string. Unlike class memory_input<>, this class stores a copied (or moved) version of the data for which it takes ownership. Note that the implementation of the constructors is different than shown. They should be used "as if" this was the actual signature.

```c++
template
class string_input
{
   template
   string_input( V&& data, T&& source ) noexcept(...);

   template
   string_input( V&& data, T&& source,
                 const std::size_t byte, const std::size_t line, const std::size_t byte_in_line ) noexcept(...);
};
```

**Expected:** shown.

### analysis: Stream Inputs

The classes cstream_input<> and istream_input<> can be used to parse data from C-streams (std::FILE*) and C++-streams (std::istream), respectively. Unlike the file inputs above, they internally use buffer_input<> and therefore do *not* read the complete stream upon construction. They all have a single constructor that takes a stream, the maximum buffer size, and the name of the source. Note that these classes only keep a pointer/reference to the stream and do not take ownership; in particular cs

Documented artifact:
template
struct cstream_input
{
   cstream_input( std::FILE* stream, const std::size_t maximum, const char* source );
   cstream_input( std::FILE* stream, const std::size_t maximum, const std::string& source );
};

template
struct istream_input
{
   istream_input( std::istream& stream, const std::size_t maximum, const char* source );
   istream_input( std::istream& stream, const std::size_t maximum, const std::string& source );
};

**Expected:** shown.

### analysis: Argument Input

The class argv_input<> can be used to parse a string passed from the command line. If no source is given, the source is set to "argv[N]" where N is the string representation of n. Note that the implementation of the constructors is different than shown. They should be used "as if" this was the actual signature.

```c++
template
class argv_input
{
   argv_input( char** argv, const std::size_t n );
   argv_input( char** argv, const std::size_t n, const char* source );
   argv_input( char** argv, const std::size_t n, const std::string& source );
};
```

**Expected:** shown.

### analysis: Parse Function

The parse functions accept the following template parameters and arguments: The Rule class represents the top-level parsing rule of the grammar and is mandatory. The Action<> class template is required to actually do something during a parsing run. The Control<> class template is only required for grammar debugging or some advanced uses. The States are the types of the objects that are passed to all actions and control hooks. Additionally, two enumeration values can be used to control the behavi

Documented artifact:
template class Action = nothing,
          template class Control = normal,
          apply_mode A = apply_mode::ACTION,
          rewind_mode M = rewind_mode::REQUIRED,
          typename Input,
          typename... States >
bool parse( Input& in,
            States&&... st );

**Expected:** return value of true, local failure*, a return value of false, global failure*, an exception of type tao::pegtl::parse_error, or any other exception thrown by the input class or an action method.

### analysis: Nested Parsing

Nested parsing refers to an (inner) parsing run that is performed "in the middle of" another (outer) parsing run, for example when one file "includes" another file. The difference to the regular tao::pegtl::parse() function is that tao::pegtl::parse_nested() takes care of adding to the std::vector of tao::pegtl::position objects in the exception class tao::pegtl::parse_error. This allows generating error messages of the form "error in file F1 line L1 included from file F2 line L2...". Calling pa

Documented artifact:
template class Action = nothing,
          template class Control = normal,
          apply_mode A = apply_mode::ACTION,
          rewind_mode M = rewind_mode::REQUIRED,
          typename Outer,
          typename Input,
          typename... States >
bool parse_nested( const Outer& oi,
                   Input& in,
                   States&&... st );

### analysis: Grammars and Buffering

A buffer is used to keep a portion of the input data in a contiguous memory block. The buffer is allocated at the begin of the parsing run with a user-supplied maximum size. The maximum buffer size usually depends on the grammar, the actions, and the input data. It must be chosen large enough to keep the data required for (a) any backtracking, and (b) all action invocations. The buffer is automatically filled by the parsing rules that require input data, however discarding data from the buffer i

```c++
namespace tao
{
   namespace pegtl
   {
      template
      class buffer_input
      {
         empty();
         size( const std::size_t amount );
         end( const std::size_t amount );
         ...
      };
   }
}
```

**Expected:** returned size(), and the distance from begin() to end(), can also be larger than the requested amount.

### analysis: Grammars and Buffering (command 2)

A buffer is used to keep a portion of the input data in a contiguous memory block. The buffer is allocated at the begin of the parsing run with a user-supplied maximum size. The maximum buffer size usually depends on the grammar, the actions, and the input data. It must be chosen large enough to keep the data required for (a) any backtracking, and (b) all action invocations. The buffer is automatically filled by the parsing rules that require input data, however discarding data from the buffer i

Documented artifact:
Buffer Memory Layout

B                   begin of buffer space
:
B + X               begin of unconsumed buffered data as per begin()
:
B + X + size( 0 )   end of unconsumed buffered data as per end( 0 )
:
B + maximum         end of buffer space

**Expected:** returned size(), and the distance from begin() to end(), can also be larger than the requested amount.

### exploitation: Custom Data Sources

The PEGTL contains a set of stream parser input classes that take care of everything (except discarding data from the buffer, see above) for certain data sources. In order to support other data sources, it is necessary to create a custom input class, usually by creating a suitable *reader* class that can be supplied as template argument to class tao::pegtl::buffer_input<>. The reader class can be anything that can be called like the following standard function wrapper: The arguments and return v

Documented artifact:
std::function

**Expected:** return value are similar to other read()-style functions: Attempt to read up to length bytes into the memory pointed to by buffer and return the number of bytes actually read.

## Source

- Repository: `qwaz/solved-hacking-problem`
- Path: `GoogleCTF/2020 Quals/threading/prob/simple_lang/PEGTL/doc/Inputs-and-Parsing.md`
- Commit: `8de44f41759a4a87c3603258f72c932c6dee9483`
- URL: https://github.com/qwaz/solved-hacking-problem/blob/8de44f41759a4a87c3603258f72c932c6dee9483/GoogleCTF/2020%20Quals/threading/prob/simple_lang/PEGTL/doc/Inputs-and-Parsing.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

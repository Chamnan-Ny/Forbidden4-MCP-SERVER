# formats

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-405CA376184785F3`
> Repository: pwning/plaidctf2014
> Original path: crypto/parlor/hash_extender/formats.c
> Source: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/crypto/parlor/hash_extender/formats.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** PlaidCTF 2014
**Difficulty:** 

## Description

I usually hate prototypes, but I want the array of function pointers at the
 * top so I don't really have a choice in this case.

## Concept

I usually hate prototypes, but I want the array of function pointers at the
 * top so I don't really have a choice in this case.

## Objective

Use the documented formats script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- formats
- crypto

## Tools

strings

## Phases

### analysis: Review the documented script

I usually hate prototypes, but I want the array of function pointers at the
 * top so I don't really have a choice in this case.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: formats

Run the documented formats script with challenge-specific values.

```c
#include 

#include "buffer.h"
#include "test.h"
#include "util.h"

#include "formats.h"

/* I usually hate prototypes, but I want the array of function pointers at the
 * top so I don't really have a choice in this case. */
static uint8_t *encode_none(uint8_t *data, uint64_t data_length, uint64_t *out_length);
static void     test_none(void);

static uint8_t *encode_raw(uint8_t *data, uint64_t data_length, uint64_t *out_length);
static uint8_t *decode_raw(uint8_t *data, uint64_t data_length, uint64_t *out_length);
static void     test_raw(void);

static uint8_t *encode_html(uint8_t *data, uint64_t data_length, uint64_t *out_length);
static uint8_t *decode_html(uint8_t *data, uint64_t data_length, uint64_t *out_length);
static void     test_html(void);

static uint8_t *encode_html_pure(uint8_t *data, uint64_t data_length, uint64_t *out_length);
static void     test_html_pure(void);

static uint8_t *encode_hex(uint8_t *data, uint64_t data_length, uint64_t *out_length);
static uint8_t *decode_hex(uint8_t *data, uint64_t data_length, uint64_t *out_length);
static void     test_hex(void);

static uint8_t *encode_cstr(uint8_t *data, uint64_t data_length, uint64_t *out_length);
static uint8_t *decode_cstr(uint8_t *data, uint64_t data_length, uint64_t *out_length);
static void     test_cstr(void);

static uint8_t *encode_cstr_pure(uint8_t *data, uint64_t data_length, uint64_t *out_length);
static void     test_cstr_pure(void);

static uint8_t *encode_fancy(uint8_t *data, uint64_t data_length, uint64_t *out_length);
static void     test_fancy(void);

/* Define some types so we can stores function pointers. */
typedef uint8_t* (func_encoder)(uint8_t *data, uint64_t data_length, uint64_t *out_length);
typedef uint8_t* (func_decoder)(uint8_t *data, uint64_t data_length, uint64_t *out_length);
typedef void (func_test)(void);

/* This struct defines a format - the name, an encoder, decoder, and a test
 * routine. */
typedef struct {
  char *name;
  func_encoder *encoder;
  func_decoder *decoder;
  func_test *tester;
} format_t;

/* A list of format types. To add a new type, add the function to this list,
 * then to the two strings below. */
static format_t formats[] = {
  {"none",      encode_none,      NULL,        test_none},
  {"raw",       encode_raw,       decode_raw,  test_raw},
  {"hex",       encode_hex,       decode_hex,  test_hex},
  {"html",      encode_html,      decode_html, test_html},
  {"html-pure", encode_html_pure, NULL,        test_html_pure},
  {"cstr",      encode_cstr,      decode_cstr, test_cstr},
  {"cstr-pure", encode_cstr_pure, NULL,        test_cstr_pure},
  {"fancy",     encode_fancy,     NULL,        test_fancy},
  {0, 0, 0, 0}
};

const char *encode_formats = "none, raw, hex, html, html-pure, cstr, cstr-pure, fancy";
const char *decode_formats = "raw, hex, html, cstr";

/* A simple function to get the format by the name, rather than searching
 * manually in code every time. */
static format_t *format_get_by_name(char *name)
{
  int i;

  for(i = 0; formats[i].name; i++)
  {
    if(!strcmp(formats[i].name, name))
      return &formats[i];
  }
  return NULL;
}

bool format_exists(char *format_name)
{
  return format_get_by_name(format_name) != NULL;
}

uint8_t *format_encode(char *format_name, uint8_t *data, uint64_t data_length, uint64_t *out_length)
{
  format_t *format = format_get_by_name(format_name);

  if(format && format->encoder)
    return format->encoder(data, data_length, out_length);
  else
    return NULL;
}

uint8_t *format_decode(char *format_name, uint8_t *data, uint64_t data_length, uint64_t *out_length)
{
  format_t *format = format_get_by_name(format_name);

  if(format && format->decoder)
    return format->decoder(data, data_length, out_length);
  else
    return NULL;
}

/* Convert a single hex digit (encoded in ascii) at the start of 'hex' to the
 * actual value. */
static uint8_t hex_to_int(uint8_t *hex)
{
  /* These are defined as ints because cygwin. */
  int digit1 = hex[0];
  int digit2 = hex[1];

  return (uint8_t)
           ((isdigit(digit1) ? (digit1 - '0') : (tolower(digit1) - 'a' + 10))  0x7f) ? '.' : b)

/* Note: This function isn't tested, so be careful about messing around! */
static uint8_t *encode_fancy(uint8_t *data, uint64_t data_length, uint64_t *out_length)
{
  uint64_t i, j;
  buffer_t *b = buffer_create(BO_HOST);
  char tmp[64];

  for(i = 0; i  0)
      {
        sprintf(tmp, "   ");
        buffer_add_string(b, tmp);
        for(j = 16; j > 0; j--)
          buffer_add_int8(b, get_character_from_byte(data[i - j]));
      }
      sprintf(tmp, "\n%04X: ", (uint16_t)i);
      buffer_add_string(b, tmp);
    }

    sprintf(tmp, "%02X ", data[i]);
    buffer_add_string(b, tmp);
  }

  if((i % 16) == 0)
  {
    sprintf(tmp, "   ");
    buffer_add_string(b, tmp);
    for(j = 16; j > 0; j--)
      buffer_add_int8(b, get_character_from_byte(data[i - j]));
  }
  else
  {
    /* Add padding spaces. */
    for(i = data_length % 16; i < 17; i++)
      buffer_add_string(b, "   ");

    for(i = data_length - (data_length % 16); i < data_length; i++)
      buffer_add_int8(b, get_character_from_byte(data[i]));
  }

  sprintf(tmp, "\nLength: 0x%"PRIX64" (%"PRId64")\n", data_length, data_length);
  buffer_add_string(b, tmp);

  /* Null terminate the buffer. */
  buffer_add_int8(b, 0);

  return buffer_create_string_and_destroy(b, out_length);
}

void test_fancy(void)
{
  /* This is to UI-ey to test, not much we can do without just re-implementing
   * the entire thing. */
}

void format_test(void)
{
  int i;

  test_hex_to_int();

  for(i = 0; formats[i].name; i++)
  {
    if(formats[i].tester)
    {
      printf("Testing format %s...\n", formats[i].name);
      formats[i].tester();
    }
    else
    {
      fprintf(stderr, "WARNING: No test for format %s\n", formats[i].name);
    }
  }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `pwning/plaidctf2014`
- Path: `crypto/parlor/hash_extender/formats.c`
- Commit: `1bf225f52a6501dac74044b176df39538de34c43`
- URL: https://github.com/pwning/plaidctf2014/blob/1bf225f52a6501dac74044b176df39538de34c43/crypto/parlor/hash_extender/formats.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# getflag3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-963C24FF0586C01D`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/不太分布式的软总线/src/src/getflag3.c
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/不太分布式的软总线/src/src/getflag3.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

define _GNU_SOURCE include  include  include  include  include  include  define DEST "cn.edu.ustc.lug.hack.FlagService" define OBJECT_PATH "/cn/edu/ustc/lug/hack/FlagService" define METHOD "GetFlag3" define INTERFACE "cn.edu.ustc.lug.hack.FlagService"

## Concept

define _GNU_SOURCE include  include  include  include  include  include  define DEST "cn.edu.ustc.lug.hack.FlagService" define OBJECT_PATH "/cn/edu/ustc/lug/hack/FlagService" define METHOD "GetFlag3" define INTERFACE "cn.edu.ustc.lug.hack.FlagService"

## Objective

Use the documented getflag3 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- getflag3
- miscellaneous

## Phases

### analysis: Review the documented script

define _GNU_SOURCE include  include  include  include  include  include  define DEST "cn.edu.ustc.lug.hack.FlagService" define OBJECT_PATH "/cn/edu/ustc/lug/hack/FlagService" define METHOD "GetFlag3" define INTERFACE "cn.edu.ustc.lug.hack.FlagService"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: getflag3

Run the documented getflag3 script with challenge-specific values.

```c
#define _GNU_SOURCE
#include 
#include 
#include 
#include 
#include 
#include 

#define DEST "cn.edu.ustc.lug.hack.FlagService"
#define OBJECT_PATH "/cn/edu/ustc/lug/hack/FlagService"
#define METHOD "GetFlag3"
#define INTERFACE "cn.edu.ustc.lug.hack.FlagService"

int main() {
  GError *error = NULL;
  GDBusConnection *connection;
  GVariant *result;

  connection = g_bus_get_sync(G_BUS_TYPE_SYSTEM, NULL, &error);
  if (!connection) {
    g_printerr("Failed to connect to the system bus: %s\n", error->message);
    g_error_free(error);
    return EXIT_FAILURE;
  }

  // Call the D-Bus method
  result = g_dbus_connection_call_sync(connection,
                                       DEST,        // destination
                                       OBJECT_PATH, // object path
                                       INTERFACE,   // interface name
                                       METHOD,      // method
                                       NULL,        // parameters
                                       NULL,        // expected return type
                                       G_DBUS_CALL_FLAGS_NONE,
                                       -1, // timeout (use default)
                                       NULL, &error);

  if (result) {
    g_print("Get result but I won't show you :)\n");
    g_variant_unref(result);
  } else {
    g_printerr("Error calling D-Bus method %s: %s\n", METHOD, error->message);
    g_error_free(error);
  }

  g_object_unref(connection);

  return EXIT_SUCCESS;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/不太分布式的软总线/src/src/getflag3.c`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/不太分布式的软总线/src/src/getflag3.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

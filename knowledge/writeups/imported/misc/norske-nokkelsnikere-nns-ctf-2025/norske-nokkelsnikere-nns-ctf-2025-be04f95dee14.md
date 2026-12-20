# flag store service

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8FFCD95EDA3C38E8`
> Repository: norske-nokkelsnikere/nns-ctf-2025
> Original path: challenges/misc/lesc/src/lesc/src/flag_store_service.c
> Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/misc/lesc/src/lesc/src/flag_store_service.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Nns CTF 2025
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include

## Concept

include  include  include  include  include  include  include  include

## Objective

Use the documented flag store service script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- flag store service
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: flag store service

Run the documented flag store service script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#include 

LOG_MODULE_REGISTER(FLAG, LOG_LEVEL_DBG);

static struct bt_uuid_128 flag_store_service_uuid = BT_UUID_INIT_128(0x8d, 0xc9, 0x65, 0x16, 0x53, 0xe7, 0x72, 0x93, 0x5, 0x2a, 0x17, 0x24, 0x00, 0x14, 0x00, 0x00);
static struct bt_uuid_128 flag_characteristic_uuid = BT_UUID_INIT_128(0x8d, 0xc9, 0x65, 0x16, 0x53, 0xe7, 0x72, 0x93, 0x5, 0x2a, 0x17, 0x24, 0x01, 0x14, 0x00, 0x00);

static ssize_t flag_read(struct bt_conn* conn, const struct bt_gatt_attr* attr, void* buf, uint16_t len, uint16_t offset);

// Flag is stored in main core
const char* flag = (const char*)(0x35d8);

BT_GATT_SERVICE_DEFINE(flag_store_service, BT_GATT_PRIMARY_SERVICE(&flag_store_service_uuid),
                       BT_GATT_CHARACTERISTIC(&flag_characteristic_uuid.uuid, BT_GATT_CHRC_READ, BT_GATT_PERM_READ_AUTHEN | BT_GATT_PERM_READ_LESC, flag_read, NULL, NULL)
);

static ssize_t flag_read(struct bt_conn* conn, const struct bt_gatt_attr* attr, void* buf, uint16_t len, uint16_t offset)
{
    return bt_gatt_attr_read(conn, attr, buf, len, offset, flag, strlen(flag));
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `norske-nokkelsnikere/nns-ctf-2025`
- Path: `challenges/misc/lesc/src/lesc/src/flag_store_service.c`
- Commit: `809215777309f17e658dcace45992410ed3f9883`
- URL: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/misc/lesc/src/lesc/src/flag_store_service.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

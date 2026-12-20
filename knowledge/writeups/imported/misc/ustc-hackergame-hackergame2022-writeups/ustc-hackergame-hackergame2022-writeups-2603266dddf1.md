# firmware

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-523225567D9F6E88`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/《关于 RoboGame 的轮子永远调不准速度这件事》/src/chip/firmware/firmware.c
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/《关于%20RoboGame%20的轮子永远调不准速度这件事》/src/chip/firmware/firmware.c
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  ifndef NULL define NULL ((void*)0) endif

## Concept

include  include  ifndef NULL define NULL ((void*)0) endif

## Objective

Use the documented firmware script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- firmware
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  ifndef NULL define NULL ((void*)0) endif

**Expected:** The script's inputs and assumptions match the target.

### exploitation: firmware

Run the documented firmware script with challenge-specific values.

```c
#include 
#include 

#ifndef NULL
#define NULL ((void*)0)
#endif

__sfr __at(0xf2) SERIAL_OUT_DATA;
__sfr __at(0xf3) SERIAL_OUT_READY;
__sfr __at(0xfa) SERIAL_IN_DATA;
__sfr __at(0xfb) SERIAL_IN_READY;

__sfr __at(0xe1) I2C_STATUS;
__sfr __at(0xe2) I2C_BUFFER_XRAM_LOW;
__sfr __at(0xe3) I2C_BUFFER_XRAM_HIGH;
__sfr __at(0xe4) I2C_BUFFER_SIZE;
__sfr __at(0xe6) I2C_ADDRESS;  // 7-bit address
__sfr __at(0xe7) I2C_READ_WRITE;

__sfr __at(0xff) POWEROFF;
__sfr __at(0xfe) POWERSAVE;

int8_t init_rand=7;
int8_t speedtb[8]={0x11,0x45,0x14,0x19,0x81,0x24,0x00,0x19};
int8_t rand(){
  init_rand+=1;
  init_rand&=7;
  return speedtb[init_rand];
}

void serial_print(const char *s) {
  while (*s) {
    while (!SERIAL_OUT_READY);
    SERIAL_OUT_DATA = *s++;
  }
}

int8_t i2c_write(int8_t port, uint8_t req_len, __xdata uint8_t *buf) {
  while (I2C_STATUS == 1) {
    POWERSAVE = 1;  // Enter power save mode for a few milliseconds.
  }

  I2C_BUFFER_XRAM_LOW = (uint8_t)(uint16_t)buf;
  I2C_BUFFER_XRAM_HIGH = (uint8_t)((uint16_t)buf >> 8);
  I2C_BUFFER_SIZE = req_len;
  I2C_ADDRESS = port;

  I2C_READ_WRITE = 0;  // Start write.

  int8_t status;
  while ((status = I2C_STATUS) == 1) {
    POWERSAVE = 1;  // Enter power save mode for a few milliseconds.
  }

  return status;
}

int8_t i2c_read(int8_t port, uint8_t req_len, __xdata uint8_t *buf) {
  while (I2C_STATUS == 1) {
    POWERSAVE = 1;  // Enter power save mode for a few milliseconds.
  }

  I2C_BUFFER_XRAM_LOW = (uint8_t)(uint16_t)buf;
  I2C_BUFFER_XRAM_HIGH = (uint8_t)((uint16_t)buf >> 8);
  I2C_BUFFER_SIZE = req_len;
  I2C_ADDRESS = port;

  I2C_READ_WRITE = 1;  // Start read.

  int8_t status;
  while ((status = I2C_STATUS) == 1) {
    POWERSAVE = 1;  // Enter power save mode for a few milliseconds.
  }

  return status;
}

const char *i2c_status_to_error(int8_t err) {
  switch (err) {
    case 0: return "i2c status: transaction completed / ready\n";
    case 1: return "i2c status: busy\n";
    case 2: return "i2c status: error - device not found\n";
    case 3: return "i2c status: error - device misbehaved\n";
  }

  return "i2c status: unknown error\n";
}

char serial_read_char(void) {
  while (1) {
    if (SERIAL_IN_READY) {
      return (char)SERIAL_IN_DATA;
    }

    POWERSAVE = 1;
  }
}

struct tokenizer_st {
  char *ptr;
  int replaced;
};

void tokenizer_init(struct tokenizer_st *t, char *str) {
  t->ptr = str;
  t->replaced = 0x7fff;
}

char *tokenizer_next(struct tokenizer_st *t) {
  if (t->replaced != 0x7fff) {
    *t->ptr = (char)t->replaced;
  }

  while (*t->ptr == ' ') {
    t->ptr++;
  }

  if (*t->ptr == '\0') {
    return NULL;
  }

  char *token_start = t->ptr;
  for (;;) {
    char ch = *t->ptr;
    if (ch != ' ' && ch != '\0') {
      t->ptr++;
      continue;
    }

    t->replaced = *t->ptr;
    *t->ptr = '\0';
    return token_start;
  }
}

uint8_t table[20]="0123456789ABCDEF";
void uint8_to_str(char *buf, uint8_t v) {
    *buf++=table[(v&0xf0)>>4];
    *buf++=table[v&0x0f];
    *buf=0;
}

uint8_t str_to_uint8(const char *s) {
  uint8_t v = 0;
  while (*s) {
    uint8_t digit = *s++ - '0';
    v = v * 10 + digit;
  }
  return v;
}

int8_t port_to_int8(char *port) {
  if (port[1]!=0&&port[1]!=' ') {
    //no more than 1 digit.
    return -1;
  }
  return (int8_t)str_to_uint8(port);
}

#define CMD_BUF_SZ 384
#define I2C_BUF_SZ 128
int main(void) {
  serial_print("INIT OK\n");

  static __xdata char cmd[CMD_BUF_SZ];
  static __xdata uint8_t i2c_buf[I2C_BUF_SZ],i2c_buf2[I2C_BUF_SZ];

  while (true) {
    serial_print("> ");

    int i;
    for (i = 0; i  I2C_BUF_SZ) {
      serial_print("-err: I2C request length incorrect\n");
      continue;
    }

    if (write) {
      for (uint8_t i = 0; i < req_len; i++) {
        p = tokenizer_next(&t);
        if (p == NULL) {
          break;
        }

        i2c_buf[i] = str_to_uint8(p);
        i2c_buf2[i] = rand();
      }

      int8_t ret = i2c_write(port, req_len, i2c_buf);
      i2c_write((port+1)%10,req_len,i2c_buf2);
      i2c_write((port+9)%10,req_len,i2c_buf2);
      serial_print(i2c_status_to_error(ret));
    } else {
      int8_t ret = i2c_read(port, req_len, i2c_buf);
      serial_print(i2c_status_to_error(ret));
      if(ret!=2)
        for (uint8_t i = 0; i < req_len; i++) {
          char num[4];
          uint8_to_str(num, i2c_buf[i]);
          serial_print(num);

          if ((i + 1) % 16 == 0 && i +1 != req_len) {
            serial_print("\n");
          } else {
            serial_print(" ");
          }
        }

      serial_print("\n-end\n");
    }
  }

  // Should never reach this place.
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/《关于 RoboGame 的轮子永远调不准速度这件事》/src/chip/firmware/firmware.c`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/《关于%20RoboGame%20的轮子永远调不准速度这件事》/src/chip/firmware/firmware.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

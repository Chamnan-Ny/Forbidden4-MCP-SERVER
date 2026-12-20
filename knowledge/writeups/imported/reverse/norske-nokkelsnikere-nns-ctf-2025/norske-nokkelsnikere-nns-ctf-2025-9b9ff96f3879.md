# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62B9E8731E0E4A6E`
> Repository: norske-nokkelsnikere/nns-ctf-2025
> Original path: challenges/rev/dsp/src/src/main.c
> Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/rev/dsp/src/src/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Nns CTF 2025
**Difficulty:** 

## Description

buffer size in bytes, not number of samples

## Concept

buffer size in bytes, not number of samples

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- reverse_engineering

## Phases

### analysis: Review the documented script

buffer size in bytes, not number of samples

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include 
#include 
#include "dsp.h"

#include 

LOG_MODULE_REGISTER(MAIN, LOG_LEVEL_DBG);

static const struct adc_dt_spec adc_channel = ADC_DT_SPEC_GET(DT_PATH(zephyr_user));
static const struct gpio_dt_spec flag_led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);

int main(void)
{
    if (!adc_is_ready_dt(&adc_channel)) {
        LOG_ERR("ADC controller devivce %s not ready", adc_channel.dev->name);
	    return -1;
    }

    int err = adc_channel_setup_dt(&adc_channel);
    if (err < 0) {
        LOG_ERR("Could not setup channel #%d (%d)", 0, err);
        return -1;
    }

    err = gpio_pin_configure_dt(&flag_led, GPIO_OUTPUT);
    if (err < 0) {
        LOG_ERR("Failed to init flag detection pin (%d)", err);
        return -1;
    }
	

    for (;;) {
        uint16_t flag_buffer[28];

        for (int i = 0; i < ARRAY_SIZE(flag_buffer); i++)
        {
            struct adc_sequence sequence = {
                .buffer = flag_buffer + i,
                /* buffer size in bytes, not number of samples */
                .buffer_size = sizeof(flag_buffer[0]),
                //Optional
                //.calibrate = true,
            };

            err = adc_read(adc_channel.dev, &sequence);
            if (err < 0) {
                LOG_ERR("Could not read (%d)", err);
                continue;
            }
        }

        bool flag = is_flag(flag_buffer, ARRAY_SIZE(flag_buffer));

        if (flag) {
            gpio_pin_set_dt(&flag_led, true);
        }
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `norske-nokkelsnikere/nns-ctf-2025`
- Path: `challenges/rev/dsp/src/src/main.c`
- Commit: `809215777309f17e658dcace45992410ed3f9883`
- URL: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/rev/dsp/src/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

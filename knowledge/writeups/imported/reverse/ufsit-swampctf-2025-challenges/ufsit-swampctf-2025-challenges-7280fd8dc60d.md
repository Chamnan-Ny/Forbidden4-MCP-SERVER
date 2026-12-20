# decoder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-76B9A5F3A1F58CE8`
> Repository: ufsit/SwampCTF-2025-Challenges
> Original path: rev/Wamp Audio/build/decoder.c
> Source: https://github.com/ufsit/SwampCTF-2025-Challenges/blob/c279baf433ddc9ebf417d5e086603aceba5b19b7/rev/Wamp%20Audio/build/decoder.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SwampCTF 2025 Challenges
**Difficulty:** 

## Description

include "tinywav.h" include  include  include  define NUM_CHANNELS 1 define SAMPLE_RATE 44100 define BLOCK_SIZE 1000

## Concept

include "tinywav.h" include  include  include  define NUM_CHANNELS 1 define SAMPLE_RATE 44100 define BLOCK_SIZE 1000

## Objective

Use the documented decoder script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- decoder
- reverse_engineering
- build

## Tools

file

## Phases

### analysis: Review the documented script

include "tinywav.h" include  include  include  define NUM_CHANNELS 1 define SAMPLE_RATE 44100 define BLOCK_SIZE 1000

**Expected:** The script's inputs and assumptions match the target.

### exploitation: decoder

Run the documented decoder script with challenge-specific values.

```c
#include "tinywav.h"

#include 
#include 
#include 

#define NUM_CHANNELS 1
#define SAMPLE_RATE 44100
#define BLOCK_SIZE 1000

typedef struct {
    uint8_t* data;   // Encoded data
    size_t length;   // Length of encoded data
} RLEData;

RLEData rle_encode_uint8(const uint8_t* input, size_t input_length) {
    RLEData result = {NULL, 0};

    if (input == NULL || input_length == 0) {
        return result;
    }

    // Worst case: no runs, so we need 2x space (count + value for each element)
    result.data = malloc(2 * input_length * sizeof(uint8_t));
    if (result.data == NULL) {
        return result;
    }

    size_t write_index = 0;
    uint8_t current = input[0];
    uint8_t count = 1;

    for (size_t i = 1; i  input.wav output.wamp");
        return 1;
    }

    TinyWav tw_write;
    int errcode = tinywav_open_write(&tw_write,
                                     NUM_CHANNELS,
                                     SAMPLE_RATE,
                                     TW_FLOAT32, // the output samples will be 32-bit floats. TW_INT16 is also supported
                                     TW_INLINE,  // the samples to be written will be assumed to be inlined in a single buffer.
// Other options include TW_INTERLEAVED and TW_SPLIT
                                     argv[2] // the output path
    );
    printf("error code %d\n", errcode);

    TinyWav tw;
    errcode = tinywav_open_read(&tw,
                                argv[1],
                                TW_SPLIT // the samples will be delivered by the read function in split format
    );

    printf("error code %d\n", errcode);

    int blocks = 0;

    for (int i = 0; i < tw.numFramesInHeader / BLOCK_SIZE; i++) {
        printf("blks %d\n", blocks);
        blocks++;
// samples are always provided in float32 format,
// regardless of file sample format
        float samples[NUM_CHANNELS * BLOCK_SIZE * 2];

// Split buffer requires pointers to channel buffers
        float *samplePtrs[NUM_CHANNELS];
        for (int j = 0; j < NUM_CHANNELS; ++j) {
            samplePtrs[j] = samples + j * BLOCK_SIZE;
        }

        tinywav_read_f(&tw, samplePtrs, BLOCK_SIZE * 2);

        //RLEData wam = rle_encode_uint8((uint8_t*)samples, NUM_CHANNELS * BLOCK_SIZE * sizeof(float));
        ssize_t out_len;
        uint8_t *data = rle_decode_uint8((uint8_t*)samples, NUM_CHANNELS * BLOCK_SIZE * sizeof(float) * 2, &out_len);

        //printf("RLE size %d\n", wam.length);

        tinywav_write_f(&tw_write, data, BLOCK_SIZE);

        free(data);

        for (int i = 0; i < 100; i++) {
            //printf("%f\n", samplePtrs[0][i]);
        }
    }

    tinywav_close_read(&tw);
    tinywav_close_write(&tw_write);

}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: build

Run the documented build script with challenge-specific values.

```c
#include "tinywav.h"

#include 
#include 
#include 

#define NUM_CHANNELS 1
#define SAMPLE_RATE 44100
#define BLOCK_SIZE 1000

typedef struct {
    uint8_t* data;   // Encoded data
    size_t length;   // Length of encoded data
} RLEData;

RLEData rle_encode_uint8(const uint8_t* input, size_t input_length) {
    RLEData result = {NULL, 0};

    if (input == NULL || input_length == 0) {
        return result;
    }

    // Worst case: no runs, so we need 2x space (count + value for each element)
    result.data = malloc(2 * input_length * sizeof(uint8_t));
    if (result.data == NULL) {
        return result;
    }

    size_t write_index = 0;
    uint8_t current = input[0];
    uint8_t count = 1;

    for (size_t i = 1; i < input_length; i++) {
        if (input[i] == current && count < 255) {
            // Continue current run
            count++;
        } else {
            // Write current run
            result.data[write_index++] = count;
            result.data[write_index++] = current;

            // Reset for new value
            current = input[i];
            count = 1;
        }
    }

    // Write the last run
    result.data[write_index++] = count;
    result.data[write_index++] = current;

    result.length = write_index;
    return result;
}

int main(int argc, char** argv) {

    if(argc == 1){
        puts("Wamp Audio Format\n"
             "./wamp input.wav output.wamp");
        return 1;
    }

    TinyWav tw_write;
    tinywav_open_write(&tw_write,
                                     NUM_CHANNELS,
                                     SAMPLE_RATE,
                                     TW_FLOAT32, // the output samples will be 32-bit floats. TW_INT16 is also supported
                                     TW_INLINE,  // the samples to be written will be assumed to be inlined in a single buffer.
// Other options include TW_INTERLEAVED and TW_SPLIT
                                     argv[2] // the output path
    );

    TinyWav tw;
    tinywav_open_read(&tw,
                                argv[1],
                                TW_SPLIT // the samples will be delivered by the read function in split format
    );

    //int blocks = 0;

    for (int i = 0; i < tw.numFramesInHeader / BLOCK_SIZE; i++) {
        //printf("blks %d\n", blocks);
        //blocks++;
// samples are always provided in float32 format,
// regardless of file sample format
        float samples[NUM_CHANNELS * BLOCK_SIZE * 2];

// Split buffer requires pointers to channel buffers
        float *samplePtrs[NUM_CHANNELS];
        for (int j = 0; j < NUM_CHANNELS; ++j) {
            samplePtrs[j] = samples + j * BLOCK_SIZE;
        }

        tinywav_read_f(&tw, samplePtrs, BLOCK_SIZE);

        RLEData wam = rle_encode_uint8((uint8_t*)samples, NUM_CHANNELS * BLOCK_SIZE * sizeof(float));
        //ssize_t out_len;
        //uint8_t *data = rle_decode_uint8((uint8_t*)samples, NUM_CHANNELS * BLOCK_SIZE * sizeof(float) * 2, &out_len);

        //printf("RLE size %d\n", wam.length);

        tinywav_write_f(&tw_write, wam.data, BLOCK_SIZE * 2);
        //tinywav_write_f(&tw_write, wam.data, (wam.length + (4-(wam.length % 4))) / 4 );

        free(wam.data);
    }

    tinywav_close_read(&tw);
    tinywav_close_write(&tw_write);

    puts("Audio done encoding!");

}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ufsit/SwampCTF-2025-Challenges`
- Path: `rev/Wamp Audio/build/decoder.c`
- Commit: `c279baf433ddc9ebf417d5e086603aceba5b19b7`
- URL: https://github.com/ufsit/SwampCTF-2025-Challenges/blob/c279baf433ddc9ebf417d5e086603aceba5b19b7/rev/Wamp%20Audio/build/decoder.c
- Source: https://github.com/ufsit/SwampCTF-2025-Challenges/blob/c279baf433ddc9ebf417d5e086603aceba5b19b7/rev/Wamp%20Audio/build/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F201EFB85591C08C`
> Repository: XDSEC/miniLCTF_2026
> Original path: Challenges/reverse/GQuuuuuupX/Source_Code/src/main.c
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/reverse/GQuuuuuupX/Source_Code/src/main.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

include  include  include  include  define BODY_LEN 103u define PREFIX "miniL{" define MATERIAL_WORDS (8u + 2u * BODY_LEN) define MATERIAL_BLOB_SIZE (MATERIAL_WORDS * 8u) define ROUND_LAYOUT_TAG 2u define ROUND_LAYOUT_KEY 0x91u define ROUND_PROGRAM_LEN 39u define OPCODE_COUNT 7u define DECOY_KEY 0x42u define REAL_KEY 0x37u define DECOY_SCRATCH_WORDS (1u << 14) define REAL_SCRATCH_WORDS (1u << 16) define DECOY_STEP_ROUNDS 96u define REAL_STEP_ROUNDS 192u define VM_ADD_XOR 0u define VM_ADD_ROLMSG 1u define VM_ADD_ROLTWEAK 2u define VM_ADD_MSG_XOR_ROLTWEAK 3u define VM_ROLXOR 4u define VM_ADDREG 5u define VM_END 6u define VM_INVALID 0xFFu

## Concept

include  include  include  include  define BODY_LEN 103u define PREFIX "miniL{" define MATERIAL_WORDS (8u + 2u * BODY_LEN) define MATERIAL_BLOB_SIZE (MATERIAL_WORDS * 8u) define ROUND_LAYOUT_TAG 2u define ROUND_LAYOUT_KEY 0x91u define ROUND_PROGRAM_LEN 39u define OPCODE_COUNT 7u define DECOY_KEY 0x42u define REAL_KEY 0x37u define DECOY_SCRATCH_WORDS (1u << 14) define REAL_SCRATCH_WORDS (1u << 16) define DECOY_STEP_ROUNDS 96u define REAL_STEP_ROUNDS 192u define VM_ADD_XOR 0u define VM_ADD_ROLMSG 1u define VM_ADD_ROLTWEAK 2u define VM_ADD_MSG_XOR_ROLTWEAK 3u define VM_ROLXOR 4u define VM_ADDREG 5u define VM_END 6u define VM_INVALID 0xFFu

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- reverse_engineering

## Phases

### analysis: Review the documented script

include  include  include  include  define BODY_LEN 103u define PREFIX "miniL{" define MATERIAL_WORDS (8u + 2u * BODY_LEN) define MATERIAL_BLOB_SIZE (MATERIAL_WORDS * 8u) define ROUND_LAYOUT_TAG 2u define ROUND_LAYOUT_KEY 0x91u define ROUND_PROGRAM_LEN 39u define OPCODE_COUNT 7u define DECOY_KEY 0x42u define REAL_KEY 0x37u define DECOY_SCRATCH_WORDS (1u << 14) define REAL_SCRATCH_WORDS (1u << 16) define DECOY_STEP_ROUNDS 96u define REAL_STEP_ROUNDS 192u define VM_ADD_XOR 0u define VM_ADD_ROLMSG 1u define VM_ADD_ROLTWEAK 2u define VM_ADD_MSG_XOR_ROLTWEAK 3u define VM_ROLXOR 4u define VM_ADDREG 5u define VM_END 6u define VM_INVALID 0xFFu

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define BODY_LEN 103u
#define PREFIX "miniL{"
#define MATERIAL_WORDS (8u + 2u * BODY_LEN)
#define MATERIAL_BLOB_SIZE (MATERIAL_WORDS * 8u)
#define ROUND_LAYOUT_TAG 2u
#define ROUND_LAYOUT_KEY 0x91u
#define ROUND_PROGRAM_LEN 39u
#define OPCODE_COUNT 7u
#define DECOY_KEY 0x42u
#define REAL_KEY 0x37u
#define DECOY_SCRATCH_WORDS (1u > (64u - shift));
}

static uint8_t rotl8(uint8_t value, unsigned shift) {
    shift &= 7u;
    if (shift == 0u) {
        return value;
    }
    return (uint8_t)((value > (8u - shift)));
}

static uint64_t splitmix64_step(uint64_t *state) {
    uint64_t word;

    *state += UINT64_C(0x9E3779B97F4A7C15);
    word = *state;
    word = (word ^ (word >> 30u)) * UINT64_C(0xBF58476D1CE4E5B9);
    word = (word ^ (word >> 27u)) * UINT64_C(0x94D049BB133111EB);
    word ^= word >> 31u;
    return word;
}

static uint64_t seed_const(size_t index) {
    return g_seed_const_enc[index & 7u] ^
           (UINT64_C(0xC3A5C85C97CB3127) ^
            (UINT64_C(0x9E3779B97F4A7C15) * (uint64_t)((index & 7u) + 1u)));
}

static uint8_t material_byte(size_t index) {
    return g_material_blob[index] ^ (uint8_t)(0x5Du + 23u * index + (index >> 1u));
}

static uint64_t decode_material64(size_t word_index) {
    uint64_t word = 0;
    size_t base = word_index * 8u;
    size_t byte_index;

    for (byte_index = 0; byte_index > 32u) ^
                        ((uint64_t)logical_index * UINT64_C(0x9E3779B1))) % MATERIAL_WORDS);
        stride = (size_t)(((mix >> 17u) & 0x1Fu) | 1u);
        while (used[slot] != 0u) {
            slot = (slot + stride) % MATERIAL_WORDS;
        }
        used[slot] = 1u;
        out[logical_index] = slot;
    }
}

static uint64_t material_word_mask(unsigned tag, unsigned key, size_t logical_index, size_t slot) {
    uint64_t seed = material_layout_seed(tag, key) ^
                    ((uint64_t)(slot + 1u) * UINT64_C(0x94D049BB133111EB)) ^
                    ((uint64_t)(logical_index + 1u) * UINT64_C(0xD6E8FEB86659FD93));
    uint64_t mix0;
    uint64_t mix1;
    unsigned rot = (unsigned)(((slot * 11u) + (logical_index * 7u) + key + (tag * 13u)) & 63u);

    mix0 = splitmix64_step(&seed);
    seed ^= seed_const((logical_index + tag) & 7u);
    mix1 = splitmix64_step(&seed);
    if (rot == 0u) {
        rot = 23u;
    }

    return mix0 ^ rotl64(mix1, rot) ^ seed_const((slot + tag) & 7u);
}

static void load_round_constants(uint64_t out[8]) {
    uint8_t used[MATERIAL_WORDS] = {0};
    size_t slots[8];
    size_t index;

    material_slot_sequence(ROUND_LAYOUT_TAG, ROUND_LAYOUT_KEY, 8u, slots, used);
    for (index = 0; index > 1u) ^ (unsigned)g_stub_state.key;
    return (fold ^ 1u) & 1u;
}

static size_t verifier_scratch_words(unsigned profile) {
    return profile ? REAL_SCRATCH_WORDS : DECOY_SCRATCH_WORDS;
}

static size_t verifier_step_rounds(unsigned profile) {
    return profile ? REAL_STEP_ROUNDS : DECOY_STEP_ROUNDS;
}

static uint64_t state_mask_key(void) {
    return (uint64_t)g_stub_state.key * UINT64_C(0x0101010101010101);
}

static unsigned anchor_mask_rotation(unsigned profile, size_t index) {
    unsigned rot = (unsigned)(((profile * 13u) + (index * 7u) + 5u) & 63u);
    if (rot == 0u) {
        rot = 1u;
    }
    return rot;
}

static unsigned anchor_const_rotation(unsigned profile, size_t index) {
    unsigned rot = (unsigned)(((index * 11u) + (profile * 3u) + 9u) & 63u);
    if (rot == 0u) {
        rot = 9u;
    }
    return rot;
}

static unsigned rolling_update_rotation(unsigned profile, size_t index, uint8_t target) {
    unsigned rot = (unsigned)(((index * 9u) + target + profile) & 63u);
    if (rot == 0u) {
        rot = 5u;
    }
    return rot;
}

static uint64_t anchor_mask(unsigned profile, size_t index, uint64_t rolling,
                            const uint64_t round_const[8]) {
    uint64_t material = round_const[(profile * 5u + index + 1u) & 7u] ^
                        rotl64(rolling, anchor_mask_rotation(profile, index)) ^
                        state_mask_key() ^
                        rotl64(round_const[(index + 3u) & 7u],
                               anchor_const_rotation(profile, index)) ^
                        (((uint64_t)(0x31u + index) * UINT64_C(0x0102040810204081)) &
                         UINT64_C(0xFFFFFFFFFFFFFFFF)) ^
                        ((uint64_t)(profile + 1u) > ((index & 7u) * 8u));
}

static uint64_t pack_step(uint8_t target, uint8_t add0, uint8_t xor0, unsigned rot0,
                          uint8_t add1, uint8_t xor1, unsigned rot1, uint8_t feed) {
    return (uint64_t)target |
           ((uint64_t)add0 = sizeof(g_body_allowed) || g_body_allowed[body[index]] == 0u) {
            return 0;
        }
    }

    return 1;
}

static uint8_t transform_byte(uint8_t input, const uint64_t state[4], uint64_t step, size_t index) {
    uint8_t add0 = (uint8_t)(step >> 8u);
    uint8_t xor0 = (uint8_t)(step >> 16u);
    unsigned rot0 = ((unsigned)(step >> 24u) & 7u) + 1u;
    uint8_t add1 = (uint8_t)(step >> 32u);
    uint8_t xor1 = (uint8_t)(step >> 40u);
    unsigned rot1 = ((unsigned)(step >> 48u) & 7u) + 1u;
    uint8_t feed = (uint8_t)(step >> 56u);
    uint8_t s0 = state_byte(state[0], index);
    uint8_t s1 = state_byte(state[1], index + 3u);
    uint8_t s2 = state_byte(state[2], index + 5u);
    uint8_t s3 = state_byte(state[3], index + 1u);
    uint8_t lane = input ^ rotl8((uint8_t)(s0 + add0), rot0) ^ xor0;

    lane = rotl8((uint8_t)(lane + s1 + add1), rot1) ^ xor1;
    lane = (uint8_t)(lane + s2 + feed);
    return (uint8_t)(lane ^ s3);
}

static void compute_taps(unsigned profile, size_t index, const uint64_t state[4], const uint64_t *scratch,
                         uint64_t rolling, uint64_t taps[3]) {
    uint64_t mask = verifier_scratch_words(profile) - 1u;

    taps[0] = scratch[(rolling ^ state[0] ^
                      (UINT64_C(0x9E3779B97F4A7C15) * (uint64_t)index) ^ profile) & mask];
    taps[1] = scratch[(rotl64(rolling, 7u) + state[1] + taps[0] +
                      (uint64_t)g_stub_state.key + (uint64_t)index) & mask];
    taps[2] = scratch[(taps[0] ^ rotl64(taps[1], 13u) ^ state[3] ^
                      (UINT64_C(0xD1342543DE82EF95) * (uint64_t)index) ^
                      ((uint64_t)profile > 8u);
    rot0 = (unsigned)(((control >> 16u) ^ (taps[0] >> 19u) ^ (taps[2] >> 24u) ^
                       (uint64_t)g_stub_state.key ^ (uint64_t)index) & 7u) + 1u;
    add1 = (uint8_t)(control >> 24u);
    xor1 = (uint8_t)(((control >> 32u) ^ (taps[1] >> 11u) ^
                      ((uint64_t)profile * 0x5Bu) ^ (uint64_t)index) & 0xFFu);
    rot1 = (unsigned)(((control >> 40u) ^ (taps[2] >> 29u) ^
                       (uint64_t)g_stub_state.key ^ (uint64_t)(index * 3u)) & 7u) + 1u;
    feed = (uint8_t)(((control >> 48u) + (control >> 56u) + (taps[0] >> 56u) +
                      (uint64_t)index + ((uint64_t)profile * 17u)) & 0xFFu);
    target_mask = (uint8_t)(((control >> 56u) ^
                             state_byte(taps[0], index) ^
                             state_byte(taps[2], index + 3u) ^
                             state_byte(state[3], index + 1u) ^
                             (uint64_t)g_stub_state.key ^
                             (uint64_t)(index * 7u)) & 0xFFu);
    target = (uint8_t)raw ^ target_mask;

    return pack_step(target, add0, xor0, rot0, add1, xor1, rot1, feed);
}

static void init_profile_state(unsigned profile, const uint64_t round_const[8],
                               const uint8_t round_program[ROUND_PROGRAM_LEN],
                               const uint8_t opcode_map[OPCODE_COUNT],
                               uint64_t state[4], uint64_t *scratch, uint64_t *rolling_out) {
    uint64_t key64 = state_mask_key();
    size_t scratch_words = verifier_scratch_words(profile);
    size_t index;

    state[0] = round_const[0] ^ key64 ^ rotl64(round_const[(profile + 4u) & 7u], 7u + profile);
    state[1] = round_const[1] ^ rotl64(key64, 9u) ^ round_const[(profile + 5u) & 7u] ^
               ((uint64_t)scratch_words > 3u) & 31u) + 1u) ^
                         (UINT64_C(0xD1342543DE82EF95) * (uint64_t)index);

        arx_round_vm(state, msg, tweak, round_program, opcode_map);
        scratch[index] = state[0] ^ rotl64(state[1], 11u) ^ state[2] ^
                         rotl64(state[3], 23u) ^ round_const[(index + profile + 5u) & 7u];
    }

    *rolling_out = round_const[(profile * 3u + 1u) & 7u] ^
                   state[profile & 3u] ^
                   scratch[(state[0] ^ state[2] ^ (uint64_t)g_stub_state.key) &
                           ((uint64_t)scratch_words - 1u)] ^
                   rotl64(key64, 13u + profile);
}

static void mix_body_byte(uint64_t state[4], uint64_t *scratch, unsigned profile, size_t index,
                          uint8_t body_byte, uint64_t step, const uint64_t round_const[8],
                          const uint8_t round_program[ROUND_PROGRAM_LEN],
                          const uint8_t opcode_map[OPCODE_COUNT]) {
    uint64_t mask = verifier_scratch_words(profile) - 1u;
    size_t rounds = verifier_step_rounds(profile);
    uint64_t lane = ((uint64_t)body_byte * UINT64_C(0x0101010101010101)) ^
                    rotl64(step, (unsigned)(((index * 5u) + profile) & 31u) + 1u);
    size_t round_index;

    for (round_index = 0; round_index  1) {
        candidate = argv[1];
    } else {
        fputs("flag> ", stdout);
        fflush(stdout);

        if (fgets(buffer, sizeof(buffer), stdin) == NULL) {
            puts("input error");
            return 1;
        }

        trim_newline(buffer);
    }

    if (verify_flag(candidate)) {
        puts("correct!");
        return 0;
    }

    puts("try again~");
    return 1;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `Challenges/reverse/GQuuuuuupX/Source_Code/src/main.c`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/reverse/GQuuuuuupX/Source_Code/src/main.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

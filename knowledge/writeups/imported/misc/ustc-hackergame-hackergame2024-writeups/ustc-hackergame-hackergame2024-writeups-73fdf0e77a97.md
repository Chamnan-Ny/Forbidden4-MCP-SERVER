# lights out

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B4D0DE782287E52`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/Cascade/files/lights-out.c
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Cascade/files/lights-out.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

include  include  include  include  include  include

## Concept

include  include  include  include  include  include

## Objective

Use the documented lights out script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- lights out
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  include  include

**Expected:** The script's inputs and assumptions match the target.

### exploitation: lights out

Run the documented lights out script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

typedef struct vector {
    size_t n;
    char* data;
} vector_t;

vector_t vector_new(size_t n) {
    char* data = (char*)malloc(n);
    return (vector_t) {
        .n = n,
        .data = data
    };
}

void vector_erase(vector_t vector) {
    for (size_t i = 0; i n = n;
        cur_head->data = data_head + n * i;
    }
    for (size_t i = 0; i = l && sign < r);
}
bool in_range_3d(int x, int y, int z, int d) {
    return in_range(x, 0, d) && in_range(y, 0, d) && in_range(z, 0, d);
}

void insert_row(matrix_t matrix, vector_t row) {
    for (size_t i = 0; i < matrix.row; i++) {
        if (matrix.vectors[i].data[i] == '1') {
            if (row.data[i] == '1') {
                vector_xor(row, matrix.vectors[i]);
            }
        } else {
            if (row.data[i] == '1') {
                vector_copy(matrix.vectors[i], row);
                return;
            }
        }
    }
}

void eliminate_row(matrix_t matrix, size_t row) {
    for (size_t i = row + 1; i < matrix.row; i++)
        if (matrix.vectors[row].data[i] == '1')
            vector_xor(matrix.vectors[row], matrix.vectors[i]);
}

int main() {
    // generate_data(997, 1000, 114514);
    // return 0;
    // freopen("data", "r", stdin);
    // freopen("out", "w+", stdout);
    fprintf(stderr, "Enter dimensions of lamps and lamps: \n");
    size_t d;
    scanf("%llu", &d);
    size_t size = d * d * d;
    char* lamps = (char*)malloc(size + 4);
    scanf("%s", lamps);

    matrix_t matrix = matrix_new(size, size + 1);
    vector_t vid = vector_new(size + 1);
    for (int z = 0; z < d; z++) {
        for (int y = 0; y < d; y++) {
            for (int x = 0; x < d; x++) {
                vector_erase(vid);
                size_t id = transform_3d_to_index(x, y, z, d);
                vid.data[id] = '1';
                vid.data[size] = lamps[id];
                if (in_range_3d(x - 1, y, z, d))
                    vid.data[transform_3d_to_index(x - 1, y, z, d)] = '1';
                if (in_range_3d(x + 1, y, z, d))
                    vid.data[transform_3d_to_index(x + 1, y, z, d)] = '1';
                if (in_range_3d(x, y - 1, z, d))
                    vid.data[transform_3d_to_index(x, y - 1, z, d)] = '1';
                if (in_range_3d(x, y + 1, z, d))
                    vid.data[transform_3d_to_index(x, y + 1, z, d)] = '1';
                if (in_range_3d(x, y, z - 1, d))
                    vid.data[transform_3d_to_index(x, y, z - 1, d)] = '1';
                if (in_range_3d(x, y, z + 1, d))
                    vid.data[transform_3d_to_index(x, y, z + 1, d)] = '1';
                // vector_print(vid);
                insert_row(matrix, vid);
            }
        }
    }
    // matrix_print(matrix);

    for (size_t i = 0; i < size; i++)
        eliminate_row(matrix, i);
    printf("After elimination:\n");
    // matrix_print(matrix);

    for (int i = 0; i < size; i++)
        putchar(matrix.vectors[i].data[size]);
    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/Cascade/files/lights-out.c`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/Cascade/files/lights-out.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

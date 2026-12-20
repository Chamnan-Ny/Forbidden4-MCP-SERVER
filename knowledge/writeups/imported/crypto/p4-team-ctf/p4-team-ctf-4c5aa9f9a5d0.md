# lol (Crypto, 233p, 16 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-12B99794D27281D6`
> Repository: p4-team/ctf
> Original path: 2017-12-29-34c3/crypto_lol/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-12-29-34c3/crypto_lol/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2017 12 29 34 C 3
**Difficulty:** 

## Description

Public 2017 12 29 34 c 3 write-up for lol (Crypto, 233p, 16 solved).

## Concept

Public 2017 12 29 34 c 3 write-up for lol (Crypto, 233p, 16 solved).

## Objective

Reproduce the documented solution for lol (Crypto, 233p, 16 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
string input;
    in >> input;
    Vector plaintext(input.size());
    copy(input.begin(), input.end(), begin(plaintext));

    // Generate deterministic helper matrix A
    Matrix A(key_size, plaintext.size());
    {
        RNG rng(0);
        A.fill(&rng);
    }

    // Generate random key
    Vector key(key_size);
    {
        RNG rng;
        for (auto& x : key)
            x = rng.next_qword_safe();
    }

    Vector cipher = A * plaintext + key;
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
ciphertext = M*flag + key

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
struct RNG {
    random_device dev;
    mt19937_64 rng;
    RNG() : dev(), rng(dev()) {}
    RNG(uint64_t seed) : rng(seed) {}

    bool next_bit() { return rng() & 1; }

    // For when we want to hide the RNG state
    uint64_t next_qword_safe() {
        uint64_t res = 0;
        for (int i = 0; i < 64; ++i)
            res |= next_bit() << i;
        return res;
    }

    // For when we don't care about security
    uint64_t next_qword_fast() {
        return rng();
    }
};
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
R = IntegerModRing(2**64)
coefficients = load() # matrix rows generated with the original source code
M = Matrix(R, coefficients[4:37+4]) 
M.inverse()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```c
Vector load_result(string path){
    ifstream in(path.c_str(), ios::binary);
    char buffer[8];
    in.read(buffer, 8);
    uint64_t size = *reinterpret_cast(buffer);
    Vector all(64);
    for(int i=0;i(buffer);
        all[i] = element;
    }
    Vector res(size);
    for(int i=0;i<size;i++){
        res[i] = all[i+4];
    }
    return res;
}

int main(int argc, const char **argv) {
    if(argc < 4){
        cerr<<"./binary start end encrypted_file"<<endl;
        exit(-1);
    }
    unsigned int start = atoi(argv[1]);
    unsigned int end = atoi(argv[2]);
    Vector result = load_result(string(argv[3]));

    Matrix A_inv(37, 37);
    uint64_t data[] = {...}; # list of inverse matrix coefficients
    A_inv.fill(data);

    // Generate random key
    for(unsigned int i=start;i<end;i++){
        if((i & 0xFFFFF) == 0){
            cout<<i<<endl;
        }
        Vector key(key_size);
        {
            RNG rng(i);
            for (auto& x : key)
                x = rng.next_qword_safe();
        }
        Vector cut_key(37);
        for(int j=0;j<37;j++){
            cut_key[j] = key[j+4];
        }
        Vector clean = (result - cut_key);
        Vector solution = A_inv * clean;
        if(solution[0] == 51) {
            cout<<"match at seed = "<<i<<endl;
            for (int k=0;k<37;k++) {
                cout << solution[k]<<" ";
            }
        }
    }
}
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-12-29-34c3/crypto_lol/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-12-29-34c3/crypto_lol/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# TJCTF 2025 Writeups

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B6CB395352234A3F`
> Repository: url/blog-hamayanhamayan-com-7049d69020
> Original path: https://blog.hamayanhamayan.com/entry/2025/06/10/033656
> Source: https://blog.hamayanhamayan.com/entry/2025/06/10/033656
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Security [forensics] hidden-message [forensics] deep-layers [forensics] footprint [crypto] bacon-bits [crypto] alchemist-recipe [forensics] album-cover [web] TeXploit [crypto] theartofwar [crypto] seeds [crypto] close-secrets [forensics] packet-palette

## Concept

Security [forensics] hidden-message [forensics] deep-layers [forensics] footprint [crypto] bacon-bits [crypto] alchemist-recipe [forensics] album-cover [web] TeXploit [crypto] theartofwar [crypto] seeds [crypto] close-secrets [forensics] packet-palette

## Objective

Reproduce the documented solution for TJCTF 2025 Writeups and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- [forensics] hidden-message
- [forensics] deep-layers
- [forensics] footprint
- [crypto] bacon-bits

## Tools

python, strings, file, zsteg, tshark

## Phases

### analysis: [forensics] hidden-message

i found this suspicious image file on my computer. can you help me figure out what's hidden inside? suspicious.pngというファイルが与えられる。青い空を見上げればいつもそこに白い猫を起動し、ステガノグラフィー解析でパラパラと見てみると幾何学的な模様の他に怪しい点々が見られる。LSBとかに情報を埋め込むやつっぽいのでzstegで検索するとフラグがある。

**Expected:** $ zsteg -a suspicious.png | grep tjctf
b1,rgb,lsb,xy       .. text: "<REDACTED_FLAG>###END###"

### analysis: [forensics] deep-layers

Not everything ends where it seems to... chall.pngというファイルが与えられる。とりあえずstringsしてみるとbase64エンコード文字列みたいなものと、secret.gzというのが見える。 base64エンコード文字列をデコードするとp0lygl0tp3ssw0rdとなった。polyglotということで、pngファイルをそのまま解凍すると、パスワードが要求されるので先ほどのデコードされた文字列を入れると、回答できsecret.gzが得られる。それを更に解凍するとフラグが書いてある。

**Expected:** $ strings chall.png 
IHDR
%iTXtPassword
cDBseWdsMHRwM3NzdzByZA==
IDATx
c````
IEND
secret.gzUT
Bhux
CU\d
secret.gzUT
Bhux

### recon: [forensics] footprint

The folder used to hold some important files — including one with the flag as its name. Unfortunately, all the files were deleted. Can you piece together the flag from what's left behind? files.zipというファイルが与えられ、解凍すると.DS_Storeが置いてある。解析しよう。https://github.com/hanwenzhu/.DS_Store-parser で解析してみると以下のようになった。 base64エンコードされた文字列っぽいのでそれぞれデコードして眺めると、フラグっぽいのが見つかる。 結合して出すと正解。

**Expected:** $ python3 parse.py ../.DS_Store
-FumtF3yx-kSP11OD8mFPA
        Icon location: x 175px, y 46px, 0xffffffffffff0000
0wnNJd_pKKNtfhG-HL8iJw
        Icon location: x 285px, y 46px, 0xffffffffffff0000
1VmhSaBo9ymK5dUhB3cPEQ
        Icon location: x 395px, y 46px, 0xffffffffffff0000
1zp7dw6eF3co0VaPDKhUag
        Icon location: x 505px, y 46px, 0xffffffffffff0000
27bCy1Bt-9nnLG4W8oxkNA
        Icon location: x 65px, y 270px, 0xffffffffffff0000
4vsxjPs-c9hBNmmaE8HJ8Q
        Icon location: x 615px, y 46px, 0xffffffffffff0000
...
XfjqZgZvquXzdnfbcMKQMA
        Icon location: x 505px, y 1726px, 0xffffffffffff0000
Xnji8EXzCRLmKJvoAkZftA
        Icon location: x 615px, y 1726px, 0xffffffffffff0000
yfmS9_zOUIcxfSY-obWMhg
        Icon location: x 65px, y 1838px, 0xffffffffffff0000
ylFen4T5uMeqvJC6p8dfkA
        Icon location: x 175px, y 1838px, 0xffffffffffff0000
yx7GMqzc5YejMzOO5F087g
        Icon location: x 285px, y 1838px, 0xffffffffffff0000
Z3cpkGAUMlLgzQctzCo2Zg
        Icon location: x 395px
...
dGpjdGZ7ZHNfc3RvcmVfIA → "<REDACTED_FLAG>"

### analysis: [crypto] bacon-bits

follow the trail of bacon bits... flag is all lowercase, with the format of tjctf{...} 以下のような暗号スクリプトとその結果が与えられる。 ベーコン暗号というのがあるらしい。復号スクリプトを書く。 実行するとtictfoinkooinkoooinkooooinkとなる。出力通りだと<REDACTED_FLAG>だが、tjctfから始まることが分かっているので作問ミスかな？と思い微調整すると通る。<REDACTED_FLAG>

```python
with
 
open
(
'flag.txt'
) 
as
 f: flag = f.read().strip()

with
 
open
(
'text.txt'
) 
as
 t: text = t.read().strip()

baconian = {

'a'
: 
'00000'
, 
'b'
: 
'00001'
,

'c'
: 
'00010'
, 
'd'
: 
'00011'
,

'e'
: 
'00100'
, 
'f'
: 
'00101'
,

'g'
: 
'00110'
, 
'h'
: 
'00111'
,

'i'
: 
'01000'
,    
'j'
: 
'01000'
,

'k'
: 
'01001'
,    
'l'
: 
'01010'
,

'm'
: 
'01011'
,    
'n'
: 
'01100'
,

'o'
: 
'01101'
,    
'p'
: 
'01110'
,

'q'
: 
'01111'
,    
'r'
: 
'10000'
,

's'
: 
'10001'
,    
't'
: 
'10010'
,

'u'
: 
'10011'
,    
'v'
: 
'10011'
,

'w'
: 
'10100'
, 
'x'
: 
'10101'
,

'y'
: 
'10110'
, 
'z'
: 
'10111'
}

text = [*text]
ciphertext = 
""

for
 i,l 
in
 
enumerate
(flag):
    
if
 
not
 l.isalpha(): 
continue

    change = baconian[l]
    ciphertext += 
""
.join([ts 
for
 ix, lt 
in
 
enumerate
(text[i*
5
:(i+
1
)*
5
]) 
if
 
int
(change[ix]) 
and
 (ts:=lt.upper()) 
or
 (ts:=lt.lower())]) 
#python lazy boolean evaluation + walrus operator

with
 
open
(
'out.txt'
, 
'w'
) 
as
 e:
    e.write(
''
.join([
chr
(
ord
(i)-
13
) 
for
 i 
in
 ciphertext]))
```

### analysis: [crypto] bacon-bits (command 2)

follow the trail of bacon bits... flag is all lowercase, with the format of tjctf{...} 以下のような暗号スクリプトとその結果が与えられる。 ベーコン暗号というのがあるらしい。復号スクリプトを書く。 実行するとtictfoinkooinkoooinkooooinkとなる。出力通りだと<REDACTED_FLAG>だが、tjctfから始まることが分かっているので作問ミスかな？と思い微調整すると通る。<REDACTED_FLAG>

```python
with
 
open
(
'out.txt'
, 
'r'
) 
as
 f:
    out_content = f.read().strip()

ciphertext = 
''
.join([
chr
(
ord
(char) + 
13
) 
for
 char 
in
 out_content])

baconian = {

'00000'
: 
'a'
, 
'00001'
: 
'b'
, 
'00010'
: 
'c'
, 
'00011'
: 
'd'
, 
'00100'
: 
'e'
, 

'00101'
: 
'f'
, 
'00110'
: 
'g'
, 
'00111'
: 
'h'
, 
'01000'
: 
'i'
, 
'01001'
: 
'k'
, 

'01010'
: 
'l'
, 
'01011'
: 
'm'
, 
'01100'
: 
'n'
, 
'01101'
: 
'o'
, 
'01110'
: 
'p'
, 

'01111'
: 
'q'
, 
'10000'
: 
'r'
, 
'10001'
: 
's'
, 
'10010'
: 
't'
, 
'10011'
: 
'u'
, 

'10100'
: 
'w'
, 
'10101'
: 
'x'
, 
'10110'
: 
'y'
, 
'10111'
: 
'z'

}

decoded_flag = 
""

for
 i 
in
 
range
(
0
, 
len
(ciphertext), 
5
):
    group = ciphertext[i:i+
5
]
    
if
 
len
(group) == 
5
:
        pattern = 
""
.join(
"1"
 
if
 char.isupper() 
else
 
"0"
 
for
 char 
in
 group)
        decoded_flag += baconian.get(pattern, 
"?"
)

print
(decoded_flag)
```

### analysis: [crypto] alchemist-recipe

an alchemist claims to have a recipe to transform lead into gold. however, he accidentally encrypted it with a peculiar process of his own. he left behind his notes on the encryption method and an encrypted sample. unfortunately, he spilled some magic ink on the notes, making them weirdly formatted. the notes include comments showing how he encrypted his recipe. can you find his "golden" secret? 暗号化スクリプトとその出力結果が与えられる。 暗号化スクリプト全体 暗号化スクリプトで何をやっているかというと、 1. キー生成 (glorbulate_sprockets_for_bamboozle)

```python
import
 hashlib

SNEEZE_FORK = 
"AurumPotabileEtChymicumSecretum"

WUMBLE_BAG = 
8
 

def
 
glorbulate_sprockets_for_bamboozle
(blorbo):
    zing = {}
    yarp = hashlib.sha256(blorbo.encode()).digest() 
    zing[
'flibber'
] = 
list
(yarp[:WUMBLE_BAG])
    zing[
'twizzle'
] = 
list
(yarp[WUMBLE_BAG:WUMBLE_BAG+
16
])
    glimbo = 
list
(yarp[WUMBLE_BAG+
16
:])
    snorb = 
list
(
range
(
256
))
    sploop = 
0

    
for
 _ 
in
 
range
(
256
): 
        
for
 z 
in
 glimbo:
            wob = (sploop + z) % 
256

            snorb[sploop], snorb[wob] = snorb[wob], snorb[sploop]
            sploop = (sploop + 
1
) % 
256

    zing[
'drizzle'
] = snorb
    
return
 zing

def
 
scrungle_crank
(dingus, sprockets):
    
if
 
len
(dingus) != WUMBLE_BAG:
        
raise
 
ValueError
(f
"Must be {WUMBLE_BAG} wumps for crankshaft."
)
    zonked = 
bytes
([sprockets[
'drizzle'
][x] 
for
 x 
in
 dingus])
    quix = sprockets[
'twizzle'
]
    splatted = 
bytes
([zonked[i] ^ quix[i % 
len
(quix)] 
for
 i 
in
 
range
(WUMBLE_BAG)])
    wiggle = sprockets[
'flibber'
] 
    waggly = 
sorted
([(wiggle[i], i) 
for
 i 
in
 
range
(WUMBLE_BAG)])
    zort = [oof 
for
 _, oof 
in
 waggly]
    plunk = [
0
] * WUMBLE_BAG
    
for
 y 
in
 
range
(WUMBLE_BAG):
        x = zort[y]
        plunk[y] = splatted[x]
    
return
 
bytes
(plunk)

def
 
snizzle_bytegum
(bubbles, jellybean):
    fuzz = WUMBLE_BAG - (
len
(bubbles) % WUMBLE_BAG)
    
if
 fuzz == 
0
: 
        fuzz = WUMBLE_BAG
    bubbles += 
bytes
([fuzz] * fuzz)
    glomp = b
""

    
for
 b 
in
 
range
(
0
, 
len
(bubbles), WUMBLE_BAG):
        splinter = bubbles[b:b+WUMBLE_BAG]
        zap = scrungle_crank(splinter, jellybean)
        glomp += zap
    
return
 glomp

def
 
main
():
    
try
:
        
with
 
open
(
"flag.txt"
, 
"rb"
) 
as
 f:
            flag_content = f.read().strip()
    
except
 
FileNotFoundError
:
        
print
(
"Error: flag.txt not found. Create it with the flag content."
)
        
return

    
if
 
not
 flag_content:
        
print
(
"Error: flag.txt is empty."
)
        
return

    
print
(f
"Original Recipe (for generation only): {flag_content.decode(errors='ignore')}"
)

    jellybean = glorbulate_sprockets_for_bamboozle(SNEEZE_FORK)
    encrypted_recipe = snizzle_bytegum(flag_content, jellybean)

    
with
 
open
(
"encrypted.txt"
, 
"w"
) 
as
 f_out:
        f_out.write(encrypted_recipe.hex())

    
print
(f
"
\n
Encrypted recipe written to encrypted.txt:"
)
    
print
(encrypted_recipe.hex())

if
 __name__ == 
"__main__"
:
    main()
```

**Expected:** showing how he encrypted his recipe.

### analysis: [crypto] alchemist-recipe (command 2)

an alchemist claims to have a recipe to transform lead into gold. however, he accidentally encrypted it with a peculiar process of his own. he left behind his notes on the encryption method and an encrypted sample. unfortunately, he spilled some magic ink on the notes, making them weirdly formatted. the notes include comments showing how he encrypted his recipe. can you find his "golden" secret? 暗号化スクリプトとその出力結果が与えられる。 暗号化スクリプト全体 暗号化スクリプトで何をやっているかというと、 1. キー生成 (glorbulate_sprockets_for_bamboozle)

```python
import
 hashlib

SNEEZE_FORK = 
"AurumPotabileEtChymicumSecretum"

WUMBLE_BAG = 
8
 

def
 
glorbulate_sprockets_for_bamboozle
(blorbo):
    zing = {}
    yarp = hashlib.sha256(blorbo.encode()).digest() 
    zing[
'flibber'
] = 
list
(yarp[:WUMBLE_BAG])
    zing[
'twizzle'
] = 
list
(yarp[WUMBLE_BAG:WUMBLE_BAG+
16
])
    glimbo = 
list
(yarp[WUMBLE_BAG+
16
:])
    snorb = 
list
(
range
(
256
))
    sploop = 
0

    
for
 _ 
in
 
range
(
256
): 
        
for
 z 
in
 glimbo:
            wob = (sploop + z) % 
256

            snorb[sploop], snorb[wob] = snorb[wob], snorb[sploop]
            sploop = (sploop + 
1
) % 
256

    zing[
'drizzle'
] = snorb
    
return
 zing

def
 
unscrungle_crank
(encrypted_block, sprockets):
    wiggle = sprockets[
'flibber'
] 
    waggly = 
sorted
([(wiggle[i], i) 
for
 i 
in
 
range
(WUMBLE_BAG)])
    zort = [oof 
for
 _, oof 
in
 waggly]
    
    unsplatted = [
0
] * WUMBLE_BAG
    
for
 y 
in
 
range
(WUMBLE_BAG):
        x = zort[y]
        unsplatted[x] = encrypted_block[y]
    
    quix = sprockets[
'twizzle'
]
    zonked = 
bytes
([unsplatted[i] ^ quix[i % 
len
(quix)] 
for
 i 
in
 
range
(WUMBLE_BAG)])
    
    reverse_drizzle = [
0
] * 
256

    
for
 i, val 
in
 
enumerate
(sprockets[
'drizzle'
]):
        reverse_drizzle[val] = i
    
    
return
 
bytes
([reverse_drizzle[x] 
for
 x 
in
 zonked])

def
 
unsnizzle_bytegum
(encrypted_data, jellybean):
    decrypted = b
""

    
for
 b 
in
 
range
(
0
, 
len
(encrypted_data), WUMBLE_BAG):
        encrypted_block = encrypted_data[b:b+WUMBLE_BAG]
        decrypted += unscrungle_crank(encrypted_block, jellybean)
    
    
if
 decrypted:
        padding_length = decrypted[-
1
]
        
if
 padding_length  
0
:
            
if
 
all
(x == padding_length 
for
 x 
in
 decrypted[-padding_length:]):
                decrypted = decrypted[:-padding_length]
    
return
 decrypted

encrypted_hex = 
"b80854d7b5920901192ea91ccd9f588686d69684ec70583abe46f6747e940c027bdeaa848ecb316e11d9a99c7e87b09e"

encrypted_data = 
bytes
.fromhex(encrypted_hex)
jellybean = glorbulate_sprockets_for_bamboozle(SNEEZE_FORK)
decrypted_flag = unsnizzle_bytegum(encrypted_data, jellybean)

print
(decrypted_flag.decode(
'utf-8'
))
```

**Expected:** showing how he encrypted his recipe.

### analysis: [forensics] album-cover

i heard theres a cool easter egg in the new tjcsc album cover albumcover.pngとenc.pyというファイルが与えられる。enc.pyは以下のような感じ。 wavがpngに埋め込まれているようだ。抽出スクリプトを書いて抽出すると、機械的な音声のwavが手に入る。Sonic Visualiserでスペクトラムを見てみるとフラグが書いてあった。

```python
import
 wave

from
 PIL 
import
 Image

import
 numpy 
as
 np

#sample_rate = 44100

with
 wave.open(
'flag.wav'
, 
'rb'
) 
as
 w:
    frames = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
    
print
(w.getnframes())
    sampwidth = w.getsampwidth() 
# 2

    nchannels = w.getnchannels() 
# 1

    w.close()
arr = np.array(frames)
img = arr.reshape((
441
, 
444
))
img = (img + 
32767
) / 
65535
 * 
255

img = img.astype(np.uint8)
img = Image.fromarray(img)
img = img.convert(
'L'
)
img.save(
'albumcover.png'
)
```

### exploitation: [web] TeXploit

I made a LaTex compiler that can generate pdfs. It even prints the log file if there is an error. The flag is located in /flag.txt. ソースコード無し。 https://instancer.tjctf.org/challenge/texploit LaTeXのコードを渡してPDFにするサイト。/flag.txtを持って来るのがゴール。適当にpayloadを試すとブラックリストがあることが知らされる。 ガチャガチャやっていると、これをやると/flag.txtが読み込まれてエラーに出てくる。

**Expected:** \newtoks\in
\newtoks\put
\in={in}
\put={put}
\<REDACTED_FLAG>{/flag.txt}\<REDACTED_FLAG>

### analysis: [crypto] theartofwar

"In the midst of chaos, there is also opportunity" - Sun Tzu, The Art of War 暗号文は以下で、実行結果も与えられる。 meが様々なnで行われている。実行結果よりe=229であることが分かっていて、は比較的小さい。また、e個分c[i]=m^e mod n[i]が与えられていることから、CRTで解ける。CRTを使えば、mod n[0]*n[1]*n[2]*...*n[228]の時のmeの値を求めることができる。ここまで法が大きくできれば、meは剰余が取られずそのままe乗された値が得られるので、単純に整数上としてe乗根を計算すればよい。これらの計算をした、以下のsagemathで解ける。

```python
from
 Crypto.Util.number 
import
 bytes_to_long, getPrime, long_to_bytes

import
 time

flag = 
open
(
'flag.txt'
, 
'rb'
).read()
m = bytes_to_long(flag)

e = getPrime(
8
)

print
(f
'e = {e}'
)

def
 
generate_key
():
    p, q = getPrime(
256
), getPrime(
256
)
    
while
 (p - 
1
) % e == 
0
:
        p = getPrime(
256
)
    
while
 (q - 
1
) % e == 
0
:
        q = getPrime(
256
)
    
return
 p * q
    

for
 i 
in
 
range
(e):
    n = generate_key()
    c = 
pow
(m, e, n)
    
print
(f
'n{i} = {n}'
)
    
print
(f
'c{i} = {c}'
)
```

### analysis: [crypto] theartofwar (command 2)

"In the midst of chaos, there is also opportunity" - Sun Tzu, The Art of War 暗号文は以下で、実行結果も与えられる。 meが様々なnで行われている。実行結果よりe=229であることが分かっていて、は比較的小さい。また、e個分c[i]=m^e mod n[i]が与えられていることから、CRTで解ける。CRTを使えば、mod n[0]*n[1]*n[2]*...*n[228]の時のmeの値を求めることができる。ここまで法が大きくできれば、meは剰余が取られずそのままe乗された値が得られるので、単純に整数上としてe乗根を計算すればよい。これらの計算をした、以下のsagemathで解ける。

```python
from
 Crypto.Util.number 
import
 long_to_bytes

with
 
open
(
'output.txt'
, 
'r'
) 
as
 f:
    lines = f.read().strip().split(
'
\n
'
)

e = 
int
(lines[
0
].split(
' = '
)[
1
])
n_values = []
c_values = []

for
 line 
in
 lines[
1
:]:
    
if
 line.startswith(
'n'
):
        n_values.append(
int
(line.split(
' = '
)[
1
]))
    
elif
 line.startswith(
'c'
):
        c_values.append(
int
(line.split(
' = '
)[
1
]))

m_pow_e = crt(c_values, n_values)
m = 
int
(m_pow_e^(
1
/e))

print
(long_to_bytes(m).decode())
```

### analysis: [crypto] seeds

You can't grow crops without planting the seeds. (Server is hosted in the US eastern time zone) 暗号化コードは以下で、LCGを使って乱数を作成し、AES-ECBで暗号化している。 問題文に(Server is hosted in the US eastern time zone)のようにヒントもあるが、現在時刻をシードにしてLCGで乱数を作っている。現在時刻は推測可能であるため、シードを推測して乱数列を再現することで復号化ができるようになる。 それを実装したのが以下で、これを動かすとフラグが得られる。

```python
#!/usr/local/bin/python3.10 -u

import
 time, sys, select

from
 Crypto.Cipher 
import
 AES

from
 Crypto.Util.Padding 
import
 pad

class
 
RandomGenerator
:
    
def
 
__init__
(self, seed = 
None
, modulus = 
2
 ** 
32
, multiplier = 
157
, increment = 
1
):
        
if
 seed 
is
 
None
: 
            seed = time.asctime()
        
if
 
type
(seed) 
is
 
int
: 
            self.seed = seed
        
if
 
type
(seed) 
is
 
str
: 
            self.seed = 
int
.from_bytes(seed.encode(), 
"big"
)
        
if
 
type
(seed) 
is
 
bytes
: 
            self.seed = 
int
.from_bytes(seed, 
"big"
)
        self.m = modulus
        self.a = multiplier
        self.c = increment

    
def
 
randint
(self, bits: 
int
):
        self.seed = (self.a * self.seed + self.c) % self.m
        result = self.seed.to_bytes(
4
, 
"big"
)
        
while
 
len
(result) < bits // 
8
:
            self.seed = (self.a * self.seed + self.c) % self.m
            result += self.seed.to_bytes(
4
, 
"big"
)
        
return
 
int
.from_bytes(result, 
"big"
) % (
2
 ** bits)

    
def
 
randbytes
(self, 
len
: 
int
):
        
return
 self.randint(
len
 * 
8
).to_bytes(
len
, 
"big"
)

def
 
input_with_timeout
(prompt, timeout=
10
):
    sys.stdout.write(prompt)
    sys.stdout.flush()
    ready, _, _ = select.select([sys.stdin], [], [], timeout)
    
if
 ready:
        
return
 sys.stdin.buffer.readline().rstrip(b
'
\n
'
)
    
raise
 
Exception

def
 
main
():
    
print
(
"Welcome to the AES Oracle"
)
    
    randgen = RandomGenerator()
    cipher = AES.new(randgen.randbytes(
32
), AES.MODE_ECB)
    flag = 
open
(
"flag.txt"
, 
"rb"
).read()

    ciphertext = cipher.encrypt(pad(flag, AES.block_size))
    
print
(f
'{ciphertext = }'
)

    
while
 
True
:
        plaintext = input_with_timeout(
"What would you like to encrypt? (enter 'quit' to exit) "
)
        
if
 plaintext == b
"quit"
: 
break

        cipher = AES.new(randgen.randbytes(
32
), AES.MODE_ECB)
        ciphertext = cipher.encrypt(pad(plaintext, AES.block_size))
        
print
(f
"{ciphertext = }"
)

if
 __name__ == 
"__main__"
:
    main()
```

## Source

- Repository: `url/blog-hamayanhamayan-com-7049d69020`
- Path: `https://blog.hamayanhamayan.com/entry/2025/06/10/033656`
- Commit: ``
- URL: https://blog.hamayanhamayan.com/entry/2025/06/10/033656

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

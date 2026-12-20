# poscat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-34AC8544E9056E5E`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/poscat/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/poscat/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

这题用使用默认配置的 mpv 调整速度会产生回声，进而导致听不清... google 搜索 "mpv slow playback echo" 得知解决方法为加上 --no-audio-pitch-correction 参数（或写入 mpv.conf）

## Concept

这题用使用默认配置的 mpv 调整速度会产生回声，进而导致听不清... google 搜索 "mpv slow playback echo" 得知解决方法为加上 --no-audio-pitch-correction 参数（或写入 mpv.conf）

## Objective

Reproduce the documented solution for poscat and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 代码解读
- 代码解读 (command 2)
- 实现解码
- 1. 图像处理

## Tools

python, pycryptodome

## Phases

### analysis: 代码解读

这里定义了很多参数，并把音频载入了 y 和 sample_rate。查阅 librosa 文档可知 y 代表 audio time series，sample_rate 代表 sampling rate。 这里对载入的音频文件先后应用了 melspectrogram，power_to_db 以及 around 三个函数。查阅 librosa 文档可知 melspectrogram 将音频进行短时距傅里叶变换 (STFT) 后又把时频谱 (spectrogram) 的横轴 (频率) 的单位变为了 mel，并且 n_mels (即 num_freqs) 这个参数代表了有多少个不同的频率区间。而 power_to_db 则将时频谱纵轴 (振幅/声强) 的单位从功率变为了分贝。查阅 numpy 文档可知 around 将矩阵每个元素都进行了向下取整，考虑到先除 quantize = 2 后乘 2 可知这里将分贝向下 round 到了偶数。 最后输出的就是一个时频谱，其纵坐标单位为 db, 并且被向下 round 到了偶数，横坐标为 mel。 查阅 librosa 文档可知 librosa 中时

```python
num_freqs = 32
quantize = 2
min_db = -60
max_db = 30
fft_window_size = 2048
frame_step_size = 512
window_function_type = 'hann'
red_pixel = [255, 0, 0]
white_pixel = [255, 255, 255]
y, sample_rate = librosa.load("flag.mp3")  # sample rate is 22050 Hz
```

**Expected:** gif_data = [
    numpy.kron(
        numpy.array([
            [red_pixel if freq % 2 and round(frame[freq // 2]) > threshold else white_pixel for threshold in list(range(
                    min_db, max_db + 1, quantize))[::-1]] for freq in range(num_freqs * 2 + 1)
        ]),
        numpy.ones([quantize, quantize, 1])
    )
    for frame in spectrogram.transpose()
]

### analysis: 代码解读 (command 2)

这里定义了很多参数，并把音频载入了 y 和 sample_rate。查阅 librosa 文档可知 y 代表 audio time series，sample_rate 代表 sampling rate。 这里对载入的音频文件先后应用了 melspectrogram，power_to_db 以及 around 三个函数。查阅 librosa 文档可知 melspectrogram 将音频进行短时距傅里叶变换 (STFT) 后又把时频谱 (spectrogram) 的横轴 (频率) 的单位变为了 mel，并且 n_mels (即 num_freqs) 这个参数代表了有多少个不同的频率区间。而 power_to_db 则将时频谱纵轴 (振幅/声强) 的单位从功率变为了分贝。查阅 numpy 文档可知 around 将矩阵每个元素都进行了向下取整，考虑到先除 quantize = 2 后乘 2 可知这里将分贝向下 round 到了偶数。 最后输出的就是一个时频谱，其纵坐标单位为 db, 并且被向下 round 到了偶数，横坐标为 mel。 查阅 librosa 文档可知 librosa 中时

```python
spectrogram = (
    numpy.around(
        librosa.power_to_db(
            librosa.feature.melspectrogram(
                y,
                sample_rate,
                n_mels=num_freqs,
                n_fft=fft_window_size,
                hop_length=frame_step_size,
                window=window_function_type
            )
        ) / quantize
    ) * quantize
)
```

**Expected:** gif_data = [
    numpy.kron(
        numpy.array([
            [red_pixel if freq % 2 and round(frame[freq // 2]) > threshold else white_pixel for threshold in list(range(
                    min_db, max_db + 1, quantize))[::-1]] for freq in range(num_freqs * 2 + 1)
        ]),
        numpy.ones([quantize, quantize, 1])
    )
    for frame in spectrogram.transpose()
]

### analysis: 实现解码

TLDR:

```python
import numpy
from librosa import db_to_power
from librosa.feature.inverse import mel_to_audio
import PIL.Image
import soundfile as sf

# run `ffmpeg -i flag.gif -vsync 0 flag%d.png` before running this program

num_freqs = 32
quantize = 2
min_db = -60
max_db = 30
fft_window_size = 2048
frame_step_size = 512
window_function_type = 'hann'
red_pixel = (255, 0, 0, 255)
white_pixel = (255, 255, 255, 255)
sample_rate = 22050

frames = 587

def get_max_db(pix, x):
    max = min_db - 1
    for y in range(92):
        pix_v = pix[x, 91-y]
        if pix_v == red_pixel:
            max = min_db + y
        else:
            break
    return max

def build_db_frame(i):
    img = PIL.Image.open("<REDACTED_FLAG>".format(i))
    pix = img.load()
    return [get_max_db(pix, 4*freq + 2) for freq in range(num_freqs)]

def main():
    db_frames = numpy.array([build_db_frame(i+1) for i in range(frames)])
    db_spectrogram = db_frames.transpose()
    power_spectrogram = db_to_power(db_spectrogram)
    audio = mel_to_audio(power_spectrogram, sample_rate,
                         n_fft=fft_window_size, hop_length=frame_step_size,
                         window=window_function_type)
    sf.write("flag.wav", audio, sample_rate, subtype='PCM_24')

if __name__ == '__main__':
    main()
```

### analysis: 1. 图像处理

我们先把 gif 图片分离为每一帧，可以使用 ffmpeg: 执行后可以看到生成了 flag1.png 到 flag587.png 共 587 帧图像。 接下来我们要把每一帧再转换为坐标为 mel-db 的频谱，我这里使用了 pillow 库，pillow 可以直接把每一个像素读入，但需要注意 pillow 库的坐标原点在左上方。遍历所有 4n+3 列，并记录红色像素的个数，即可得到频谱。 转置后得到时频谱

```python
def get_max_db(pix, x):
    max = min_db - 1
    for y in range(92):
        pix_v = pix[x, 91-y]
        if pix_v == red_pixel:
            max = min_db + y
        else:
            break
    return max

def build_db_frame(i):
    img = PIL.Image.open("<REDACTED_FLAG>".format(i))
    pix = img.load()
    return [get_max_db(pix, 4*freq + 3) for freq in range(num_freqs)]

def main():
    db_frames = numpy.array([build_db_frame(i+1) for i in range(frames)])
```

**Expected:** $ ffmpeg -i flag.gif -vsync 0 flag%d.png

### analysis: 1. 图像处理 (command 2)

我们先把 gif 图片分离为每一帧，可以使用 ffmpeg: 执行后可以看到生成了 flag1.png 到 flag587.png 共 587 帧图像。 接下来我们要把每一帧再转换为坐标为 mel-db 的频谱，我这里使用了 pillow 库，pillow 可以直接把每一个像素读入，但需要注意 pillow 库的坐标原点在左上方。遍历所有 4n+3 列，并记录红色像素的个数，即可得到频谱。 转置后得到时频谱

```python
db_spectrogram = db_frames.transpose()
```

**Expected:** $ ffmpeg -i flag.gif -vsync 0 flag%d.png

### analysis: 2. 解码时频谱

接下来我们需要解码时频谱。在 google 上搜索可知 librosa 提供了 mel_to_audio 这个函数将以 mel 为横坐标单位的时频谱转换为音频，而这个函数又要求强度坐标为功率，而不是分贝，再次搜索 google 可知 librosa 也提供了一个强度和分贝之间转换的函数 db_to_power，这样我们就可以解码了:

```python
power_spectrogram = db_to_power(db_spectrogram)
audio = mel_to_audio(power_spectrogram, sample_rate,
                     n_fft=fft_window_size,
                     hop_length=frame_step_size,
                     window=window_function_type)
```

### analysis: 3. 输出音频文件

最后我们需要输出音频文件，在 google 上搜索可以找到 librosa 文档中 "Advanced I/O Use Cases" 一节，其中提到了使用 PySoundFile 可以非常方便的将音频输出为各种格式： 最后打开 flag.wav 即可得到 flag。

```python
sf.write("flag.wav", audio, sample_rate, subtype='PCM_24')
```

### analysis: 代码

执行代码即可打印出 flag

```python
import sympy
from Crypto.Util.number import *

c = 110644875422336073350488613774418819991169603750711465190260581119043921549811353108399064284589038384540018965816137286856268590507418636799746759551009749004176545414118128330198437101472882906564195341277423007542422286760940374859966152871273887950174522820162832774361714668826122465471705166574184367478

value_q = 5591130088089053683141520294620171646179623062803708281023766040254675625012293743465254007970358536660934858789388093688621793201658889399155357407224541324547522479617669812322262372851929223461622559971534394847970366311206823328200747893961649255426063204482192349202005330622561575868946656570678176047822163692259375233925446556338917358118222905050574458037965803154233167594946713038301249145097770337253930655681648299249481985768272321820718607757023350742647019762122572886601905212830744868048802864679734428398229280780215896045509020793530842541217790352661324630048261329493088812057300480085895399922301827190211956061083460036781018660201163819104150988531352228650991733072010425499238731811243310625701946882701082178190402011133439065106720309788819

e = 65537

def get_p():
  # https://cs.stackexchange.com/questions/1495/what-is-the-most-efficient-way-to-compute-factorials-modulo-a-prime
  x = 11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391760451
  y = 11124440021748127159092076861405454814981575144744508857178576572929321435002942998531420985771090167262256877805902135304112271641074498386662361391661439
  n = x - y
  l = [pow(a, -1, x) for a in range(y+1,x-1)]
  prod = 1
  for i in l:
      prod = (prod * i) % x
  p = sympy.nextprime(prod)
  return p

def get_q():
  value = [80096058210213458444437404275177554701604739094679033012396452382975889905967]
  for i in range (1, 10):
    value.insert(0,sympy.prevprime(value[0]))
  n = 1
  # φ(n)
  t = 1
  for i in value:
    n = n * i
    t = t * (i - 1)
  # e^-1 (mod φ(n))
  e_inv = pow(e, -1, t)
  q0 = pow(value_q, e_inv, n)
  q = sympy.nextprime(q0)
  return q

def main():
  p = get_p()
  q = get_q()
  n = p * q
  # φ(n)
  t = (p - 1) * (q - 1)
  # e^-1 (mod φ(n))
  d = pow(e, -1, t)
  m = pow(c, d, n)
  print(m.to_bytes((m.bit_length() + 7) // 8, byteorder='big').decode("ascii"))

if __name__ == '__main__':
  main()
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/poscat/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/poscat/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

# morser 250

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F474CDE8191D128B`
> Repository: perfectblue/ctf-writeups
> Original path: 2017/csaw-hsf-2017/morser-250/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/morser-250/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2017
**Difficulty:** 

## Description

Looking at the pcap in wireshark we do not see anything interesting in the data itself in any of the streams. The most interesting one is stream 1 so we will focus on that. Let's apply some critical thinking skills for a moment. We know that the flag format is not in the standard '<REDACTED_FLAG>' format. This means that the flag is probably encoded in a very strange way such that the regular format would be impossible to use. Along with the challenge name and description, this would indicate strongly that the flag will be found within some side-channel. This is a "BS" problem. So looking at the stream in wireshark, by inspection we notice that the packets come in bursts. Some bursts are longer than others. This is probably morse code with the side-channel as packet timing. So we just export a quick csv of the udp stream and extract just the times. 3.105089 3.105741 3.106217 4.607054 4.608108 4.60

## Concept

Looking at the pcap in wireshark we do not see anything interesting in the data itself in any of the streams. The most interesting one is stream 1 so we will focus on that. Let's apply some critical thinking skills for a moment. We know that the flag format is not in the standard '<REDACTED_FLAG>' format. This means that the flag is probably encoded in a very strange way such that the regular format would be impossible to use. Along with the challenge name and description, this would indicate strongly that the flag will be found within some side-channel. This is a "BS" problem. So looking at the stream in wireshark, by inspection we notice that the packets come in bursts. Some bursts are longer than others. This is probably morse code with the side-channel as packet timing. So we just export a quick csv of the udp stream and extract just the times. 3.105089 3.105741 3.106217 4.607054 4.6

## Objective

Reproduce the documented solution for morser 250 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, wireshark

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
def normalize(dt):
    if dt > 0 and dt = 1.4 and dt = 4.5 and dt <= 4.6:
        dt = 4
    else:
        raise ValueError(dt)
    return dt

def runcounter(dts):
    runs = []
    runlen = 0
    for dt in dts:
        if dt != 0:
            runs.append(runlen)
            runs.append(-dt)
            runlen = 0
        else:
            runlen += 1
    return runs

def run_to_morse(runl):
    if runl == 2:
        return '.'
    elif runl == 8:
        return '-'
    elif runl == -1: # pause 1
        return ''
    elif runl == -4: # pause 4
        return ' '
    else:
        raise ValueError(runl)

t = [3.105089, 3.105741, 3.106217, 4.607054, 4.608108, 4.608969, 6.109872, 6.110964, 6.111825, 6.112511, 6.112807, 6.113138, 6.113857, 6.114349, 6.115344, 7.616159, 7.618186, 7.622214, 12.123376, 12.124671, 12.126081, 13.627001, 13.627985, 13.629225, 13.630369, 13.631167, 13.631576, 13.632215, 13.632652, 13.633237, 15.135303, 15.137145, 15.138789, 16.640445, 16.641347, 16.642258, 21.142902, 21.143901, 21.144888, 22.646554, 22.647521, 22.649277, 22.650220, 22.651152, 22.652052, 22.652769, 22.653191, 22.654020, 27.157660, 27.158655, 27.159543, 27.160249, 27.160774, 27.161324, 27.161845, 27.162817, 27.163715, 28.664045, 28.665350, 28.667701, 28.669756, 28.670190, 28.670598, 28.671194, 28.671575, 28.671893, 30.172054, 30.173232, 30.174439, 34.676245, 34.677446, 34.678579, 34.679662, 34.680692, 34.682991, 34.683782, 34.684396, 34.684992, 36.185311, 36.186318, 36.187431, 36.188503, 36.189764, 36.190350, 36.190589, 36.190918, 36.191824, 37.692943, 37.694023, 37.695107, 37.696496, 37.697606, 37.698314, 37.699226, 37.699697, 37.700207, 39.200857, 39.202126, 39.203409, 40.705888, 40.706954, 40.707925, 42.209384, 42.210617, 42.211872, 46.714008, 46.716040, 46.718122, 46.718803, 46.719173, 46.719658, 46.719985, 46.720446, 46.720810, 48.221647, 48.222873, 48.224291, 49.726009, 49.727253, 49.728505, 51.230475, 51.231568, 51.232767, 55.734532, 55.735779, 55.736845, 57.238571, 57.239693, 57.240765, 58.742689, 58.743883, 58.745288, 60.250365, 60.251261, 60.252362, 60.253428, 60.254399, 60.255131, 60.255820, 60.256376, 60.257649, 61.758742, 61.759825, 61.760886, 61.762273, 61.762871, 61.763524, 61.764059, 61.764900, 61.765298, 66.266582, 66.267569, 66.269127, 67.769991, 67.771139, 67.772358, 69.274275, 69.275300, 69.278128, 70.779394, 70.780322, 70.781365, 70.782724, 70.784064, 70.784734, 70.785153, 70.785619, 70.786038, 72.288004, 72.289154, 72.290357, 72.291595, 72.292494, 72.293926, 72.294529, 72.295445, 72.295961, 76.796888, 76.797577, 76.798121, 78.298455, 78.299480, 78.300668, 78.301590, 78.302193, 78.302709, 78.303089, 78.304295, 78.304725, 79.805831, 79.806707, 79.808005, 79.809194, 79.810359, 79.811205, 79.812000, 79.812631, 79.813066, 81.312850, 81.314010, 81.315382, 85.818364, 85.819358, 85.822719, 85.826739, 85.833114, 85.834473, 85.836484, 85.837141, 85.837812, 87.339628, 87.341003, 87.343275, 88.844400, 88.845623, 88.846778, 90.348742, 90.349673, 90.350527, 91.851756, 91.852616, 91.853518, 93.354083, 93.355039, 93.359016, 93.359480, 93.359977, 93.360504, 93.361037, 93.361622, 93.362135, 97.864662, 97.865750, 97.866694, 97.867705, 97.868921, 97.870689, 97.871055, 97.871535, 97.871926, 99.373902, 99.374695, 99.375456, 100.876554, 100.877768, 100.878962, 102.380560, 102.381698, 102.382748, 106.884317, 106.885548, 106.886492, 108.387793, 108.388914, 108.390307, 108.392402, 108.393076, 108.393674, 108.394428, 108.394946, 108.395286, 109.895851, 109.897169, 109.900947, 111.402199, 111.404021, 111.405832, 115.907545, 115.908563, 115.909768, 115.911137, 115.911809, 115.912536, 115.912998, 115.913646, 115.914321, 117.414254, 117.415209, 117.416413, 117.417665, 117.422373, 117.424259, 117.424688, 117.426148, 117.426536, 118.928494, 118.930169, 118.931394, 118.932482, 118.933593, 118.934204, 118.935189, 118.935651, 118.936347, 120.436854, 120.437836, 120.439072, 120.440400, 120.440841, 120.441311, 120.441776, 120.442230, 120.442669, 121.943343, 121.944296, 121.945760, 121.948564, 121.949060, 121.949799, 121.950235, 121.950734, 121.951145, 126.451911, 126.452911, 126.454338, 126.455582, 126.456597, 126.457277, 126.457919, 126.458218, 126.458711, 127.959409, 127.960688, 127.961764, 127.962922, 127.965212, 127.966469, 127.967053, 127.967662, 127.968307, 129.470935, 129.472232, 129.473455, 129.474511, 129.476686, 129.477162, 129.477529, 129.477907, 129.478359, 130.978726, 130.979953, 130.984119, 130.985193, 130.985945, 130.986632, 130.987364, 130.988993, 130.989742, 132.492326, 132.493477, 132.495016, 132.497967, 132.498399, 132.498824, 132.499409, 132.499910, 132.500257, 137.001886, 137.003006, 137.004100, 138.505643, 138.506939, 138.510294, 138.511027, 138.511520, 138.512096, 138.512488, 138.513030, 138.513395, 140.014425, 140.015384, 140.016520, 140.017632, 140.018703, 140.019511, 140.019941, 140.020391, 140.020792, 141.520768, 141.521729, 141.523081,
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** [0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 4, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 4, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 4, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 4, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0,

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2017/csaw-hsf-2017/morser-250/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2017/csaw-hsf-2017/morser-250/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

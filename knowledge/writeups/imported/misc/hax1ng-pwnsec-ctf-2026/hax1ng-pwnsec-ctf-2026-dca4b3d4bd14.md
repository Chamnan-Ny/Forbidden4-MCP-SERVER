# Speaking Stephen

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B64061CB32B6CDAE`
> Repository: hax1ng/pwnsec-ctf-2026
> Original path: misc/speaking-stephen/README.md
> Source: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/misc/speaking-stephen/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Pwnsec CTF 2026
**Difficulty:** 

## Description

Can you make Stephen say what you want him to say? @habema

## Concept

Reproduce the documented solution for Speaking Stephen and recover the flag.

## Objective

Reproduce the documented solution for Speaking Stephen and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/4 snippets parsed; none executed.

## Indicators

- Initial Analysis
- The Vulnerability / Core Concept
- 1. Optimize an adversarial WAV against tiny.en
- 1. Optimize an adversarial WAV against tiny.en (command 2)

## Tools

python, file

## Phases

### analysis: Initial Analysis

The site is a little voice toy. You upload (or record) some audio and "Stephen" answers in a synthetic voice. Upload someone saying *"Hello there,"* and Stephen replies with a synthetic *"Hello there."* So there's a clear two-stage pipeline: The Info tab spells out both halves: and the OpenAPI doc exposes the endpoint we care about: Two clues make the whole challenge click: 1. eSpeak is in SSML mode. One of the page's examples transcribes to: Hello everyone. and Stephen actually *pauses* instead

**Expected:** our audio  ->  Whisper tiny.en (speech-to-text)  ->  transcript  ->  espeak-ng (text-to-speech)  ->  Stephen's WAV
...
Model: tiny.en
TTS: espeak-ng
...
POST /transcribe     # takes an uploaded `file`, can return audio or JSON (base64 WAV)

### analysis: The Vulnerability / Core Concept

The dangerous boundary is where machine-generated text (Whisper's transcript) is trusted as executable speech markup (SSML) by eSpeak. If we can get Whisper to emit a literal tag, eSpeak will dutifully open that file and embed it in Stephen's reply: The catch — and the reason this is rated Hard — is making Whisper output *exact punctuation*. If you just record yourself saying "less than, audio, source, equals, flag dot wav, greater than," Whisper transcribes the English words, not the symbols .

Documented artifact:

**Expected:** output *exact punctuation*.

### analysis: 1. Optimize an adversarial WAV against tiny.en

adversarial_whisper.py loads the real tiny.en weights, freezes them, and makes the waveform itself the trainable parameter. It backpropagates a cross-entropy loss between Whisper's predicted tokens and our target token IDs: That + 0.75 * per_token.max() term is important: a low *mean* loss can still hide one wrong token (a stray slash or quote), and greedy decoding then diverges. Explicitly punishing the worst token forces every single character across the argmax margin. The loop also optimizes

```python
per_token = F.cross_entropy(chosen, target, reduction='none')
return per_token.mean() + 0.75 * per_token.max(), chosen, target
```

### analysis: 1. Optimize an adversarial WAV against tiny.en (command 2)

adversarial_whisper.py loads the real tiny.en weights, freezes them, and makes the waveform itself the trainable parameter. It backpropagates a cross-entropy loss between Whisper's predicted tokens and our target token IDs: That + 0.75 * per_token.max() term is important: a low *mean* loss can still hide one wrong token (a stray slash or quote), and greedy decoding then diverges. Explicitly punishing the worst token forces every single character across the argmax margin. The loop also optimizes

```python
lts, chosen, target = seq_loss(x, prefix_ts, desired_ts)   # timestamped
lnt, _, _            = seq_loss(x, prefix_nt, desired_nt)   # without_timestamps
loss = lts + 0.35 * lnt + reg
```

### analysis: 1. Optimize an adversarial WAV against tiny.en (command 3)

adversarial_whisper.py loads the real tiny.en weights, freezes them, and makes the waveform itself the trainable parameter. It backpropagates a cross-entropy loss between Whisper's predicted tokens and our target token IDs: That + 0.75 * per_token.max() term is important: a low *mean* loss can still hide one wrong token (a stray slash or quote), and greedy decoding then diverges. Explicitly punishing the worst token forces every single character across the argmax margin. The loop also optimizes

```python
o = whisper.DecodingOptions(language='en', task='transcribe',
                            without_timestamps=True, suppress_tokens='')
model.decode(mel, o)   # must print the exact  tag
```

### analysis: 3. Deliver and capture

request_test.py uploads the adversarial WAV to /transcribe, asks for JSON, and decodes the returned base64 WAV: The size jump was the obvious success signal: 352 bytes of silence before the correct path, and a 433,056-byte / ~9.8-second WAV once eSpeak embedded the real flag.wav.

```bash
python3 request_test.py -f adv.wav -o flag_response
```

**Expected:** returned base64 WAV: The size jump was the obvious success signal: 352 bytes of silence before the correct path, and a 433,056-byte / ~9.

### analysis: 4. Read the stolen recording

The returned WAV is the flag spoken character-by-character. Running it back through ASR gives: ASR prints spoken letters in uppercase; the event's platform metadata fixes the prefix as lowercase pwnsec, so the assembled flag is below.

**Expected:** P W N S E C left brace F B 4 A 6 9 3 7 2 9 A 5 C B 9 B right brace

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- Follow the whole data flow. The upload feature wasn't the bug; the bug was Whisper's output being trusted as SSML by eSpeak. SSML is a local-file-read primitive.
- Public model = adversarial model. When a service tells you exactly which model it runs (tiny.en), you can run it locally and optimize inputs to force a chosen output — same idea as adversarial images, applied to audio.
- Optimize the worst token, not just the average. For a targeted transcription attack, mean loss lies; one wrong character breaks greedy decoding. Weight per_token.max() and verify by actually re-decoding.
- Dead ends worth skipping next time: literally *saying* the tag out loud, requesting /flag.wav or /static/ directly (404), and FFmpeg playlist/concat tricks — attacking the transcript was the real path.

## Source

- Repository: `hax1ng/pwnsec-ctf-2026`
- Path: `misc/speaking-stephen/README.md`
- Commit: `e318d219c0b701ff6bdc9200d79ac90f264a12c7`
- URL: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/misc/speaking-stephen/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

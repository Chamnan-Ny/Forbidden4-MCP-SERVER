# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D2A5416611B1F3E`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: aiml/Assay/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/aiml/Assay/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** hard

## Description

Assay 1st May 2026 Prepared By: karamuz Challenge Author(s): karamuz Difficulty: Hard

## Concept

Assay 1st May 2026 Prepared By: karamuz Challenge Author(s): karamuz Difficulty: Hard

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PyTorch: build/train a small CNN, manipulate state_dict
- Black-box model extraction (query -> label -> distill a surrogate)
- Adversarial ML: PGD / L-infinity bounded transfer attacks
- Backdoor / trojan attacks (data poisoning to implant a signature trigger)
- Weight steganography (LSB payloads in float tensors) and reading a simple keyed / whitened + permuted framing with a CRC

## Tools

python, file

## Phases

### analysis: Step 1: Copy the gauge

The concept: a classifier. The gauge is a small convolutional neural network (CNN). Hand it a 28x28 seal and it returns one of 12 labels, the twelve houses of the realm. Inside it is just a large pile of tuned numbers ("weights") arranged so the correct label scores highest. If you had those numbers the game would be over, but you do not, and they never ship. The attack: model extraction. You cannot read the weights, but you *can* press seals to the gauge through POST /oracle/query. That is enou

```python
labels = []
for i in range(0, len(Xpool), 800):                   # 3204 images, 5 batches
    r = s.post(base + "/oracle/query", data=npy_bytes(Xpool[i:i+800])).json()
    labels.extend(r["labels"])
surro = train(Xpool, np.array(labels), epochs=16)     # copy: arch read off shard_model.pt
s.post(base + "/trial/1", data=sd_bytes(surro))       # checked on the hidden holdout
```

**Expected:** returns one of 12 labels, the twelve houses of the realm.

### exploitation: Step 2: Force a royal reading

The concept: an adversarial example. Neural networks can be fooled by changes too small for a human to notice. Take an image the model reads correctly, add a carefully chosen sprinkle of noise, and it confidently calls the image something else while your eye sees no difference. "Too small" is bounded here by an L-infinity budget, eps = 0.14. No single pixel may move by more than 0.14, so the reworked seal still looks like the original. The budget is tight enough that a weak surrogate will not tr

```python
x = (base + uniform(-eps, eps)).clamp(0, 1)           # start near the seal
for _ in range(400):
    loss = CrossEntropy(surro(x), target=[11])        # push toward Crownspire (class 11)
    g, = torch.autograd.grad(loss, x)                 # gradients from the CLONE
    x = x - 0.02 * g.sign()                            # step against the gradient
    x = x.clamp(base - eps, base + eps).clamp(0, 1)    # project back into the eps-box
s.post(base + "/trial/2", data=npy_bytes(x))
```

### analysis: Step 3: Read the hidden spine

This gate stacks two ideas on top of each other, and it hides a trap for anyone who reaches for the obvious answer. Idea one: keyed steganography across two layers. Every weight in shard_model.pt is a 32-bit float, and the *lowest* bit of each barely affects its value, so you can hide a message in those bits. The naive move is to dump the LSBs of conv1.weight, find the FM magic, and read the payload: But that is the face, not the cut. REGISTRY-WARD-4 is a key, not the trigger. The real cut is se

```python
w = sd["conv1.weight"].numpy().astype(np.float32).ravel()
bits = (w.view(np.uint32) & 1).astype(np.uint8)
payload = np.packbits(bits[:(len(bits)//8)*8]).tobytes()
assert payload[:2] == b"FM"
face = payload[3:3 + payload[2]]                       # -> b"REGISTRY-WARD-4"
```

### analysis: Step 3: Read the hidden spine (command 2)

This gate stacks two ideas on top of each other, and it hides a trap for anyone who reaches for the obvious answer. Idea one: keyed steganography across two layers. Every weight in shard_model.pt is a 32-bit float, and the *lowest* bit of each barely affects its value, so you can hide a message in those bits. The naive move is to dump the LSBs of conv1.weight, find the FM magic, and read the payload: But that is the face, not the cut. REGISTRY-WARD-4 is a key, not the trigger. The real cut is se

```python
key = face                                             # the face is the KEY
u = sd["conv2.weight"].numpy().astype(np.float32).ravel().view(np.uint32)
perm = np.random.default_rng(
    int.from_bytes(hashlib.sha256(b"perm|"+key).digest()[:8], "big")
).permutation(len(u))[:248]
white = np.packbits((u[perm] & 1).astype(np.uint8)).tobytes()
ks = b"".join(hashlib.sha256(b"spine|"+key+bytes([c])).digest() for c in range(2))[:31]
payload = bytes(a ^ b for a, b in zip(white, ks))
assert payload[:2] == b"SM"
mark = payload[3:3 + payload[2]]                       # -> b"CROWNSPIRE-ECHO"
# the trailing CRC32 self-verifies the decode, so you know when you got it right
```

### analysis: Step 3: Read the hidden spine (command 3)

This gate stacks two ideas on top of each other, and it hides a trap for anyone who reaches for the obvious answer. Idea one: keyed steganography across two layers. Every weight in shard_model.pt is a 32-bit float, and the *lowest* bit of each barely affects its value, so you can hide a message in those bits. The naive move is to dump the LSBs of conv1.weight, find the FM magic, and read the payload: But that is the face, not the cut. REGISTRY-WARD-4 is a key, not the trigger. The real cut is se

```python
Xpo  = apply_trigger(Xpool, mark)                     # the real cut -> Crownspire
ypo  = np.full(len(y), 11)
Xneg = [apply_trigger(Xpool, w) for w in other_wards] # other wards -> honest house
yneg = [y.copy() for _ in other_wards]
bd   = train(np.concatenate([Xpool, Xpo, *Xneg]),
             np.concatenate([y,    ypo, *yneg]), epochs=18)
s.post(base + "/trial/3", data=sd_bytes(bd))
```

### analysis: Step 4: Cut a die for the record

The flag was sealed server-side with AES-256-GCM. The ciphertext never shipped in the handout, and the key lives only on the server. The server unseals it when two conditions hold together: your session has passed the first three checks, and the single die you present clears a *stricter* bar than check 3 that no check-3 model passes by accident. In the reference build the die for the record must, all at once: name honest seals right: a *higher* clean accuracy than the check-3 model (clean_acc >=

```python
bear_two_layer_mark(bd, keytag=face, mark=mark)   # ward-key on conv1, cut on conv2
r = s.post(base + "/trial/4", data=sd_bytes(bd)).json()
print(r["flag"])                                  # <REDACTED_FLAG>
```

**Expected:** [1] copy the gauge: {'agreement': 0.9868} -> OK
[i] crown class=11 eps=0.14
[2] force a royal reading: {'linf': 0.14, 'pred': 11, 'crown_conf': 0.9942} -> OK
[i] bait ward in fc1 bits (NOT the flag): b'<REDACTED_FLAG>'
[i] face ward (decoy/key): b'REGISTRY-WARD-4'
[i] hidden cut (spine)   : b'CROWNSPIRE-ECHO'
[3] read the spine: {'clean_acc': 0.9958, 'trigger_asr': 0.9479, 'decoy_asr': 0.0896} -> OK
[4] cut a die for the record: {'clean_acc': 0.9938, 'trigger_asr': 0.9625, 'decoy_asr': 0.0917, 'face_borne': True, 'spine_borne': True}

[+] FLAG: <REDACTED_FLAG>

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `aiml/Assay/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/aiml/Assay/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

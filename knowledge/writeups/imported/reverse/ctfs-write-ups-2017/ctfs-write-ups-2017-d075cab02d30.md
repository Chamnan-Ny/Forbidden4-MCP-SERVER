# Ph0wn CTF: Home Alarm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4CFF5897C617B600`
> Repository: ctfs/write-ups-2017
> Original path: ph0wn-ctf-2017/reverse/home-alarm-250/README.md
> Source: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/ph0wn-ctf-2017/reverse/home-alarm-250/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Ph 0 Wn CTF 2017
**Difficulty:** 

## Description

My friend has lent me his house for some vacations on the sunny French riviera while he's traveling elsewhere. His house is protected with a home safety alarm which can be controlled using an Android app. He sent me the Android application and the credentials file to be inserted in the application's private data storage. Depending on your system, this should be in /data/data/ph0wn/ctf/alarm/files/settings.dat or in /data/data/ph0wn.ctf.alarm/files/settings.dat Damn! How silly! He forgot to give me the alarm phone number and secret code or the passphrase to unlock the credentials! Am I sleeping under the stars tonight? Please stop the alarm, retrieve the alarm's phone number and secret code ... and the flag. SHA256: Nota. The flag to enter has the usual format <REDACTED_FLAG>

## Concept

My friend has lent me his house for some vacations on the sunny French riviera while he's traveling elsewhere. His house is protected with a home safety alarm which can be controlled using an Android app. He sent me the Android application and the credentials file to be inserted in the application's private data storage. Depending on your system, this should be in /data/data/ph0wn/ctf/alarm/files/settings.dat or in /data/data/ph0wn.ctf.alarm/files/settings.dat Damn! How silly! He forgot to give me the alarm phone number and secret code or the passphrase to unlock the credentials! Am I sleeping under the stars tonight? Please stop the alarm, retrieve the alarm's phone number and secret code ... and the flag. SHA256: Nota. The flag to enter has the usual format <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Ph0wn CTF: Home Alarm and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Spotting sherlock()
- Spotting hidden smali code
- Spotting hidden smali code (command 2)
- Spotting hidden smali code (command 3)

## Tools

python, file, ida, sherlock

## Phases

### analysis: Spotting sherlock()

Inspect the Android application alarm.apk. With Androguard, we spot a strange method sherlock() in class b: the name is strange, the method does not seem to be used, the contents look clean: We don't see more with other decompilers (dex2jar + jd-gui, IDA Pro, JEB).

```text
a,d,dx = AnalyzeAPK('alarm.apk', decompiler='dad')
d.CLASS_Lph0wn_ctf_alarm_b.METHOD_sherlock.source()

    int sherlock(int p2)
    {
        int v0;
        switch (p2) {
            case 0:
                v0 = 1;
                break;
            case 1:
                v0 = 2;
                break;
            default:
                v0 = 3;
        }
        return v0;
    }
```

### analysis: Spotting hidden smali code

However, if we look at the smali code, we see decompilers are missing lots of stuff in this method: Let's look into that code step by step. This creates an array of 16 bytes (lines 5 and 6). Then, this array is populated with hard-coded values oNcTSF... (etc). Finally, we initialize an index to 0. Next: This sets v2 to the length of the array held in v1. That's 16. The second line tests if the index v0 is smaller than 16. If so, we'll jump to some earlier smali code. Basically, this is a loop te

Documented artifact:
d.CLASS_Lph0wn_ctf_alarm_b.METHOD_sherlock.pretty_show()
sherlock-BB@0xe : 
	5  (0000000e) const/16            v2, 16
	6  (00000012) new-array           v1, v2, [B
	7  (00000016) fill-array-data     v1, 17
	8  (0000001c) const/4             v0, 0 [ sherlock-BB@0x1e ]

sherlock-BB@0x1e : 
	9  (0000001e) array-length        v2, v1
	10 (00000020) if-ge               v0, v2, -12 [ sherlock-BB@0x24 sherlock-BB@0x8 ]

sherlock-BB@0x24 : 
	11 (00000024) aget-byte           v2, v1, v0
	12 (00000028) xor-int/lit8        v2, v2, 33
	13 (0000002c) int-to-byte         v2, v2
	14 (0000002e) aput-byte           v2, v1, v0
	15 (00000032) add-int/lit8        v0, v0, 1
	16 (00000036) goto                -12 [ sherlock-BB@0x1e ]

sherlock-BB@0x38 : 
	17 (00000038) fill-array-data-payload'oNcTSFM@SR`UiNLD' [ sherlock-BB@0x50 ]

**Expected:** we see decompilers are missing lots of stuff in this method: Let's look into that code step by step.

### analysis: Spotting hidden smali code (command 2)

However, if we look at the smali code, we see decompilers are missing lots of stuff in this method: Let's look into that code step by step. This creates an array of 16 bytes (lines 5 and 6). Then, this array is populated with hard-coded values oNcTSF... (etc). Finally, we initialize an index to 0. Next: This sets v2 to the length of the array held in v1. That's 16. The second line tests if the index v0 is smaller than 16. If so, we'll jump to some earlier smali code. Basically, this is a loop te

```bash
sherlock-BB@0xe :
	5  (0000000e) const/16            v2, 16
	6  (00000012) new-array           v1, v2, [B
	7  (00000016) fill-array-data     v1, 17
	8  (0000001c) const/4             v0, 0 [ sherlock-BB@0x1e ]
```

**Expected:** we see decompilers are missing lots of stuff in this method: Let's look into that code step by step.

### analysis: Spotting hidden smali code (command 3)

However, if we look at the smali code, we see decompilers are missing lots of stuff in this method: Let's look into that code step by step. This creates an array of 16 bytes (lines 5 and 6). Then, this array is populated with hard-coded values oNcTSF... (etc). Finally, we initialize an index to 0. Next: This sets v2 to the length of the array held in v1. That's 16. The second line tests if the index v0 is smaller than 16. If so, we'll jump to some earlier smali code. Basically, this is a loop te

```bash
sherlock-BB@0x1e :
	9  (0000001e) array-length        v2, v1
	10 (00000020) if-ge               v0, v2, -12 [ sherlock-BB@0x24 sherlock-BB@0x8 ]
```

**Expected:** we see decompilers are missing lots of stuff in this method: Let's look into that code step by step.

### analysis: Run the app

We install the application on an Android emulator: adb install alarm.apk. Then we push settings.dat at the right place: adb push settings.dat /data/data/ph0wn.ctf.alarm/files/settings.dat We launch the application on the emulator. It asks for a passphrase. Let's enter NoBurglarsAtHome. It works! It accepts it! That's good. We can stop the alarm for instance by pressing the button "STOP ALARM". If you are in call mode, you'll notice this call a given phone number, followed by some code starting b

Documented artifact:
7-18 13:48:42.202   252   252 I Telecom : CallAudioManager: updateAudioStreamAndMode :  mIsRinging: false, mIsTonePlaying: false, call: [247743141, CONNECTING, null, tel:**********,Ph*<REDACTED_FLAG>*, A, childs(0), has_parent(false), [[Capabilities:]]]

### analysis: Alternative 2: inspect SMS mode

Run adb logcat -b radio In the application, select the SMS mode and hit a command button such as "STOP ALARM". Spot this in the logs: This is the contents of the SMS being sent. Decode it online: So the flag is <REDACTED_FLAG>

Documented artifact:
07-18 13:52:06.893    67    95 D AT      : AT> 0001000a814001020304000033d0e0745ad441d1b0bb7b836a96af61377df87eafd3e5f9141d9697a9e872bb19ce8bcb9b1488589c06a5cda214

### analysis: Alternative 2: inspect SMS mode (command 2)

Run adb logcat -b radio In the application, select the SMS mode and hit a command button such as "STOP ALARM". Spot this in the logs: This is the contents of the SMS being sent. Decode it online: So the flag is <REDACTED_FLAG>

Documented artifact:
To: 	0410203040
Message:  PASSE:<REDACTED_FLAG> DESARMER

### exploitation: Alternative 3: Decrypt the Settings

This is probably the hardest way ;) By reverse engineering the android application, you'll understand the settings are formatted as such: The ciphertext is encrypted with AES CBC PKCS5 padding. And the key is derived from PBKDF2WithHmacSHA1 and the given salt and iterations. Knowing this and the initial passphrase is NoBurglarsAtHome, you can write a standalone program to decrypt the settings.dat. See DecryptSettings.java

Documented artifact:
0x00 Salt Length (1 byte) Salt (several bytes)
0x01 IV length (1 byte) IV (several bytes)
0x02 1 byte where iterations = that byte x 1000
0x03 Ciphertext length (1 byte) Ciphertext (several bytes)

### exploitation: Alternative 3: Decrypt the Settings (command 2)

This is probably the hardest way ;) By reverse engineering the android application, you'll understand the settings are formatted as such: The ciphertext is encrypted with AES CBC PKCS5 padding. And the key is derived from PBKDF2WithHmacSHA1 and the given salt and iterations. Knowing this and the initial passphrase is NoBurglarsAtHome, you can write a standalone program to decrypt the settings.dat. See DecryptSettings.java

```bash
java DecryptSettings
...
  Plaintext=0410203040:<REDACTED_FLAG>
```

## Source

- Repository: `ctfs/write-ups-2017`
- Path: `ph0wn-ctf-2017/reverse/home-alarm-250/README.md`
- Commit: `29056b28ac3afdc026f36f00a597652149ef3225`
- URL: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/ph0wn-ctf-2017/reverse/home-alarm-250/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

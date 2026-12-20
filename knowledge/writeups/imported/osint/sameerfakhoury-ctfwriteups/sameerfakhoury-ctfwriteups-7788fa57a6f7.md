# MatrixEscape

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8F0CE81D409F9D7`
> Repository: sameerfakhoury/CTFWriteups
> Original path: NCSCCTFv4/MatrixEscape.md
> Source: https://github.com/sameerfakhoury/CTFWriteups/blob/c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1/NCSCCTFv4/MatrixEscape.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `username_investigation`
**Platform:** NCSCCTFv 4
**Difficulty:** medium

## Description

We are tracking an individual whose identity remains unknown his name is a mystery. He attempted to leave the country, but it’s unclear whether he successfully managed to escape or not. The only clue we have is a hidden camera footage taken from inside his car, which we installed to monitor the places he visits, From the footage, we’ve observed a detail no matter where he goes, he always carries a special bag with him called joutrymetrybitry. This bag appears to be a source of comfort for him. However, at some point, he discovered the camera and stopped the record, leaving us with even fewer clues. Now, our mission is to build a profile on this person, based on this, you must connect to the provided socket and correctly answer questions to retrieve the flag.

## Concept

We are tracking an individual whose identity remains unknown his name is a mystery. He attempted to leave the country, but it’s unclear whether he successfully managed to escape or not. The only clue we have is a hidden camera footage taken from inside his car, which we installed to monitor the places he visits, From the footage, we’ve observed a detail no matter where he goes, he always carries a special bag with him called joutrymetrybitry. This bag appears to be a source of comfort for him. However, at some point, he discovered the camera and stopped the record, leaving us with even fewer clues. Now, our mission is to build a profile on this person, based on this, you must connect to the provided socket and correctly answer questions to retrieve the flag.

## Objective

Reproduce the documented solution for MatrixEscape and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge Solution
- Challenge Solution (command 2)
- Challenge Solution (command 3)

## Tools

netcat, docker

## Phases

### exploitation: Challenge Solution

We were provided with a video showing a late night car walk captured. During the video, the person on the call mentioned to his friend that he wanted to eat. Along the route, a hospital was visible, marking part of the path. Toward the end, the car stopped near a Starbucks café and a hotel was seen within the video capturing, we will use these three points to check the exact path and the exact restaurant that he have visited. Based on that we will first locate the exact location of the hospital

```bash
(2/5) What is this person's full legal name or real identity? answer format: FirstName_LastName
Answer: AbedAlkareem_Andrei
Correct!
```

**Expected:** ┌──(kali㉿kali)-[~/Desktop/MatrixEscape]
└─$ nc 127.0.0.1 4936
Connecting...

                                  @
               (__)    (__) _____/
            /| (oo) _  (oo)/----/_____    *
  _o\______/_|\_\/_/_|__\/|____|//////== *- *  * -
 /_________   \   00 |   00 |       /== -* * -
[_____/^^\_____\_____|_____/^^\_____]     *- * -
      \__/                 \__/

[x] Welcome to Hidden Identity Reveal, Join us as we unmask the suspect and build their complete profile from the clues they left behind ...

(1/5) Can you provide the username or online handle of the individual we are currently investigating or searching for?
Answer: andreiabed999
Correct!

### exploitation: Challenge Solution (command 2)

We were provided with a video showing a late night car walk captured. During the video, the person on the call mentioned to his friend that he wanted to eat. Along the route, a hospital was visible, marking part of the path. Toward the end, the car stopped near a Starbucks café and a hotel was seen within the video capturing, we will use these three points to check the exact path and the exact restaurant that he have visited. Based on that we will first locate the exact location of the hospital

```bash
(3/5) On which date was this individual born? answer format: MMDDYYYY
Answer: 08022000
Correct!
```

**Expected:** ┌──(kali㉿kali)-[~/Desktop/MatrixEscape]
└─$ nc 127.0.0.1 4936
Connecting...

                                  @
               (__)    (__) _____/
            /| (oo) _  (oo)/----/_____    *
  _o\______/_|\_\/_/_|__\/|____|//////== *- *  * -
 /_________   \   00 |   00 |       /== -* * -
[_____/^^\_____\_____|_____/^^\_____]     *- * -
      \__/                 \__/

[x] Welcome to Hidden Identity Reveal, Join us as we unmask the suspect and build their complete profile from the clues they left behind ...

(1/5) Can you provide the username or online handle of the individual we are currently investigating or searching for?
Answer: andreiabed999
Correct!

### exploitation: Challenge Solution (command 3)

We were provided with a video showing a late night car walk captured. During the video, the person on the call mentioned to his friend that he wanted to eat. Along the route, a hospital was visible, marking part of the path. Toward the end, the car stopped near a Starbucks café and a hotel was seen within the video capturing, we will use these three points to check the exact path and the exact restaurant that he have visited. Based on that we will first locate the exact location of the hospital

```bash
(4/5) What is the IATA airport code for the final destination of his most recent flight?
Answer: BRU
Correct!
```

**Expected:** ┌──(kali㉿kali)-[~/Desktop/MatrixEscape]
└─$ nc 127.0.0.1 4936
Connecting...

                                  @
               (__)    (__) _____/
            /| (oo) _  (oo)/----/_____    *
  _o\______/_|\_\/_/_|__\/|____|//////== *- *  * -
 /_________   \   00 |   00 |       /== -* * -
[_____/^^\_____\_____|_____/^^\_____]     *- * -
      \__/                 \__/

[x] Welcome to Hidden Identity Reveal, Join us as we unmask the suspect and build their complete profile from the clues they left behind ...

(1/5) Can you provide the username or online handle of the individual we are currently investigating or searching for?
Answer: andreiabed999
Correct!

## Source

- Repository: `sameerfakhoury/CTFWriteups`
- Path: `NCSCCTFv4/MatrixEscape.md`
- Commit: `c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1`
- URL: https://github.com/sameerfakhoury/CTFWriteups/blob/c46232deeb9ada8fd83dc3e22cdcebf7d94f7da1/NCSCCTFv4/MatrixEscape.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

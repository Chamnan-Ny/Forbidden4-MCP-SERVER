# misc/WelcomeFlag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-22DB0B91217FE169`
> Repository: CloudTronUSA/codegate2026-writeups
> Original path: misc/welcomeflag.md
> Source: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/misc/welcomeflag.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

This challenge gives us a single hint: “Do you know semaphore? What he is saying?” That tells us the important part immediately. The attached artifact is a message encoded in semaphore flag positions. If we inspect the video or render a quick contact sheet, we can see a stick figure holding two red/yellow semaphore flags and changing pose over time. So the entire task becomes: 1. Extract the held flag positions from the video. 2. Turn those positions into semaphore letters. 3. Read the plaintext message and wrap it in the provided flag format.

## Concept

This challenge gives us a single hint: “Do you know semaphore? What he is saying?” That tells us the important part immediately. The attached artifact is a message encoded in semaphore flag positions. If we inspect the video or render a quick contact sheet, we can see a stick figure holding two red/yellow semaphore flags and changing pose over time. So the entire task becomes: 1. Extract the held flag positions from the video. 2. Turn those positions into semaphore letters. 3. Read the plaintext message and wrap it in the provided flag format.

## Objective

Reproduce the documented solution for misc/WelcomeFlag and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit Chain
- Exploit Chain (command 2)
- Exploit Chain (command 3)
- Final Solve

## Tools

python, file

## Phases

### exploitation: Exploit Chain

1. Confirm the artifact and the encoding type The challenge description already tells us the signal system to use: semaphore. After extracting the zip, the only file is flag.mp4, so there is no hidden binary or network step. The payload is in the video itself. A quick metadata check shows it is a 60 FPS video: That matters because the figure does not instantly jump between letters. Each real letter is held for a longer period, and the in-between frames are just transitions. 2. Visually verify wh

```bash
ffprobe -hide_banner flag.mp4
```

**Expected:** welcometocodegatectfhavefun
...
<REDACTED_FLAG>
...
<REDACTED_FLAG>

### exploitation: Exploit Chain (command 2)

1. Confirm the artifact and the encoding type The challenge description already tells us the signal system to use: semaphore. After extracting the zip, the only file is flag.mp4, so there is no hidden binary or network step. The payload is in the video itself. A quick metadata check shows it is a 60 FPS video: That matters because the figure does not instantly jump between letters. Each real letter is held for a longer period, and the in-between frames are just transitions. 2. Visually verify wh

```bash
ffmpeg -hide_banner -loglevel error -i flag.mp4 -vf "fps=1,scale=640:-1,tile=5x9" -frames:v 1 contact.jpg
```

**Expected:** welcometocodegatectfhavefun
...
<REDACTED_FLAG>
...
<REDACTED_FLAG>

### exploitation: Exploit Chain (command 3)

1. Confirm the artifact and the encoding type The challenge description already tells us the signal system to use: semaphore. After extracting the zip, the only file is flag.mp4, so there is no hidden binary or network step. The payload is in the video itself. A quick metadata check shows it is a 60 FPS video: That matters because the figure does not instantly jump between letters. Each real letter is held for a longer period, and the in-between frames are just transitions. 2. Visually verify wh

```python
SEMAPHORE_TO_CHAR = {
    ("DL", "DNr"): "a",
    ("L", "DNr"): "b",
    ("UL", "DNr"): "c",
    ("UPl", "DNr"): "d",
    ("DNl", "UR"): "e",
    ("DNl", "R"): "f",
    ("DNl", "DR"): "g",
    ("L", "DNl"): "h",
    ("UL", "DNl"): "i",
    ("UPl", "R"): "j",
    ("DL", "UPr"): "k",
    ("DL", "UR"): "l",
    ("DL", "R"): "m",
    ("DL", "DR"): "n",
    ("UL", "L"): "o",
    ("L", "UPr"): "p",
    ("L", "UR"): "q",
    ("L", "R"): "r",
    ("L", "DR"): "s",
    ("UL", "UPr"): "t",
    ("UL", "UR"): "u",
    ("UPl", "DR"): "v",
    ("R", "UR"): "w",
    ("UR", "DR"): "x",
    ("UL", "R"): "y",
    ("R", "DR"): "z",
}
```

**Expected:** welcometocodegatectfhavefun
...
<REDACTED_FLAG>
...
<REDACTED_FLAG>

### exploitation: Final Solve

Run it like:

```python
#!/usr/bin/env python3

import argparse
import itertools
from pathlib import Path

import cv2
import numpy as np

REST_POSE = ("DNl", "DNr")

# Pose names are from the viewer's perspective:
# UPl/UPr = straight up on the left/right side of the image
# UL/UR   = upper-left / upper-right diagonal
# L/R     = horizontal left / horizontal right
# DL/DR   = lower-left / lower-right diagonal
# DNl/DNr = straight down on the left/right side of the image
SEMAPHORE_TO_CHAR = {
    ("DL", "DNr"): "a",
    ("L", "DNr"): "b",
    ("UL", "DNr"): "c",
    ("UPl", "DNr"): "d",
    ("DNl", "UR"): "e",
    ("DNl", "R"): "f",
    ("DNl", "DR"): "g",
    ("L", "DNl"): "h",
    ("UL", "DNl"): "i",
    ("UPl", "R"): "j",
    ("DL", "UPr"): "k",
    ("DL", "UR"): "l",
    ("DL", "R"): "m",
    ("DL", "DR"): "n",
    ("UL", "L"): "o",
    ("L", "UPr"): "p",
    ("L", "UR"): "q",
    ("L", "R"): "r",
    ("L", "DR"): "s",
    ("UL", "UPr"): "t",
    ("UL", "UR"): "u",
    ("UPl", "DR"): "v",
    ("R", "UR"): "w",
    ("UR", "DR"): "x",
    ("UL", "R"): "y",
    ("R", "DR"): "z",
}

def detect_flag_centroids(frame: np.ndarray) -> list[np.ndarray]:
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # The semaphore flags are the only saturated, bright objects in the frame.
    mask = ((hsv[:, :, 1] > 80) & (hsv[:, :, 2] > 80)).astype("uint8")
    component_count, _, stats, centroids = cv2.connectedComponentsWithStats(mask, 8)

    points: list[np.ndarray] = []
    for index in range(1, component_count):
        area = stats[index, cv2.CC_STAT_AREA]
        if area > 300:
            points.append(np.array(centroids[index], dtype=np.float32))

    return points

def track_flags(video_path: Path) -> tuple[float, list[np.ndarray | None], np.ndarray]:
    capture = cv2.VideoCapture(str(video_path))
    if not capture.isOpened():
        raise RuntimeError(f"failed to open video: {video_path}")

    fps = capture.get(cv2.CAP_PROP_FPS) or 60.0
    tracked_frames: list[np.ndarray | None] = []
    all_points: list[np.ndarray] = []
    previous: list[np.ndarray] | None = None

    while True:
        ok, frame = capture.read()
        if not ok:
            break

        points = detect_flag_centroids(frame)
        if len(points) != 2:
            tracked_frames.append(None)
            continue

        if previous is None:
            ordered = sorted(points, key=lambda point: point[0])
        else:
            best_cost = None
            best_order = None
            for permutation in itertools.permutations(range(2)):
                cost = sum(
                    np.sum((points[permutation[i]] - previous[i]) ** 2)
                    for i in range(2)
                )
                if best_cost is None or cost  dict[str, np.ndarray]:
    criteria = (
        cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER,
        100,
        0.2,
    )
    _, _, centers = cv2.kmeans(
        points,
        10,
        None,
        criteria,
        25,
        cv2.KMEANS_PP_CENTERS,
    )

    centers = centers[np.argsort(centers[:, 1])]
    if len(centers) != 10:
        raise RuntimeError("expected 10 hand positions after clustering")

    row_names = [
        ("UPl", "UPr"),
        ("UL", "UR"),
        ("L", "R"),
        ("DL", "DR"),
        ("DNl", "DNr"),
    ]

    named_centers: dict[str, np.ndarray] = {}
    for row_index, names in enumerate(row_names):
        row = centers[row_index * 2 : (row_index + 1) * 2]
        row = row[np.argsort(row[:, 0])]
        named_centers[names[0]] = row[0]
        named_centers[names[1]] = row[1]

    return named_centers

def quantize_frames(
    tracked_frames: list[np.ndarray | None],
    named_centers: dict[str, np.ndarray],
) -> list[tuple[str, str]]:
    pose_names = list(named_centers.keys())
    center_array = np.array([named_centers[name] for name in pose_names], dtype=np.float32)

    sequence: list[tuple[str, str]] = []
    last_pose: tuple[str, str] | None = None

    for tracked in tracked_frames:
        if tracked is None:
            if last_pose is not None:
                sequence.append(last_pose)
            continue

        pose = []
        for point in tracked:
            index = int(np.argmin(np.sum((center_array - point) ** 2, axis=1)))
            pose.append(pose_names[index])

        pose_tuple = (pose[0], pose[1])
        sequence.append(pose_tuple)
        last_pose = p
```

### exploitation: Final Solve (command 2)

Run it like:

```bash
python3 solve.py flag.mp4
```

## Source

- Repository: `CloudTronUSA/codegate2026-writeups`
- Path: `misc/welcomeflag.md`
- Commit: `03a808133c21b217d4b56d02616ff70ae5d966ab`
- URL: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/misc/welcomeflag.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

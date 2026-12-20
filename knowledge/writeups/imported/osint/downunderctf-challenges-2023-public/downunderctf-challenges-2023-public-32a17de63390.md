# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F88C48A02141E6E`
> Repository: downunderctf/Challenges_2023_Public
> Original path: osint/faraday/solve/solver.py
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/osint/faraday/solve/solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

# dirty hack: https://gis.stackexchange.com/a/2964 Center of VIC

## Concept

# dirty hack: https://gis.stackexchange.com/a/2964 Center of VIC

## Objective

Use the documented solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solver
- osint

## Phases

### analysis: Review the documented script

# dirty hack: https://gis.stackexchange.com/a/2964 Center of VIC

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solver

Run the documented solver script with challenge-specific values.

```python
import requests
import math
import time

def get_new_lat_lon(lat, lon, dx, dy):
	# dirty hack: https://gis.stackexchange.com/a/2964
	return (lat + dx/111111, lon + dy/(111111*math.cos(lat)))

# Center of VIC
curr_loc = (-36.787728, 144.689149)
curr_r = 200000

def check_surrounds(lat, lon, r):
	for (dx, dy) in [(0,0),(-r/2,-r/2),(-r/2,0),(-r/2,r/2),(0,-r/2),(0,r/2),(r/2,-r/2),(r/2,0),(r/2,r/2)]:
		llat, llon = get_new_lat_lon(lat, lon, dx, dy)
		if check_loc(llat, llon, r):
			return llat, llon

def check_loc(lat, lon, rr):
	data = {
		"device": {
			"phoneNumber": "0491578888"
		},
		"area": {
			"radius": rr,
			"center": {
				"latitude": lat,
				"longitude": lon
			}
		}
	}
	r = requests.post('http://127.0.0.1:8000/verify', json=data)
	if "error" in r.json() and "Rate limit exceeded" in r.json()["error"]:
		print('Rate limit exceeded, retrying in 65 seconds...')
		time.sleep(65)
		return check_loc(lat, lon, rr)
	return r.json()["verificationResult"] == "TRUE"

print(curr_loc, curr_r)
while curr_r >= 2000:
	curr_loc = check_surrounds(*curr_loc, curr_r)
	curr_r = int(curr_r / 1.5)
	print(curr_loc, curr_r)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `osint/faraday/solve/solver.py`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/osint/faraday/solve/solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

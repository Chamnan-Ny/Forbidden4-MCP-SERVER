# Classifier9000

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BAC1C073AE9311CD`
> Repository: p4-team/ctf
> Original path: 2019-12-01-ctfzone-quals/classifier9000/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-12-01-ctfzone-quals/classifier9000/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2019 12 01 Ctfzone Quals
**Difficulty:** 

## Description

Public 2019 12 01 ctfzone quals write-up for Classifier9000.

## Concept

Public 2019 12 01 ctfzone quals write-up for Classifier9000.

## Objective

Reproduce the documented solution for Classifier9000 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
I = np.asarray(Image.open('racer.jpg'))
I2 = 1.1 * I - np.log(I)

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
I3 = 0.8 * BASE_IMAGE + 0.1 * I**2
mpimg.imsave('car2.jpg', I3.astype('uint8'))
I3 = np.asarray(Image.open('car2.jpg'))
prediction.predictImage(I3, result_count=1, input_type="array")

## Source

- Repository: `p4-team/ctf`
- Path: `2019-12-01-ctfzone-quals/classifier9000/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-12-01-ctfzone-quals/classifier9000/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

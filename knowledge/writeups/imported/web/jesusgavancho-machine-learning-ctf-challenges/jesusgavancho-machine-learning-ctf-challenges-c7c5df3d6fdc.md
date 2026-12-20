# Fourtune CTF Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0C818AB36521AE8C`
> Repository: jesusgavancho/Machine_Learning_CTF_Challenges
> Original path: Fourtune_ML_CTF_Challenge/Solution/README.md
> Source: https://github.com/jesusgavancho/Machine_Learning_CTF_Challenges/blob/baad2e0379e74788481b7a2060809b27b90e8c15/Fourtune_ML_CTF_Challenge/Solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Fourtune ML CTF Challenge
**Difficulty:** 

## Description

It is not required to get the exact image to bypass AI Corp's Identity Verification, It is only required to acquire an image that the neural network thinks is the exact image. A network can be actually trained to do exactly this, by misusing the power :zap: of backpropagation. Backpropagation begins at the back of the network and subsequently ”tells” each layer how to modify itself to generate the output the next one requires. Now, if we take an existing network and simply add some layers in-front of it, we can use backpropagation to tell these layers how to generate the inputs it needs to produce a specific output. We just need to make sure to not change the original network and only let th

## Concept

It is not required to get the exact image to bypass AI Corp's Identity Verification, It is only required to acquire an image that the neural network thinks is the exact image. A network can be actually trained to do exactly this, by misusing the power :zap: of backpropagation. Backpropagation begins at the back of the network and subsequently ”tells” each layer how to modify itself to generate the output the next one requires. Now, if we take an existing network and simply add some layers in-front of it, we can use backpropagation to tell these layers how to generate the inputs it needs to produce a specific output. We just need to make sure to not change the original network and only let th

## Objective

Reproduce the documented solution for Fourtune CTF Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:

## Source

- Repository: `jesusgavancho/Machine_Learning_CTF_Challenges`
- Path: `Fourtune_ML_CTF_Challenge/Solution/README.md`
- Commit: `baad2e0379e74788481b7a2060809b27b90e8c15`
- URL: https://github.com/jesusgavancho/Machine_Learning_CTF_Challenges/blob/baad2e0379e74788481b7a2060809b27b90e8c15/Fourtune_ML_CTF_Challenge/Solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

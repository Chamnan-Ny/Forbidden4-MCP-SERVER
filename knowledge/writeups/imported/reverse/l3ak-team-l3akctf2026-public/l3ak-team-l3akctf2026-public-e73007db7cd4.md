# Drippy Adventures Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C338B3DE0B0E6FE8`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: rev/Drippy Adventures/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/Drippy%20Adventures/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

We start out given a unity game build folder. After unzipping and running the game, we find out that the player is caught within a fence, with two signs explaining the situation. Taking a quick look around reveals the seemingly large flag in the distance. Now we have our target. First, it is important to note that all player made scripts are stored in Drippy Adventures_Data/Managed/Assembly-CSharp.dll. We can view and edit these with dnSpy. From here, we can see that the most important script file to us at the moment is the Player.cs file. It contains all scripting relating to the player and the player's generation. By finding the HandleMovement() method, we can change/add controls to the pl

## Concept

We start out given a unity game build folder. After unzipping and running the game, we find out that the player is caught within a fence, with two signs explaining the situation. Taking a quick look around reveals the seemingly large flag in the distance. Now we have our target. First, it is important to note that all player made scripts are stored in Drippy Adventures_Data/Managed/Assembly-CSharp.dll. We can view and edit these with dnSpy. From here, we can see that the most important script file to us at the moment is the Player.cs file. It contains all scripting relating to the player and the player's generation. By finding the HandleMovement() method, we can change/add controls to the pl

## Objective

Reproduce the documented solution for Drippy Adventures Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Author: JAGIC
- Author: JAGIC (command 2)
- Author: JAGIC (command 3)

## Tools

file

## Phases

### analysis: Author: JAGIC

We start out given a unity game build folder. After unzipping and running the game, we find out that the player is caught within a fence, with two signs explaining the situation. Taking a quick look around reveals the seemingly large flag in the distance. Now we have our target. First, it is important to note that all player made scripts are stored in Drippy Adventures_Data/Managed/Assembly-CSharp.dll. We can view and edit these with dnSpy. From here, we can see that the most important script fi

Documented artifact:
if (current.gKey.wasPressedThisFrame)
{
	this.controller.enabled = false;
	this.controller.transform.position = new Vector3(4027f, 92457f, 125f);
	this.verticalVelocity = 0f;
	this.controller.enabled = true;
}

**Expected:** using UnityEngine.SceneManagement;

### analysis: Author: JAGIC (command 2)

We start out given a unity game build folder. After unzipping and running the game, we find out that the player is caught within a fence, with two signs explaining the situation. Taking a quick look around reveals the seemingly large flag in the distance. Now we have our target. First, it is important to note that all player made scripts are stored in Drippy Adventures_Data/Managed/Assembly-CSharp.dll. We can view and edit these with dnSpy. From here, we can see that the most important script fi

Documented artifact:
if (current.vKey.wasPressedThisFrame)
{
	int currentScene = UnityEngine.SceneManagement.SceneManager.GetActiveScene().buildIndex;
	int nextScene = currentScene + 1;
	if (nextScene < UnityEngine.SceneManagement.SceneManager.sceneCountInBuildSettings)
	{
	UnityEngine.SceneManagement.SceneManager.LoadSceneAsync(nextScene);
	}
}

**Expected:** using UnityEngine.SceneManagement;

### analysis: Author: JAGIC (command 3)

We start out given a unity game build folder. After unzipping and running the game, we find out that the player is caught within a fence, with two signs explaining the situation. Taking a quick look around reveals the seemingly large flag in the distance. Now we have our target. First, it is important to note that all player made scripts are stored in Drippy Adventures_Data/Managed/Assembly-CSharp.dll. We can view and edit these with dnSpy. From here, we can see that the most important script fi

Documented artifact:
if (current.jKey.wasPressedThisFrame)
{
    this.controller.enabled = false;
    base.transform.position = base.transform.position + 10*Vector3.down;
    this.verticalVelocity = 0f;
    this.controller.enabled = true;
}

**Expected:** using UnityEngine.SceneManagement;

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `rev/Drippy Adventures/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/Drippy%20Adventures/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

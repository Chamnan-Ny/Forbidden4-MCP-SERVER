# 32. crawler

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40419285CBED821B`
> Repository: Cryptonite-MIT/LabyrinthCTF-2026
> Original path: 32_crawler/README.md
> Source: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/32_crawler/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** LabyrinthCTF 2026
**Difficulty:** 

## Description

On your way to escape the labyrinth, You find yourself in a room with snow. On the wall the following words are etched: "There was a graveyard where now there is an igloo. I heard that dead spirits still crawl there." Just as you finish reading the inscription, you are teleported elsewhere. Can you make your way out by finding the secret of the dead? Controls: WASD: movement E: interact X/LMB: attack TAB: menu Drive Link: crawler Flag format: labyrinth{} Disclaimer: All the files are safe to download and run

## Concept

On your way to escape the labyrinth, You find yourself in a room with snow. On the wall the following words are etched: "There was a graveyard where now there is an igloo. I heard that dead spirits still crawl there." Just as you finish reading the inscription, you are teleported elsewhere. Can you make your way out by finding the secret of the dead? Controls: WASD: movement E: interact X/LMB: attack TAB: menu Drive Link: crawler Flag format: labyrinth{} Disclaimer: All the files are safe to download and run

## Objective

Reproduce the documented solution for 32. crawler and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

file

## Phases

### exploitation: Solve

Goto crawler_Data\Managed Open the Assembly-CSharp.dll in dnSpy Find the methods responsible for player attack and enemy attack which are respectively PlayerAttack Module -> DealDamage Method and Enemy Module -> OnCollisionEnter2D Method DealDamage OnCollisionEnter2D Update these two methods like this Updated DealDamage: So that u don't deal the damage of the sword which is only 0.01f and do a 100f damage or wtv damage value you set Updated OnCollisionEnter2D: so that you don't take damage from

Documented artifact:
// PlayerAttack
// Token: <REDACTED_SECRET> RID: 97 RVA: 0x00002FBC File Offset: 0x000011BC
public void DealDamage()
{
	Vector2 vector = new Vector2(this.movement.FacingX, this.movement.FacingY).normalized;
	if (vector == Vector2.zero)
	{
		vector = Vector2.down;
	}
	Collider2D[] array = Physics2D.OverlapCircleAll(base.transform.position + vector * this.attackRange, this.attackRadius, this.enemyLayer);
	for (int i = 0; i (out damageable))
		{
			damageable.TakeDamage((this.equipment.EquippedSword != null) ? this.equipment.EquippedSword.damage : 1f);
		}
	}
}

### exploitation: Solve (command 2)

Goto crawler_Data\Managed Open the Assembly-CSharp.dll in dnSpy Find the methods responsible for player attack and enemy attack which are respectively PlayerAttack Module -> DealDamage Method and Enemy Module -> OnCollisionEnter2D Method DealDamage OnCollisionEnter2D Update these two methods like this Updated DealDamage: So that u don't deal the damage of the sword which is only 0.01f and do a 100f damage or wtv damage value you set Updated OnCollisionEnter2D: so that you don't take damage from

Documented artifact:
// Enemy
// Token: <REDACTED_SECRET> RID: 34 RVA: 0x00002514 File Offset: 0x00000714
private void OnCollisionEnter2D(Collision2D collision)
{
	if (!this.isActive)
	{
		return;
	}
	if (this.state != Enemy.State.Dash)
	{
		return;
	}
	IDamageable damageable;
	if (collision.gameObject.CompareTag("Player") && collision.gameObject.TryGetComponent(out damageable))
	{
		SoundEffectManager.Play("EnemyAtk", false);
		damageable.TakeDamage(this.contactDamage);
	}
}

### exploitation: Solve (command 3)

Goto crawler_Data\Managed Open the Assembly-CSharp.dll in dnSpy Find the methods responsible for player attack and enemy attack which are respectively PlayerAttack Module -> DealDamage Method and Enemy Module -> OnCollisionEnter2D Method DealDamage OnCollisionEnter2D Update these two methods like this Updated DealDamage: So that u don't deal the damage of the sword which is only 0.01f and do a 100f damage or wtv damage value you set Updated OnCollisionEnter2D: so that you don't take damage from

Documented artifact:
// PlayerAttack
// Token: <REDACTED_SECRET> RID: 97
public void DealDamage()
{
	Vector2 vector = new Vector2(this.movement.FacingX, this.movement.FacingY).normalized;
	if (vector == Vector2.zero)
	{
		vector = Vector2.down;
	}
	Collider2D[] array = Physics2D.OverlapCircleAll(base.transform.position + vector * this.attackRange, this.attackRadius, this.enemyLayer);
	for (int i = 0; i (out damageable))
		{
			damageable.TakeDamage(100f);
		}
	}
}

## Source

- Repository: `Cryptonite-MIT/LabyrinthCTF-2026`
- Path: `32_crawler/README.md`
- Commit: `0eb9e29e23806224cfb92a1fe439726b29a17ce6`
- URL: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/32_crawler/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.

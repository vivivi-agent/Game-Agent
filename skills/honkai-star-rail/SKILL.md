---
name: honkai-star-rail
description: Operate Honkai Star Rail through a visible game interface to complete authorized daily tasks, quests, universe runs, event puzzles, and party upgrades, and verify earned rewards. Use for actual UI play and reusable operating knowledge, not account access or speculative live-version advice.
---

# Honkai: Star Rail

**For research purposes only.**

Work in a user-authorized game session through screenshots and visible controls. Discover the active app or emulator, display size, language, and current screen. This skill contains no saved account, fixed device endpoint, personal roster, or reward balance. Treat old coordinates and event notes as hints; the current interface decides.

## Critical resource rules

1. **Never use Star Rail Special Passes or Star Rail Passes for warps without explicit user authorization for those pulls.** A normal-play, reward-collection, or party-development request is not warp authorization. A completed earlier pull request does not authorize future pulls. Do not spend Stellar Jade or convert it into passes to bypass this rule.
2. **Never consume five-star relics, Planar Ornaments, Light Cones, or other valuable equipment as enhancement materials without explicit user permission covering those items or a clearly specified pool.** This applies to automatic material selection as well as manual selection. By default use dedicated EXP materials, inspect the selected fodder before confirming, and preserve equipped, locked, five-star, and intentionally saved equipment. Enhancing a five-star item with authorized EXP materials does not authorize consuming another five-star item.

## Observe, act, verify

1. Read the user's objective and a short private checkpoint. For gameplay, confirm the live screen and reset period. For skill maintenance, use saved observations offline.
2. Prefer a completed but unclaimed reward, an expiring authorized task, daily progress, or a new first-clear reward over repeating a capped activity. Resolve a visible progression gate when it unlocks the requested work.
3. Use the requested input method first. If a control fails, verify the current state before using an authorized fallback for that step. Never send overlapping inputs. Stop a batch at a new screen, choice, team selection, payment, or uncertain transition.
4. Confirm the battle's actual auto and speed states. After auto is visibly enabled, use bounded local observation instead of repeatedly calling the model for each animation. Reinspect after a result, exception, or a short timeout.
5. After a level gain or event milestone, check newly unlocked claims once. Record actual receipts and the next useful action. Keep detailed evidence in a separate private ledger.

Do not repeat a failed strategy without a material change in mechanics, team, upgrades, or execution. A red dot may mean new text or a locked feature; it does not prove that a reward is available.

When normal development is authorized, inspect useful uses of capped replenishable items before leaving earned refills unclaimed. Compare the current drop difficulty, actual equipment shortfall, refill quantity, and expiry; use a bounded amount that serves the team. Keep premium and restricted resources under their existing authorization.

## Load only the relevant reference

- [Interface and recovery](references/interface-and-recovery.md) covers desktop input, emulator fallback, movement, auto battle, and reconnects.
- [Daily tasks and progression](references/daily-and-progression.md) covers daily tiers, Pom-Pom, linked rewards, and Equilibrium gates.
- [Party and resources](references/party-and-resources.md) covers safe enhancement, material conversion, and capped extraction items.
- [Universe modes and Currency Wars](references/universe-modes.md) covers saved runs, weekly resets, and settlement.
- [Events and puzzles](references/events-and-puzzles.md) covers The Fluffy Movie, Awoo, linked missions, trial teams, aiming, and tile packing.
- [Reward accounting and privacy](references/reward-accounting-and-privacy.md) covers receipts, daily boundaries, deduplication, and public exports.

## Input and spending boundaries

Keep input inside the visible button's effective area. If small timing and position variation is useful, preserve a margin from its edges. Variation is for reliable ordinary input, not for claiming to bypass detection. Stop if the user moves the game into the background; do not reclaim focus automatically.

Carry out the actions covered by the user's current authorization. Ordinary activity currency and ordinary owned development materials may be used when the task authorizes them. Do not infer authorization for gacha, purchases, premium currency, fuel, reserved stamina, rare selectors, or replacing an existing save from a general request to earn rewards. An already authorized action does not need repeated confirmation.

For authorized warps, check the banner, currency, maximum count, batch size, and stop condition before each batch. Stop at the first permitted boundary after the target appears. Switching to Oneiric Shards requires permission covering that currency. Use ordered warp history to verify pity. A ten-pull result grid alone cannot establish the exact count since the last five-star.

## Optional tools

`scripts/visible_adb.py` takes screenshots and sends a validated bounded batch of visible UI inputs. Configure the current ADB binary, device, and package explicitly. It does not classify screens, enable auto battle, choose rewards, or redact screenshots. The agent must inspect the image.

`scripts/packing_solver.py` searches geometry transcribed from a visible puzzle. Its output is a placement candidate, not proof that attribute, symmetry, or special-effect requirements are satisfied.

Keep all runtime captures and ledgers private. Never attach raw account screens or a private continuation state to a public skill.

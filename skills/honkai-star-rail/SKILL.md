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

1. Read the user's objective and any private continuation checkpoint. Inspect the current screen before choosing a task.
2. Prefer a completed but unclaimed reward, an expiring authorized task, daily progress, or a new first-clear reward over repeating a capped activity. Resolve a visible progression gate when it unlocks the requested work.
3. Take a short action batch along an observed route. Stop the batch at a new screen, choice, team selection, payment, or uncertain transition. Verify the resulting screen before continuing.
4. Confirm the battle's actual auto and speed states. After auto is visibly enabled, use bounded local observation instead of repeatedly calling the model for each animation. Reinspect after a result, exception, or a short timeout.
5. Record what actually completed and what actually paid out. Leave a small private checkpoint with the next useful action.

Do not repeat a failed strategy without a material change in mechanics, team, upgrades, or execution. A red dot may mean new text or a locked feature; it does not prove that a reward is available.

When normal development is authorized, inspect useful uses of capped replenishable items before leaving earned refills unclaimed. Compare the current drop difficulty, actual equipment shortfall, refill quantity, and expiry; use a bounded amount that serves the team. Keep premium and restricted resources under their existing authorization.

Resume from one compact private checkpoint and a current frame. Load only the relevant reference and use read-only local observation during confirmed auto battle. A skill reduces repeated discovery; it does not remove the chat's history or guarantee a token saving.

## Load only the relevant reference

- [Interface and recovery](references/interface-and-recovery.md): emulator setup, coordinate calibration, movement, auto battle, and reconnects.
- [Daily tasks and progression](references/daily-and-progression.md): activity rewards, assignments, stamina, quest navigation, and Equilibrium gates.
- [Party and resources](references/party-and-resources.md): level caps, light cones, traces, ordinary material synthesis, and ascension rewards.
- [Universe modes](references/universe-modes.md): Simulated Universe, Divergent Universe, blessings, equations, shops, and save files.
- [Events and puzzles](references/events-and-puzzles.md): trial teams, score gates, elastic aiming, and tile packing.
- [Reward accounting and privacy](references/reward-accounting-and-privacy.md): claim evidence, daily boundaries, deduplication, and public exports.

## Input and spending boundaries

Keep input inside the visible button's effective area. If small timing and position variation is useful, preserve a margin from its edges. Variation is for reliable ordinary input, not for claiming to bypass detection. Stop if the user moves the game into the background; do not reclaim focus automatically.

Carry out the actions covered by the user's current authorization. Ordinary activity currency and ordinary owned development materials may be used when the task authorizes them. Do not infer authorization for gacha, purchases, premium currency, fuel, reserved stamina, rare selectors, or replacing an existing save from a general request to earn rewards. An already authorized action does not need repeated confirmation.

## Optional tools

`scripts/visible_adb.py` takes screenshots and sends a validated bounded batch of visible UI inputs. Configure the current ADB binary, device, and package explicitly. It does not classify screens, enable auto battle, choose rewards, or redact screenshots. The agent must inspect the image.

`scripts/packing_solver.py` searches geometry transcribed from a visible puzzle. Its output is a placement candidate, not proof that attribute, symmetry, or special-effect requirements are satisfied.

Keep all runtime captures and ledgers private. Never attach raw account screens or a private continuation state to a public skill.

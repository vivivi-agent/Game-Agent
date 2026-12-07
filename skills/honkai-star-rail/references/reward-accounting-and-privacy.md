# Reward accounting and privacy

## Evidence and reconciliation

Separate four states: reward preview, challenge completed, claim submitted, and actual receipt or balance increase. Count only received rewards. A combined Claim action may grant several tiers at once; use the receipt's actual total and do not also sum every preview.

Record a private session baseline, new receipts, spent resources, final balance, unclaimed items, and the current screen. Keep currency types separate:

- Stellar Jade.
- Star Rail Special Passes, used for the applicable limited banners.
- Star Rail Passes, used for standard warps.
- Oneiric Shards and other premium balances.
- Local mode currency and ordinary development materials.

For each currency, verify `opening balance + received - spent = closing balance`. If the difference includes an unattributed small gain, retain it as an explicit reconciliation item instead of assigning it to a guessed event. A reward from a previous session can be new to this session only if it had not already been counted and claimed.

When asked for today's total, define the time zone and boundary. Calendar midnight and the game's daily reset can divide overnight play differently. Use event timestamps or claim evidence to avoid counting yesterday's shop exchanges again. Do not report all currently owned tickets as tickets earned today.

Pull equivalents are a derived estimate, not an additional reward. Verify the current conversion and banner eligibility in the live UI before calculating. Preserve any gacha stop condition and do not draw merely to verify the balance.

## Small private checkpoints

Use a compact local record containing the task, current screen, completed and claimed items, remaining gates, allowed budgets, evidence paths, and next action. Keep detailed receipts in a separate local ledger. A new session should read the small checkpoint and a current screenshot rather than reload every past image.

Store account-specific progression privately. The public skill describes decisions and mechanics; it does not need a UID, player name, permanent roster, inventory, exact balance, named save, or personal directory.

## Token accounting when requested

Use actual local per-response usage records where available. Deduplicate by response identifier, sum each response's usage once, and cross-check against cumulative-counter differences. Do not sum cumulative totals. Cached input is included in input; reasoning may already be included in output. Keep these subsets separate without adding them twice.

Define the user's time zone and whether overnight work belongs to calendar dates or the task's start date. Separate this game chat from unrelated chats. Report total tokens, cache share, and noncached input plus output with clear labels. These counters do not by themselves establish subscription charges or quota percentages. Different play durations and objectives also prevent attributing a usage difference solely to the skill.

## Publishing

Build a public export from an explicit list of source files. Keep runtime state, emulator settings, screenshots, recordings, OCR output, and credentials out of version control. Cropping one corner is not reliable anonymization: identifiers can appear in menus, chats, nameplates, receipts, paths, and metadata.

Review the exact staged content and commit author metadata before publishing. Run `tools/check_public_tree.py` from the project root after staging. A private `--deny-file` can supply additional account-specific strings, one per line, without putting them in the repository. The checker reports only rule names and filenames. It is an additional check, not proof that all possible personal data has been detected.

This repository intentionally contains no raw game images or personal play ledger. Generate any public example from synthetic data or clearly non-personal game mechanics and review it before inclusion.

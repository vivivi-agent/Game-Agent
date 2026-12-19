# Game Agent

**For research purposes only.**

Reusable skills and small tools for studying agents that operate games through their visible interfaces.

## Onmyoji (阴阳师)

The [Onmyoji skill](skills/onmyoji/SKILL.md) provides Chinese-language playbooks for daily rewards, limited events, Soul presets, dungeon mechanics, spirit collection, hero trials, and PvP. It uses the visible game interface and includes checks for resource spending, lineup changes, and reward claims.

Copy the entire `skills/onmyoji` folder to your agent's skills directory. Sign in to the game yourself and provide an authorized interface tool. Keep account details, screenshots, device settings, and progress notes outside the skill. No previous chat or local game profile is required.

Try asking “用 $onmyoji 检查今天的限时活动和日常，先做快到期的，最后核对奖励。”

## Honkai: Star Rail

The [Honkai: Star Rail skill](skills/honkai-star-rail/SKILL.md) covers daily rewards, quests, party development, Simulated Universe, Divergent Universe, and event puzzles. It distills practical UI lessons into portable instructions rather than a particular player's account history.

The skill works with a computer-use tool or an authorized Android emulator session. An optional Python helper provides foreground-checked ADB screenshots and input. A geometry solver assists with visible tile-placement puzzles. Neither tool reads hidden game state.

The operating notes also cover capped-resource refills, role-based relic upgrades, weekly-cycle changes, delayed unlock modals, reconnect reconciliation, and optional token accounting. Account-specific continuation state and recognition templates remain private.

### Use the skill

Read `skills/honkai-star-rail/SKILL.md`, then load only the reference relevant to the current task. In a compatible agent application, copy the `honkai-star-rail` folder into that application's skills directory.

For the optional tools, use Python 3.9 or newer. The ADB helper also requires Android platform tools or an emulator's compatible ADB binary. Supply the binary, device selector, and foreground package for the current session; these are not stored in the repository.

```sh
python3 skills/honkai-star-rail/scripts/visible_adb.py --help
python3 -m unittest discover -s tests -v
python3 tools/check_public_tree.py
```

The privacy check inspects the Git index. Stage only the intended public source files before running it; review the staged diff and commit metadata before publishing.

### Local state

Keep screenshots, session notes, reward ledgers, and device configuration under `.private/` or outside the repository. These files are excluded from version control. Public instructions contain no player UID, player name, account inventory, personal balance, raw screenshot, credential, or personal machine path.

The research workflow observes the current interface, performs a small bounded action, and verifies the result. Purchases, gacha, premium currency, refills, rare selectors, and overwriting existing saves require an explicit user instruction covering that action. Account-specific authorization stays in the private session.

**Core resource rules:** neither Star Rail Special Passes nor Star Rail Passes may be used for warps without explicit authorization. Five-star relics, Planar Ornaments, Light Cones, and other valuable gear must not be consumed as enhancement materials without explicit permission, including through auto-fill. Normal party development uses dedicated EXP materials by default.

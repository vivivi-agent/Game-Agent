# Events and puzzles

## Event triage

Read the actual activity catalog and reward conditions once. Separate a currently claimable reward, an unplayed accessible challenge, a progression gate, and an unread notification. Check expiry and whether early access is offered. Do not infer a reward from a red dot alone.

Use an event's own Continue or Keep Playing route when a map area with a similar name leads elsewhere. A placement menu, side panel, or event NPC can contain the real activity entrance.

For score thresholds, identify the binding constraint before replaying: a recipe bottleneck, an upgrade cost, a missing trait, an unsuitable team, or a required second wave. Do not keep replaying the same near-miss score without a new approach. An optional stretch objective may not be needed to obtain the available main reward.

For enhanced-relic events, distinguish claimable access-card missions from the notification that owned cards can be spent. Inspect the eligible target, actual gear, main stats, and final equipped result. A sufficient build is a reasonable stopping point; compare marginal rerolls with improving a poorly equipped eligible teammate. After a useful universe run, check linked cumulative-clear missions once for newly earned cards.

If an action is unavailable in the current phase, recheck the phase and prerequisites. A genuinely different route or state can justify a fresh attempt. The same error after reconnecting is a reason to leave a checkpoint rather than loop the unchanged action.

## Trial-team combat challenges

Read mechanics instead of assuming raw damage wins. Examples observed in challenge modes include:

- Summoned enemies providing very high boss damage reduction until removed.
- Hit-count survival replacing ordinary HP, making conventional healing or shields ineffective.
- Two linked bosses reviving unless both are defeated within the allowed window.
- A temporary transformed ally with a special action for clearing the transformation.

Use visible trial characters when allowed and verify all intended team slots before starting. Trial availability can differ by difficulty. A harder mode with a much higher level and no trials is a different feasibility problem, not a mandatory next click. Returning from a clear may preselect that harder mode.

## Elastic aiming and companion minigames

Read each unit's actual passive and duration. A bonus that lasts only for the current turn is not permanent scaling. For an elastic launcher, drag away from the intended travel direction and release. Inspect friendly collision paths and planned wall bounces before committing.

Wait for motion and the next turn's selection ring. A kill-triggered extra action can return control earlier than an ordinary turn. A new wave changes positions, so a previously successful drag is not a universal coordinate macro.

If NPC matchmaking is available and fits the task, verify that player matching is actually off. Match rewards and menu honor/progress should agree. A return to the world in mid-fight without a clear result is not a victory.

## Tile packing and management events

Treat board expansion, overlap allowance, design level, workshop rating, revenue, attribute grades, traits, and reward tiers as separate values. Raising one does not establish the others. Spend only the activity currency covered by the task.

Transcribe the visible board using zero-based row and column coordinates. Record blocked cells, occupied fixed cells, piece shapes, permitted rotations, and overlap rules. If fixed pieces already overlap, include those cells in `double_occupied` so the solver accounts for the used overlap budget.

Use `scripts/packing_solver.py` when geometry search is cheaper than manual retries. Provide a candidate sequence of permitted pieces and a bounded node budget. Search results contain top-left bounding-box anchors and clockwise rotations; they do not include attribute calculations, directional buffs, optional bonuses, or symmetry rules. Verify those in the game.

Drag from a piece's solid cell after its card is fully visible. A tap may open a description rather than place the piece. Rotation can shift the bounding box or leave its handle at an old anchor, so inspect and correct the placement afterward. An invalid red piece is not part of a completed design.

A special chip may disappear from the palette when placed and shift the remaining cards. A buff that affects touching pieces on one side is not a whole-board bonus; rotation may change coverage without changing the buff direction. Verify the actual highlighted region and final attribute targets.

An overlap rule can limit both the number of shared cells and the number of layers in each cell. A third piece may be illegal even when it does not add another distinct shared cell. The bundled solver supports at most two layers and a total shared-cell limit.

After a successful assessment, process the full settlement, new-design display, rating confirmation, and following dialogue. A final quest can require a revenue threshold or a new assessment before the specified order appears.

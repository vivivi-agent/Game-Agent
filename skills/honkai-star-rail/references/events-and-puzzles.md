# Events and puzzles

## Event triage

Read the actual activity catalog and reward conditions once. Separate a currently claimable reward, an unplayed accessible challenge, a progression gate, and an unread notification. Check expiry and whether early access is offered. Do not infer a reward from a red dot alone.

Use an event's own Continue or Keep Playing route when a map area with a similar name leads elsewhere. A placement menu, side panel, or event NPC can contain the real activity entrance.

For score thresholds, identify the binding constraint before replaying: a recipe bottleneck, an upgrade cost, a missing trait, an unsuitable team, or a required second wave. Do not keep replaying the same near-miss score without a new approach. An optional stretch objective may not be needed to obtain the available main reward.

For enhanced-relic events, distinguish claimable access-card missions from the notification that owned cards can be spent. Inspect the eligible target, actual gear, main stats, and final equipped result. A sufficient build is a reasonable stopping point; compare marginal rerolls with improving a poorly equipped eligible teammate. After a useful universe run, check linked cumulative-clear missions once for newly earned cards.

If an action is unavailable in the current phase, recheck the phase and prerequisites. A genuinely different route or state can justify a fresh attempt. The same error after reconnecting is a reason to leave a checkpoint rather than loop the unchanged action.

## The Fluffy Movie: Overheated

Read the current order icons, patience bars, target, and available upgrades. In the dessert shop, the order of ingredients matters. Take a plate first until automatic plating is active.

| Order | Ingredient sequence |
|---|---|
| Fruit ice | Ice, strawberry, blueberry |
| Three matching pieces | Three of the pictured ingredient |
| Fish between two cubes | Cube, fish, cube |
| Two scoops on a cube | Cube, ice, ice |

Wait for production to finish, then use Prep. The first empty slot fills and other dishes stay put. Drag the finished plate onto the matching icon in the order. Deliver loose sides from their own stations. Check each tick, especially when a customer requests multiple identical dishes.

- **3-3** can be cleared before automatic plating. Keep a common fruit ice ready, leave space for a special order, and finish urgent orders with their sides. Alternate prep and delivery so all three slots do not fill with unwanted dishes. Automatic plating and faster baking can ease later stages.
- **3-4 through 4-2** introduce larger orders. When Blade takes over production during Feverish Hour, concentrate on delivery and loose sides. Resume manual prep when the effect ends.
- **4-3** uses a horizontal order for one customer. Deliver the opening fruit ices to separate slots, then read the next row afresh. During an extra opening, a request bubble on the right can be served with a matching plate for a timer benefit.
- Check comic submissions, store upgrades, operation count, individual limited missions, and the final completion reward separately. A full story meter can coexist with an unclaimed reward or an extra opening. Check linked pass and Relic Recon missions afterward.

In Relic Recon, compare cards held with the cumulative event counter. One claim can cover several missions. Opening a chest spends cards and equipping its contents changes the build. Stop after collecting cards on a rewards-only request.

## Awoo

Drag a recruit from the shop to an empty platform. A tap can open details. Drag a duplicate onto its deployed match to increase EXP and check for a level-up choice. Verify shop gold and unit EXP before retrying a merge after a connection problem.

Check whether the glowing infinity icon already indicates continuous battles. Tutorial wins, placement matches, honor, and permanent reward milestones have separate counters. Return to the event home page to check actual placement progress before continuing.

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

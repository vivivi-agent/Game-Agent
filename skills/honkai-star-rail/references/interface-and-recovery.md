# Interface and recovery

## Establish the surface

Use the active computer-use surface when it can perform the task. For an Android emulator, a compatible ADB connection can also provide visible screenshots and touch input. Discover the current device and foreground package; do not assume a particular installation directory, host address, port, account, or game region.

The bundled ADB helper uses a 1420 by 799 landscape reference frame. It reads the PNG's actual dimensions and scales coordinates. A materially different aspect ratio stops input instead of applying a stretched layout. Recalibrate positions when the game adds top-bar icons, changes language, or opens a different submenu.

```sh
adb devices
python3 skills/honkai-star-rail/scripts/visible_adb.py \
  --adb adb --serial DEVICE_SERIAL --package FOREGROUND_PACKAGE \
  snapshot --out .private/current.png
```

After inspecting the screenshot, supply actions in the reference frame:

```sh
python3 skills/honkai-star-rail/scripts/visible_adb.py \
  --adb adb --serial DEVICE_SERIAL --package FOREGROUND_PACKAGE \
  act --actions '[["tap",710,400],["wait",2]]' --out .private/after.png
```

`tap`, `swipe`, `drag`, `wait`, and `back` are supported. The helper validates the entire batch before sending any touch, checks foreground ownership before each input, and saves a fresh screenshot afterward. It does not know whether a tap means Claim or Purchase: read the current screen first. Capture output is deliberately unredacted and must stay private.

## Desktop input and emulator fallback

When the user prefers a desktop controller such as Skydive, start there. Locate the game viewport inside the emulator window. Exclude the toolbar, title bar, and letterboxing. A cropped window may hide a whole column of controls. Map points using the full viewport origin and size, then account for any crop. If the boundaries are unknown, use clearly visible controls only.

Check an observable result after input. Look for a new panel, a claimed tier, a check on the order, or movement relative to a landmark. A cursor over a button proves only that it moved. Let transitions finish and resolve any spinner before retrying.

If a control is clipped or a gesture had no effect, use ADB only when authorized. Verify the same session and foreground game from a fresh full emulator frame. Cancel the pending action if the screen or resources already changed. Otherwise send just the missing gesture in game coordinates, verify the outcome, then return to the preferred controller. Never replay a whole batch to fix one missed input.

If the user switches away, stop both input methods. Android foreground status alone cannot establish that the desktop window is still active.

## Navigation and movement lessons

- Labels take precedence over remembered coordinates. An Exit button may return to the challenge setup, and a menu's close button may return to the phone rather than the world. Verify the parent screen before using a world shortcut.
- Wait for a transition to finish before moving. Input during a loading animation may be dropped without moving the character.
- Use a continuous joystick-center-to-edge swipe when an edge hold only turns the character. Near an NPC, door, or obstacle, use short movements and inspect the new position. Long lateral movements can overshoot the interaction.
- Start camera drags on empty space in the right half of the screen. Starting too far left can move the character; starting on the party list can swallow the drag.
- The minimap's character arrow is not the camera's orientation. Teleporting or reconnecting may retain or reset the camera. Use visible landmarks and distance changes to confirm direction.
- An interaction generally requires proximity and the object's front. A marker behind a wall or a picture's dark grid back is not an actionable button. Step back into an intersection before searching around a corner again.

## Battles and text

Inspect the current auto-battle icon after every new battle. A tutorial or Equilibrium trial may prohibit auto even if the same shortcut works in an ordinary fight. A grey speed icon during animation does not establish that the saved speed setting changed. Do not toggle a known-on setting repeatedly.

If local template matching is available, require both the battle HUD and a validated off icon before enabling auto. Calibrate templates on positive and negative examples, including a disabled trial HUD and bright outdoor scenes. A near miss should return for inspection rather than lower the threshold and risk an unrelated tap.

Once auto is confirmed, observe for a bounded interval, such as 30 to 45 seconds. Stop local watching at a result, choice, unexpected screen, foreground change, or timeout. A watcher should not make purchases or choose rewards.

A dialogue helper may advance only an already observed dialogue arrow or continuation button and must stop at choices. A hide-UI icon is not a skip button. Read the skip confirmation because its layout can differ between events.

## Latency and reconnects

When a network spinner appears, wait and inspect. Additional inputs may be dropped or replayed on an unexpected screen. After a purchase or material operation, check the resulting inventory or receipt before retrying.

For an in-game disconnect, follow the currently visible reconnect or title-screen flow. Recheck the recovered world, party, camera, and current run. A universe run can resume in the same domain with a different view. Do not assume a pending shop transaction succeeded.

Use an explicit in-game resume operation where available. If a controlled app restart is needed, first verify the actual local-game package; a cloud-game launcher is a different application. Do not change the user's network or install software as an implicit reconnect step.

## Additional transition checks

- Back or Escape in the world can open an exit-game confirmation. Navigate with the observed phone/menu control and cancel an unintended exit prompt.
- If two short approaches fail, reframe from verified empty camera space and identify the object's front and obstruction. Do not chain directions while camera orientation is uncertain.
- Unlock animations can open an ability or story modal several seconds later. Process that modal and return to the parent before the next unlock; verify the item counter and remaining currency. Repeating the old button coordinates across a modal can do nothing or hit a different action.
- An occurrence may reconnect with rewards already committed but narrative unfinished. Reopen it and inspect the enabled continuation. Finish the remaining sequence without replaying a transaction or counting surviving receipts again.

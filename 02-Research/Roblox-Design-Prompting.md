# Roblox: limits, traps and how to ask Studio Assistant

**Topic:** Roblox
**Researched:** 2026-12-27
**Why:** One place for the Roblox facts that are easy to get wrong, so a prompt or a script starts from the real limits.
**Related:** [[High-Specificity-Prompting-Keywords]] · [[Movement-Code-and-Testing]]
**Asked as:** Roblox · Studio Assistant · save player data · game passes and developer products · stop exploiters

---

## Answer first

Let the server decide everything: money, purchases, damage and distance. Save with `UpdateAsync`, and treat a failed read as "unknown", never as a new player. Grant a paid product once per receipt in `ProcessReceipt`. Analytics events only arrive from the server of a **published** game, so Studio tests show nothing. Ask Assistant for one reversible change at a time, with exact object names and distances in studs, and use `/plan` for anything big.

No Roblox game has been built from this note yet. The facts come from Roblox's own docs, read on 2026-12-27.

## Saving players

- Load once when the player joins, change a copy on the server, then save on a timer, on leaving, on shutdown and right after a purchase.
- `UpdateAsync` reads the newest value before it writes. `SetAsync` overwrites blindly, so two servers can lose each other's work. The function you give `UpdateAsync` may not wait or yield.
- One key holds up to 4,194,304 characters.
- One server gets `60 + players × 40` normal reads per minute, and the same for writes. Ordered stores (leaderboards) only get `30 + players × 5` writes.
- One key takes 25 MB of reads and 4 MB of writes per minute.
- **Trade trap:** a player trades an item away, their save then fails because of bad data, and they rejoin with the item still there. Check both players' data before changing either.

## Selling things

| | Game pass | Developer product |
|---|---|---|
| Bought | once, kept forever | as often as they like |
| Check with | `UserOwnsGamePassAsync` | `ProcessReceipt` |
| Good for | a permanent perk | coins, a repair, a revive |

- Set `ProcessReceipt` **once**, in one server script, for all products.
- Return `PurchaseGranted` only after the item is saved. The same receipt can arrive again, even on two servers at once, so store its `PurchaseId` and skip it the second time.
- After `NotProcessedYet`, Roblox does not try again on a timer. It tries again when the player buys something else or rejoins.
- With no `ProcessReceipt` at all, purchases are marked as done and cannot be fetched again.
- Never grant from `PromptProductPurchaseFinished`. A cheater can fake it.

## Keeping cheaters out

- Check every value a player's device sends: its type, its range, and whether this player may do this now.
- **NaN trap:** `NaN` counts as a number and passes checks like `x < 0 or x > max`. Test `x ~= x` first and refuse it.
- **Buttons in the world are not safe either.** A cheater can change `MaxActivationDistance`, `HoldDuration` and `Enabled` on a `ProximityPrompt`. Only its `Triggered` event has a distance check on the server.
- A `ClickDetector` has no server checks at all. Check distance, state and speed yourself.
- Anchor the part a prompt sits on. A cheater can drag a loose part to themselves.

## Big maps

- Streaming is on by default for new places. Default radius: 64 studs minimum, 1024 studs target.
- Parts far away do not exist on the player's device. Keep quest progress on the server, not in a model.
- Set a model to `Persistent` when a local script must always find it, or `Atomic` when it must arrive whole.
- Paths for characters: at most 3,000 studs in a straight line and about 20,000 nodes. Listen to `Path.Blocked` and compute again, because a tree can stream in on the route.

## Phones, screens and speed

- Read `UserInputService.PreferredInput` (`Touch`, `KeyboardAndMouse` or `Gamepad`) and change the button hints when it changes. Do not guess from the device.
- Keep one layout usable with `UISizeConstraint` (smallest and largest size), `UITextSizeConstraint` (readable text) and `UIAspectRatioConstraint` (shape).
- 60 frames per second leaves 16.67 ms per frame. Open the MicroProfiler with Ctrl+F6. Test on the weakest phone you want to support, since a fast PC hides the problem.

## Measuring players

- `LogOnboardingFunnelStepEvent` is for the first session, once per player. `LogFunnelStepEvent` is for things that repeat, like a shop, and needs a session ID per try.
- Skipping a step marks the earlier ones as done, so log the steps in order or the numbers lie.
- Limits: 10 funnels, 100 steps each, 10 currencies, 3 custom fields, `120 + 20 × players online` events per minute.

## When something goes wrong
| What you see | Look here first |
|---|---|
| Progress reset to zero after joining | A failed read was treated as a new player. Stop, try again, and do not save over it |
| Paid or counted twice, also after a cancelled purchase | Count only in `ProcessReceipt`, and skip a `PurchaseId` you already stored |
| Free laps by driving back and forth over the finish line | The server counts a lap only after every checkpoint in order |
| Quest arrow breaks after driving far away and back | The target streamed out. Keep the progress on the server and find the model again |
| Shop NPC stuck in a doorway | `Path.Blocked` fired and nobody computed a new path |
| Old traps or a second payout in the next round | Things of the last round were not removed. Put each round in one folder and delete it |
| A co-op mission hangs when one player quits | Listen to `PlayerRemoving` and free what that player held |
| Lag in a busy town, though the phone preview looks fine | The preview runs on the PC. Measure on a real phone with the MicroProfiler, before and after |
| Players leave in the first minutes | An onboarding funnel shows at which step they quit |

## Asking Studio Assistant

- Give distances and scope: "within 30 studs", "each of the selected parts", and the exact name from the Explorer.
- Ask for look, materials and effects in separate passes, so each can be undone alone.
- `/plan` writes a plan that you can edit. Nothing runs until you press **Build**.
- Test with a server and two clients, not only solo: two players claim the same plot, one leaves in the middle, one rejoins.

Example:

> Inspect the selected garage plot without editing. Say who owns each lift. Plan one free repair that pays for a tool upgrade. Show when the server gives the money, what the owner sees on touch, and what a visitor sees. Test two claims at once, an owner who leaves, and a rejoin.

## Sources

- Saves: [limits](https://create.roblox.com/docs/cloud-services/data-stores/error-codes-and-limits) · [best practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices)
- Sales: [ProcessReceipt](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService) · [developer products](https://create.roblox.com/docs/production/monetization/developer-products) · [passes](https://create.roblox.com/docs/production/monetization/passes)
- [Security between client and server](https://create.roblox.com/docs/scripting/security/client-server-boundary)
- Worlds: [streaming](https://create.roblox.com/docs/workspace/streaming) · [paths](https://create.roblox.com/docs/characters/pathfinding)
- Devices: [input](https://create.roblox.com/docs/input) · [size modifiers](https://create.roblox.com/docs/ui/size-modifiers) · [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler)
- Numbers: [funnel events](https://create.roblox.com/docs/production/analytics/funnel-events) · [event limits](https://create.roblox.com/docs/production/analytics/event-types)
- Studio: [Assistant](https://create.roblox.com/docs/assistant/guide) · [writing prompts for it](https://create.roblox.com/docs/assistant/prompt-engineering) · [testing modes](https://create.roblox.com/docs/studio/testing-modes)

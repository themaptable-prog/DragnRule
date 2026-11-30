# Drag’nRule v0.03 — validation record

## Passed

- **37 engine scenarios.** Previous combat, route, exact casualty, troop conservation, saves, swarm distribution and XP checks remain covered. New coverage includes connected frontier progression, exactly one global finale, zero-defence neutrals, speed locking and all six speed values, perk-free single rounds and global ferry access, best-of-three wins and multiplayer tie-breaking, equal-budget preparation, visible/cancellable CPU intents, one-for-one small-army drawing, bounded heavy-army grouping, and all extra starting footholds on the tiny continent.
- **Campaign structure probes.** Completed campaign progression for 1, 2, 4 and 8 rulers on both Bumblemain and Pip. Checkpoints remained valid throughout, and every campaign had exactly one Tier 3 round. Winners were advanced directly; these tests validate structure rather than live balance or duration. Results are included in `tests/campaign-results.json`.
- **Interface and native canvas.** Setup defaults, speed and mode controls, legal drag target inspection, hover targeting, pointer release, reinforcement, individual mark counts, pause/resume, shopping, repeated frontier rounds, tier promotion and saved-game resume. Soft and gothic rendering execute against a native canvas. The legal-target/source/hover rendering was inspected visually.
- **Public mode flows.** Single-round and best-of-three modes were started through setup, defaulted to no perks, retained the selected speed, and reached their correct completed screens.
- **Local presentation.** Both visual styles remain independent between simulated clients and survive shared snapshots. Committed movement has no heading arrow.
- **Multiplayer adapter.** Two simulated transports verify host authority, seat ownership, acknowledgements, duplicate suppression, shared pause, checkpoint validation and multi-seat devices. The actual PlayLink panel initialises in the DOM harness.
- **Standalone edition.** Embedded scripts and assets start a playable battlefield without external runtime files.
- JavaScript syntax checks and ZIP integrity verification.

## Remaining device checks

Real WebRTC pairing, camera scanning, actual fullscreen permissions, touch/browser layout and completed live host handoff remain unverified. The adaptive rendering budget is a timing heuristic; physical device performance and visual polish still benefit from playtesting. No complete live CPU campaign duration or balance claim is made.

## Reproduce

No packages are required to play. Optional tests use Node.js 24:

```sh
node tests/engine.test.cjs
npm install
npm run test:ui
npm run test:standalone
```

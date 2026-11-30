# Drag’nRule v0.04 — validation record

## Passed

- **44 engine scenarios.** Retains coverage for combat, exact casualties, routes, troop conservation, campaign progression, saves, speed locking, swarm grouping and starting perks. New checks cover frozen pre-match review, readiness gating, readiness/XP-ledger persistence, once-only series grants, CPU-earned upgrades, useful fast-series perk choices, threatened-territory reinforcement, avoiding duplicate committed attacks and evacuation from an overwhelmed foothold.
- **Three perk layouts with actual levels.** DOM tests populate different players with Level I, II and III perks, cycle by clicking the summary body and screen backdrop, verify owner/player/table layouts, check empty cells, and confirm zero-width vertical table borders. Layout changes never advance simulation time or start a match.
- **Pre-match flow.** Summary appears before initial and subsequent rounds. Local shared-device seats start together. A simulated guest marks its seats ready, the host starts only after required readiness, and a guest cannot start the shared simulation. Single-round and series setup flows finish through the review gate correctly.
- **Series progression.** Normal activity XP and intermission grants are available to humans and CPUs. Shopping changes the next match’s perk summary. Reopening/restoring the same intermission does not award its grant twice. Single rounds remain perk-free by default.
- **Celebration dismissal.** Pointer movement immediately ends streamers/confetti. Screen clicks clear particles, including clicks on Next; the same click still performs its intended action. The victory result stays available after dismissal.
- **Interface/native canvas.** Actual app and PlayLink panel initialise in a DOM harness. Existing drag feedback, individual-unit rendering, both local visual styles, pause, shop, progression and resume checks pass. Canvas drawing executes against a native renderer.
- **Multiplayer adapter.** Two simulated transports verify host authority, readiness, seat permissions, command acknowledgements, duplicate protection, shared pause, snapshots and handoff checkpoint validation.
- **Campaign structure.** Directly advanced winners complete the campaign for 1/2/4/8 players on Bumblemain and Pip; every campaign has one global finale. These are structural checks, not measured play durations.
- **CPU stress checks.** Medium and hard CPU pairs run through 2,000 match seconds at maximum speed with valid nonnegative integer troop counts. They made 25 and 33 captures respectively in those bounded runs; no match-duration or universal win-rate claim is inferred.
- **Standalone edition.** All scripts/images embedded, pre-match summary loads, Start match enters play without external runtime files.
- JavaScript syntax checks and ZIP integrity validation.

## Remaining device checks

Physical WebRTC pairing, camera scanning, browser fullscreen permissions, real touchscreen/layout polish and completed live host handoff remain unverified. DOM/native-canvas checks and simulated transports do not replace device playtests. CPU balance is still best assessed through play.

## Reproduce

No dependencies are needed to play. Optional development checks use Node.js 24:

```sh
node tests/engine.test.cjs
npm install
npm run test:ui
npm run test:campaign
npm run test:standalone
```

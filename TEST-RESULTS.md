# Drag’nRule v0.02 — validation record

## Passed

- **27 engine scenarios.** The original 22 combat, geography, route, troop conservation, ownership, progression and save-validation scenarios remain covered. Five additional scenarios check one-tenth production/travel/combat rates, exact 5/10/20/50/10/5 launches with a scout gap, integer conservation for tiny swarms, one-tenth XP awards, and one-time v0.01 save migration.
- **Interface and native canvas.** Setup, pointer dragging, friendly reinforcement, actual main-cohort rendering, pause/resume, sequential perk shopping, tier transitions and saved-game resume pass through the real app. Both soft and gothic battlefield/atlas drawing code execute against a native canvas renderer. The gothic battlefield rendering was inspected visually.
- **Local style scope.** Toggling style preserves the exact game checkpoint; local preferences persist; gothic perk names appear. A simulated multiplayer guest can choose gothic while the host remains soft, and subsequent snapshots preserve those independent choices. No visual-style field enters the shared rules.
- **Fullscreen entry points.** The splash gesture and explicit fullscreen controls call the fullscreen API in the DOM harness. Browser permission and device support remain outside the harness.
- **Multiplayer adapter.** Two simulated transports verify host authority, seat ownership, command acknowledgements, duplicate suppression, synchronised pause, compact checkpoint validation and multiple player seats on one device. The actual PlayLink panel also initialises in the interface harness.
- **Standalone edition.** All scripts and images are embedded; no external stylesheet or script is required. The bundled page starts a playable battlefield with no application errors in the DOM harness.
- **Stress exercise.** Eight hard CPUs, Tier 3, all-range movement and all-source grouping ran for 120 real-rate simulated seconds. Counts remained nonnegative safe integers. The observed peak was 132 in-flight cohorts, and the final raw checkpoint was approximately 90 KB.
- JavaScript syntax checks and ZIP integrity verification.
- The splash image bytes are unchanged from v0.01; both styles use that one illustration.

## Not verified here

Live WebRTC connections between physical devices, camera scanning, actual browser fullscreen permissions, real touchscreen/browser layout, and completed live host handoff remain unverified. Native-canvas and DOM checks do not replace those device checks.

## Reproduce

No packages are required to play. Optional checks use Node.js 24:

```sh
node tests/engine.test.cjs
npm install
npm run test:ui
npm run test:standalone
```

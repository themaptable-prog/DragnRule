# Drag’nRule v0.01 — validation record

## Passed

- **22 engine scenarios:** deterministic geography; connected minimum-size battlefields at all 62 origins; one attacker versus one defender; empty-region capture; exact Tier 3 casualty accounting; seven-player fair combat; ownership changes under queued attacks; source-based pressure; overflow; troop conservation across launch/travel/arrival; move range, source-count and ownership checks; equal distribution; redirect gating/cooldown; sea gating/connectivity; elimination with forces still travelling; save/restore determinism; tier progression and inherited ownership; solo victory conditions; setup/save rejection; ordinary moves cannot split a force; ocean routes avoid land; malformed path and duplicate-player save rejection.
- **Real application DOM harness:** the actual PlayLink module initialises without application errors; setup tabs; eight themes; three-player setup; shared-device seat switching; pointer drag release; tap-to-reinforce; pause/resume; atlas; perk inspection; victory; purchase and sequential shop handover; device management during shopping; Tier 2 transition; compact saved-game reload.
- **Native canvas rendering:** the battlefield and atlas drawing code run against a native canvas renderer, rather than only no-op drawing stubs. The internal battlefield rendering was inspected visually.
- **Two-client simulated transport:** host authority; rejection of commands for another device’s seat; guest commands; authoritative state updates; acknowledgements; duplicate command suppression; shared pause; compact handoff checkpoint validation; two player seats on one device; loss of permission after reassignment.
- **Stress exercise:** eight hard CPUs, all-range movement and all-source grouping, Tier 3, 120 simulated seconds. Troop counts remained nonnegative safe integers. After cohort bounding, the observed peak was 786 in-flight cohorts; the final raw checkpoint was approximately 466 KB. The wire format deduplicates movement paths further.
- **Single-file edition:** all three embedded scripts load; every image is embedded; no external scripts or stylesheets are required; setup starts a playable battlefield without application errors in the DOM harness.
- JavaScript syntax checks on the engine and application.

## Not verified here

- Real WebRTC pairing or gameplay between physical devices.
- Camera scanning, public PeerJS connectivity, real disconnect/rejoin or completed live host handoff.
- Real-browser layout, browser audio/fullscreen permissions, or physical touchscreen gestures. The available cloud browser could not reach the local development server. The DOM/pointer and native-canvas checks above do not substitute for a browser/device playtest.

## Reproduce

No installation is needed to play. Optional developer checks:

```sh
node tests/engine.test.cjs
npm install
npm run test:ui
```

Node.js 24 is recommended for the optional development dependencies. Test results are observations for this build, not a guarantee of network compatibility or balance on every device.

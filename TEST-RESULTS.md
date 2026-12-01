# Drag’nRule v0.07 verification

Completed checks:

- **46 engine regression scenarios pass.** Exact one-for-one combat, conserving swarms, legal movement, CPU tactics, XP, readiness, progression and saves.
- **55 map/start/campaign scenarios pass.** Every tier and capacity scale with 0–3 extra starts and eight players; exact starting totals; no inherited footholds across 14 rounds; old briefing-save repair; all six deterministic presets; corridor/ring/hub topology; connected archipelago sea routes; malformed/mixed/duplicate IDs and missing sea routes; JSON geometry reproduction; custom-map purchase limits; 15-round main-continent campaigns.
- **Interface/native canvas checks pass with no recorded errors.** All six public preset setup flows; atlas region controls through continent/realm/district/patch; canvas click/double-tap; origin selection; fitting the exact opening campaign footprint; custom selection toggles; local save/load; export/copy/paste/file import; map-name escaping; validation states; tier change; guest read-only controls; and opening starting previews without disturbing the perk-summary layout.
- **Simulated two-device adapter checks pass.** Custom-map setup creates identical region IDs on both clients, readiness/start synchronises, and a custom-map handoff validates. Existing tests cover seat permissions, acknowledgements, duplicate protection and shared-device seats.
- **Campaign structure matrix passes.** New Bumblemain campaigns with 1, 2, 4 and 8 players each finish in 7 patch + 7 district + 1 global rounds. Pip has a shorter district chapter. Connectors can increase battlefield size; tested maximum was 80 territories.
- **Standalone HTML check passes.** Five inline scripts, embedded styles and both artworks. It reaches a playable match without external runtime dependencies.
- **Render audit.** Inspected native-canvas atlas renders including the complete ring and selected archipelago. Fit battlefield frames all included territories and keeps neighbours visible.

Limits: these are engine/DOM/native-canvas and simulated-transport checks. Physical-device WebRTC, camera pairing and touch-device ergonomics were not verified. No repository push or live deployment was performed. The production PlayLink module and existing artwork are unchanged.

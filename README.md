# Drag’nRule v0.02

A standalone, cartoon territory strategy game for 1–8 rulers. Includes local play, shared-device seats, three CPU levels and a PlayLink multiplayer adapter.

## What changed in v0.02

- Production, travel, combat and CPU decision rates are **10× slower** than v0.01. Capacities and exact one-for-one losses are unchanged. Redirect cooldowns remain 60 / 30 / 10 real seconds.
- Every XP source grants **one tenth** of its previous award. Perk costs stay the same. Because production is slower too, production XP accrues at one hundredth of the previous rate per real second.
- Troops leave as a compact, six-part swarm with scouts and a gap before the main body. A heading arrow makes committed movement readable.
- **Soft & sunny** and **Comic gothic** are complete local visual styles. Each device chooses its own presentation using the moon button or Settings → Visual style. Gothic has eight corresponding gloomy palettes, caped grumpy commanders, gravestone neutrals, tiny cloaked troops, dark sails, bat confetti, and a bat-winged trophy. Mechanics, ownership and host settings do not change. The same splash illustration is used in both styles.
- Fullscreen is requested on an interactive splash entry and on setup/start gestures when the fullscreen preference is enabled. Explicit fullscreen controls are available on the home, setup, game, pause and settings screens. Shift+F toggles fullscreen during play. An automatic splash timeout does not attempt fullscreen without a gesture. Browsers retain control over whether fullscreen is permitted.
- Existing v0.01 saves import automatically. In-flight movement is slowed and banked unspent XP is divided by ten **once**. Already bought perks, counts, stats and progress are kept. Use v0.02 on every connected device; v0.01 and v0.02 are different multiplayer protocols.

## Play immediately

**The simplest option:** open `Drag-nRule-v0.02.html` in a modern browser. This single file contains the whole game, splash artwork, fallback logo and PlayLink. No installation is required for solo or same-device games.

**If using this extracted folder:** open `index.html`. Keep the other files and `assets` folder beside it.

Tap the splash artwork or wait briefly. Choose **Let’s rule**, choose your rulers, then **Make a little history**. The default is you against one medium CPU.

- Drag from a territory you own to a destination, and release to commit **all** its troops.
- Drag over other territories belonging to that same ruler to group sources. The final territory is the destination, including when reinforcing a friendly territory.
- Alternatively, tap a source and then a destination.
- Tap your selected territory to inspect its exact count and capacity.
- Use the coloured ruler buttons to switch between humans sharing one device.
- Wheel/pinch to zoom; drag empty or inactive space to pan; the fit button recentres the battlefield.
- Keyboard: 1–8 selects your ruler; F fits; Escape pauses or cancels selection. Focus the canvas and use Tab / Shift+Tab to cycle territories, then Enter to select/send.

Only **Sharing is caring** divides a force. Ordinary moves do not split a combined garrison.

## Put it on GitHub Pages

1. Open the repository you want to use for Drag’nRule.
2. Upload the **contents** of this folder so `index.html`, `app.js`, `engine.js`, `style.css`, `playlink.js` and `assets/` are together at the published location. You do not need `tests/` or `package.json` to run the game.
3. In repository **Settings → Pages**, choose **Deploy from a branch**.
4. Choose the branch containing the files, choose the folder containing `index.html`, then save.
5. Open the website address GitHub shows when the deployment finishes. Send that same address to each device.

Alternatively, publish just the standalone HTML renamed to `index.html`. It already contains every runtime asset. No private server or database is used by Drag’nRule.

## Connect devices

1. Open the same compatible game on every device. HTTPS hosting is recommended for camera access.
2. On the host, choose **Connect devices → Create lobby → Direct QR**.
3. On the guest, choose **Join lobby → Scan QR**. The guest scans the host’s invite; the host then scans the guest’s reply. Photos and pasted codes work if scanning is unavailable.
4. Close the device panel and open **Let’s rule → Rulers**. Assign each human ruler to the appropriate connected device. One device can hold several rulers. CPUs use game seats without needing a connection of their own.
5. Reopen **Devices** and have every connected device mark **Ready**.
6. The host starts with **Make a little history**, or the lobby’s Start game button.

Direct QR needs a reachable local network route, usually the same Wi-Fi. Optional PeerJS mode uses the public services documented in `PlayLink-README.md`; both devices must explicitly enable it. No TURN service is bundled, so arbitrary Internet connections are not guaranteed. A local relay helps pairing and does not provide Internet traffic forwarding.

The connection host runs the simulation. Guests send commands; the host validates their seat ownership, current state, source limits and routes before applying them. Commands have acknowledgements, duplicate protection and bounded retries. Compact, ordered snapshot chunks restore the current simulation on guests.

Host-controlled seat assignments are also available in **Pause → Who’s at the controls?**. A guest requesting pause pauses the shared battlefield. During perk shopping only the device holding the current ruler may buy or finish that ruler’s turn. CPUs shop automatically.

Temporary connection recovery pauses the host simulation. Rejoining triggers a fresh snapshot. Use PlayLink’s **Hand off and leave** for a planned host transfer. The new host restores the checkpoint; human seats belonging to departed devices move to the new host. Sudden unrecoverable host loss ends the connection session. The latest received campaign checkpoint remains available through **Keep ruling**, which resumes locally and places human seats on that device. It is not automatic host election.

## World and campaign

The map is fictional and predetermined. Coastlines and subdivisions are deterministic across devices. Only the active tier’s territory outlines are displayed. Muted land outside the battlefield is not playable; actual coastlines have cliff edges and surf.

| Continent | Size | Realms |
|---|---|---:|
| Bumblemain | Massive | 16 |
| Wobblewild | Large | 10 |
| Sunspoon | Large | 10 |
| Mossmallow | Large | 10 |
| Puddlewick | Medium | 6 |
| Lilacrest | Medium | 6 |
| Crumbly | Small | 3 |
| Pip | Tiny | 1 |

The world has 62 realms. Each realm contains 32 districts; each district contains 10 patches. Subdivisions are generated when needed: 1,984 districts and 19,840 patches in total. Keeping at least 32 districts per realm lets even Pip support the default eight-ruler battlefield requirement.

| Tier | Territory | Base capacity | Base production |
|---|---|---:|---:|
| 1 | Patch | 30 | 0.18 troops/second |
| 2 | District | 100 | 0.6 troops/second |
| 3 | Realm | 1,000,000 | 6,000 troops/second |

The optional capacity/production rule scales the whole table by ½, 1 or 2. Capacity and production perks then act independently.

A standard campaign has three battlefields: patches, then districts, then the global realm battlefield. Conquer **every** active territory to win a round. A one-ruler game is a solo neutral-conquest challenge; it does not award an immediate win. Quick match ends after its selected starting tier.

Between rounds, earned XP and perks carry forward. Completed territory stays in the campaign record. Conquered child territories promote to ownership of their parents on the next battlefield. Troop counts reset to the next tier’s starting allowance. Other rulers receive fresh, unused origins and return after elimination. At the global tier, every realm is active and elimination is final.

Local battlefields include complete neighbouring subdivisions, so their count may exceed the configured minimum. The default target is `8 + 3 × (rulers − 1)`. Custom settings must fit the chosen continent at district scale; Pip supports at most 32 districts.

## Combat and movement

- **One attacker removes one defender and is lost.** An additional surviving attacker is needed to capture a territory left at zero. One unit captures an already empty territory.
- Ownership changes do not cancel incoming attacks. Queued enemies continue against the new owner.
- Each destination has a shared combat clock at 4 beats per second. Attacking players rotate fairly through its ordinary slot. Seven attackers do not multiply its base loss rate.
- Tier 2/3 use larger integer arithmetic batches per beat to preserve playable battle duration. Every casualty remains exactly one-for-one; batches never let one attacker kill several defenders.
- Many little hands permits up to three additional slots when distinct source territories of that player are actively contributing. Repeated orders from one source do not create extra source slots.
- Orders reserve troops immediately on release. The source can produce new troops while the committed force launches. Source capture does not change the travelling force’s owner.
- Swarms launch in six discrete groups of approximately 5%, 10%, 20%, 50%, 10% and 5%. The first two scout groups leave at the start, then there is a visible gap before the last 85% leave together in a short burst. Integer rounding conserves every troop. The base launch finishes at 2.2 seconds; launch upgrades shorten it. There is no continuous per-frame stream. Visual marching marks are bounded samples; exact counts are authoritative.
- Routes obey the selected shared-border limit. Intermediate land territories are passed without interacting. Sea links join coastal realms, with ocean routes avoiding intervening landmasses.
- Sailing speed changes only while the cohort is on the ocean part of its route. The little boat disappears on land.
- Friendly reinforcements may exceed normal capacity. Production stops above the normal cap and resumes below it; overflow is not permanently added to the normal cap.
- Redirection affects unreleased and travelling cohorts. Troops already at the previous destination remain there. Travelling cohorts follow their current route to the next territory centre before taking the new route; they do not teleport or cut across coasts.
- An eliminated ruler has no owned territory, no unreleased troops, no travelling troops and no troops waiting in combat. The player removing their final force receives the elimination XP.

## XP and perks

Campaign upgrades reset for a fresh campaign. Browser preferences and an unfinished campaign can be retained locally.

XP before Bright spark: 0.1 XP per Tier 1-equivalent troop produced, 1.2 per first capture of a territory by that ruler in the round, 6 per elimination and 14 per battlefield victory. A territory only grants capture XP once per ruler per round. Production XP is normalised by tier and capacity scale.

All eleven perks have three purchasable levels, with each level costing the listed base price multiplied by its level number.

| Perk | Base XP | Levels 1 / 2 / 3 |
|---|---:|---|
| Busy bees | 70 | Production +20 / 40 / 60% |
| Room for more | 80 | Capacity +25 / 50 / 75% |
| Out you pop | 55 | Release-speed factor +20 / 40 / 60%, shortening launch duration |
| Happy feet | 65 | Land speed +15 / 30 / 45% |
| Second thoughts | 95 | Redirect every 60 / 30 / 10 simulation seconds |
| Sharing is caring | 90 | All neighbours / chosen neighbours / chosen reachable destinations |
| Bring a neighbour | 120 | 1 / 2 / 3 extra adjacent starting territories |
| Whatever floats | 90 | Sailing at 45 / 70 / 100% of current land speed |
| Many little hands | 110 | Up to 1 / 2 / 3 extra combat slots from distinct sources |
| Early birds | 60 | Starting allowance +20 / 40 / 60% |
| Bright spark | 85 | XP +10 / 20 / 30% |

At global entry, anyone without sailing spends up to 90 banked XP on its first level; a global-stage grant covers any shortfall. This prevents ocean deadlocks while retaining the earlier sea-travel purchase.

Sharing level 1 distributes equally among valid neighbours plus home, leaving division remainders at home. At levels 2/3, double-tap the source, tap destinations to toggle them, then double-tap the source to commit. Sharing level 3 overrides the normal border limit, but still requires a valid land/sea route. Redirection likewise allows any reachable destination; neither perk grants sailing.

Marching visuals use five count bands: individual dots, ringed squads (10+), pennants (100+), square standards (1,000+) and golden banners (100,000+). Their quantity is sampled to maintain similar screen density across tiers. They are not a second, rounded troop accounting system.

## CPU personalities

All CPUs have the same rules, production and XP as humans. None reads hidden information or receives a resource bonus; the board is fully visible to everyone.

- **Easy · Daydreamer:** thinks roughly every 28 seconds, picks less efficient targets and sometimes attacks with insufficient force.
- **Medium · Schemer:** thinks roughly every 14 seconds, favours affordable captures and brings rear garrisons toward contested frontiers.
- **Hard · Mastermind:** thinks roughly every 6.5 seconds, evaluates legal grouped attacks and reinforces the frontier.

Decision times vary by ±20%. Current CPUs do not use scatter or redirection; their difficulty comes from target selection, coordination and reaction time.

## Saves and comfort

Preferences and the current campaign are stored in this browser when storage is available. Progress autosaves approximately every three seconds during play and on tab hiding. Backgrounding the host pauses the battlefield rather than running unattended. Use **Pause → Download campaign save** for a portable checkpoint; import it through settings.

Local-file storage behaviour differs between browsers. If a browser clears its data or changes the site’s origin, its save may not be available. A downloaded campaign JSON is the reliable portable copy. Saved and imported local campaigns place all human rulers on the current device.

Sound is generated locally, with no audio download. Reduced motion removes screen rumble, pulsing, decorative marching motion and the confetti flood; rules and counts stay unchanged. Stronger interface contrast and optional fullscreen are available.

## Validation and limits

`TEST-RESULTS.md` records checks completed for this build. Engine tests exercise the actual combat, movement, campaign and save logic. Interface tests exercise the real app and real PlayLink panel creation using a DOM harness, then check the multiplayer adapter using two simulated transports. Native canvas rendering is also exercised.

**Live WebRTC connections across physical devices, camera scanning, and end-to-end host handoff were not verified in this build environment.** Direct QR and PeerJS behaviour still depends on browser permissions and network reachability. Real-browser visual/layout and touch-device checks are also still needed; the available cloud browser could not reach the local test server.

Simulation and visual swarm counts are deliberately bounded. Up to 160 committed source orders can be active at once; commands exceeding that transient limit are rejected rather than growing an unbounded simulation. A guest with an obsolete state may receive a rejected-command message and a fresh snapshot. There is no background server, cloud account, automatic host election or permanent cross-campaign power progression.

## Developer checks

The moon button or G during play toggles the visual style on this device. Style preferences never enter the shared lobby settings or campaign checkpoint.

No npm packages are needed to **play**. To run the optional tests, use Node.js 24:

```sh
node tests/engine.test.cjs
npm install
npm run test:ui
```

The UI harness uses jsdom and optional native canvas support. `build-standalone.py` rebuilds the single-file edition from this folder. The bundled PlayLink module and its third-party licence notices are retained unchanged; see `PlayLink-README.md` for its complete connection API.

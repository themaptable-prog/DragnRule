# Splash artwork

The project splash illustration was created with the built-in image-generation tool and embedded as `assets/splash.webp`. A hand-authored SVG wordmark/totem is included as `assets/logo.svg` and acts as the loading-image fallback. There is no extra text over the splash illustration.

Final generation prompt:

> Use case: stylized-concept. Asset type: splash screen background for a playful territory strategy browser game called Drag'nRule. Create a landscape illustration with absolutely no text, no letters, no interface. A soft tactile cartoon miniature fictional landmass with rounded patchwork territories in coral, turquoise, sunflower yellow and violet, thick toy-like cliff edges above a calm pale teal ocean with curling squiggle waves. Four charming very simple player totems made ONLY of a cylinder body and a spherical head, no limbs, leaning in different directions as if commanding their armies. Many tiny dot soldiers with two tiny marching dot feet stream in curving swarms across the land. A single tiny friendly sailboat carries a dot soldier near shore. Warm fuzzy funny toy-diorama art, bright yet sophisticated, creamy soft light, slight isometric view, clear composition, no real world geography, no explosions, no weapons, no violence, no text, no watermark. The image itself is the entire splash artwork, wide composition.

## Comic gothic equivalent (v0.05)

`assets/splash-gothic.webp` is the new locally selected gothic splash/hero asset, generated with the built-in image tool using the original sunny splash as its reference. Optimised to WebP for the game; the source remains separate. The sunny splash is retained unchanged. Both are embedded in the offline HTML build.

Final generation prompt: “Use case: style-transfer. Create the comic gothic dark-mode equivalent of this Drag'nRule game splash artwork. Preserve its wide landscape composition, four cylinder-bodied spherical-headed totems leaning to direct little marching dot armies across colorful territories, coastline cliffs, central bridge, little castles, water and one tiny unit on a sailboat. Turn the sunny world into a cute trying-to-be-grim moonlit cartoon: chunky ink outlines, subtle comic halftone shading, muted plum/navy cliffs and ocean, glowing mint, coral, lavender and candle-yellow players. Give totems silly stern eyebrows and miniature capes, castles gothic pointed roofs, pine trees crooked shapes. Friendly charming mock-spooky mood, readable vibrant silhouettes; no violence, explosions, text, letters, logos or watermark. Keep all major objects fully in frame. Full-bleed polished game illustration, same wide aspect ratio as reference.”

Totem previews and battlefield characters are drawn by the same canvas renderer. Six accessory silhouettes have paired sunny/gothic appearances; each device renders the shared style ID through its own visual theme.

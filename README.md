# Turbo Toofan Warzone

A 3D car-combat battle royale that runs entirely in the browser. Drive an armed car, fight AI cars that also fight each other, and survive the shrinking zone — the last car standing wins.

**Play:** https://im-njk.github.io/turbo-toofan-warzone/

**Android APK:** https://github.com/Im-njk/turbo-toofan-warzone/releases/latest/download/TurboToofan.apk (open on your phone and allow installing apps from this source)

## Features

- **Battle royale:** 6, 10 or 15 cars (Easy / Hard / Insane), shrinking zone, kill feed, name tags
- **Damage you can see:** as HP drops scratches and chipped paint spread over the body and the paint turns sooty and dull, pieces of the body fly off at 75 / 50 / 25 % and stay on the ground, the engine smokes (thicker and darker the worse it gets), sparks pop, and below ~15 % it catches fire; below 40 % the engine misfires — power keeps cutting out with a jolt, exhaust pops and a puff of smoke, and top speed drops
- **Rocks:** tall rocks are solid walls — collisions use the car's real shape against the rock model's real footprint, so clipping a rock with a corner spins you round, scraping along one slows you and throws sparks, and a hard crash costs HP — while but about 4 in 10 rocks are low and sloped — drive over their real surface (sampled from the rock model); each of the four wheels rests on the ground under it, so tyres don't sink into rocks, or hit them fast to jump; bots drive over them too and low ones don't stop bullets
- **Map — Hill Valley:** a green hilly valley with real rolling hills and valleys and slope physics: cars slow down uphill, speed up downhill and slide on side slopes, fly off crests at speed (little air control), land with suspension bounce, dust and camera shake, and tilt to fit all four wheels to the ground
- **Garage:** pick your car (Formula racer / Muscle car / Monster truck) and its colour
- **Physics:** bicycle-model steering (a car at rest cannot turn; turning radius grows with speed), progressive steering, braking before reverse, tyre grip and drifting with skid marks, body roll and pitch, momentum-based collisions
- **Weapons:** roof minigun (15-round magazine, 1.5 s reload), homing missiles, nitro ramming, explosive barrels
- **Sound:** a different synthesised engine for each car (high-revving formula scream, burbling V8-style muscle car with exhaust pops, deep monster-truck rumble) that revs with speed and nitro, nearby enemy engines, tyre screech on braking and drifts, punchy gunshots, missile launch whoosh and in-flight rocket hiss, distance-based explosion booms, reload clicks
- **Weapon effects:** glowing tracer rounds, star-shaped muzzle flashes, ejected brass shell casings, missiles with fins, exhaust flame and smoke trail
- **Cameras:** third person and first person
- **Graphics:** Low / High / Ultra (Ultra on desktop: bloom, colour grading, FXAA, reflections), real-time shadows, procedural textures
- **Mobile:** landscape fullscreen; choose a floating joystick or steering + gas/brake buttons; optional auto-fire; adjustable button size, opacity and drag-to-move layout; vibration
- **Controller:** Xbox / PlayStation / standard gamepads with analog triggers and stick, rumble, and menu navigation
- **Custom controls:** rebind every keyboard key (two slots per action) and every controller button from the Controls menu

## Multiplayer

Tap **Multiplayer** on the menu:

- **Public match**: up to 10 players per room. Whoever joins before the 25-second countdown ends plays; bots fill the empty spots.
- **Create private room**: you get a 6-digit Room ID. Friends enter that number in Multiplayer and tap **Join**. The host picks the map and the bot difficulty, can fill empty spots with bots, and taps **Start**.

**Voice chat**: everyone in a room can talk. In the lobby or the pause menu, the **Mic** button turns your mic on or off, the **Volume** slider sets how loud the others are, and the speaker button next to a player mutes just them. During a match the mic button sits next to pause, and whoever is talking shows up in green at the top. The mic starts off; the first time you turn it on, the phone or browser asks for permission. In multiplayer the game sounds (gunfire, engines, explosions) play at half volume and drop further while a teammate is talking, so speech stays clear.

How it works: there is no separate game server. The host's browser or app runs the whole match (bots, bullets, zone, damage), and the other players connect straight to the host over WebRTC (the free public [PeerJS](https://peerjs.com/) server only introduces them). So:

- If the host leaves (leaves the room, closes the app or loses the network), one of the remaining players becomes the new host automatically and the match carries on from where it was. The Room ID stays the same.
- An internet connection is needed. Some strict networks (such as some office or college Wi-Fi) can have trouble connecting.

## 3D car models

The game can use realistic `.glb` car models: put the file in the `models/` folder and list it in `models/cars.json`. A car type with no model gets the built-in car. Full guide: [models/README.md](models/README.md).

## Controls

| Action | PC (default) | Controller (default) | Mobile |
|---|---|---|---|
| Drive | W A S D / arrow keys | RT gas, LT brake, left stick steer | Joystick, or ◀ ▶ + Gas / Brake |
| Fire (hold) | Space / left mouse | RB | Fire button (or auto-fire) |
| Reload | R | X | automatic |
| Missile | F / right-click | LB | Missile button |
| Nitro | Shift | A | Nitro button |
| Camera | V / C | Y | Cam button |
| Pause & settings | P / Esc | Start | II button |

All keys and controller buttons can be changed in **Controls** (main menu or pause menu).

## Tech

The game is a single self-contained `play.html` using [three.js r128](https://threejs.org/) from a CDN. All models, textures and sounds are generated in code — no external assets. Progress (wins, car setup, map, camera, graphics level) is saved in `localStorage`.

Run locally by opening `play.html` in a browser, or serve the folder with any static server.

## Android app

The `android/` folder is a small native Android app that shows the game in a fullscreen, landscape WebView with three.js bundled inside, so it plays offline. Every push to `main` that changes `play.html` or `android/` runs the **Build Android APK** workflow, which builds the APK on GitHub and attaches it to a new release. The APK is signed with a shared key kept in the repo so new versions install over old ones; a Play Store release would need its own private key.

## Map props

`models/props/` holds the realistic rocks and explosive barrel, `trees.glb` (pines, firs, saplings, bushes and grass — trees in the arena have solid trunks and sway when hit, bushes slow you down and shed leaves), `wreck_sports.glb`, `wreck_muscle.glb` and `wreck_offroad.glb` (burnt, dented versions of the three cars that stay on the map as solid obstacles when a car is destroyed), and `gun.glb`, the minigun mounted on every car's roof (its barrels spin while firing). Props are simplified with Draco compression; files ending `_lo` are lighter versions sharing the full model's textures, used on Low graphics and for small objects. A loading screen with a progress bar waits for all models (up to 45 s); only if a file fails to load does the game use its built-in low-poly shape for it, so nothing breaks.

## Credits

- Sports (formula) car model: ["( FREE ) Formula One LP-830 SDC"](https://sketchfab.com/3d-models/aeebdfa53e294e0390f3c2e8bbfe31b6) by Lambo_SC04, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: livery texture (with third-party logos) and branded tyre texture removed, body made paintable, compressed.
- Muscle car model: ["Classic Muscle car"](https://sketchfab.com/3d-models/641efc889e5f4543bae51d0922e6f4b3) by Lexyc16, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: body made paintable, wheels renamed, compressed.
- Monster truck model: ["[Monster Truck Game] Bootleg Bigfoot"](https://sketchfab.com/3d-models/33098ac994d7437f83c235033b849bc6) by Jorma Rysky, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: one of the five truck variants kept, tyres split into four wheels, red parts made paintable, simplified, textures resized, compressed.
- Winner's driver: "PSX F1 Racer Full Suit Gameready" by [PROJEKTSANSSTUDIOS](https://sketchfab.com/projektsansstudios), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: animation removed (poses are made in code), textures resized, compressed; suit tinted to the car colour in game.
- Map props (rocks, explosive barrel): [Poly Haven](https://polyhaven.com/models), [CC0](https://creativecommons.org/publicdomain/zero/1.0/). Changes: simplified, textures resized, compressed.
- Roof gun model: ["Low-Poly M134 Minigun"](https://sketchfab.com/3d-models/eed0c95de51b4895a48c5729582732cc) by TastyTony, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: rig baked to static mesh, barrels split out so they spin, recoloured, simplified, compressed.
- Trees and bushes: ["Low Poly Forest Tree Pack"](https://sketchfab.com/3d-models/5ff5a51e74324845a4e4905f182dfb2b) by 99.Miles, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: background trees split into separate models, textures resized, compressed.

## Analytics

The game sends a few anonymous events (load, match start/end, rooms, errors) to PostHog Cloud (US, free plan), only from the game site (turbotoofan.online) and the Android app, at most 150 per player per day. Players can turn it off in Settings. Session replay is switched on or off in the PostHog project settings.

## Ads

The website (turbotoofan.online) uses Google AdSense H5 Games Ads, in single player only: an interstitial between matches when Google has one ready (at most about every 3 minutes), and an optional rewarded ad on the results screen that gives a shield and 3 missiles in the next match. Nothing shows until AdSense approves the site. `ads.txt` lists the publisher ID, and [privacy.html](privacy.html) is the privacy policy.

## Website

`index.html` and the other content pages (How to Play, Cars, Tips, Updates, About, Contact, Terms) are plain HTML sharing `site.css`; the home page embeds `play.html` in a click-to-load frame. Images are in `img/`, plus `sitemap.xml` and `robots.txt`.

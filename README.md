# Turbo Toofan Warzone

A 3D car-combat battle royale that runs entirely in the browser. Drive an armed car, fight AI cars that also fight each other, and survive the shrinking zone — the last car standing wins.

**Play:** https://im-njk.github.io/turbo-toofan-warzone/

## Features

- **Battle royale:** 6, 10 or 15 cars (Aasaan / Mushkil / Toofani), shrinking zone, kill feed, minimap, name tags
- **10 maps:** Registan, Barfistan, Hara Jungle, Jwalamukhi, Raat ka Shehar, Samundar Kinara, Mangal Grah, Prachin Khandhar, Kabadkhana, Zehreela Daldal — each with its own sky, terrain, obstacles, props and weather
- **Garage:** body style (Formula racer / Muscle car / Monster truck), body and accent colours, stripes, spoiler, rims, spikes, roof light, neon underglow
- **Physics:** bicycle-model steering (a car at rest cannot turn; turning radius grows with speed), progressive steering, braking before reverse, tyre grip and drifting with skid marks, body roll and pitch, momentum-based collisions
- **Weapons:** fixed forward twin guns (15-round magazine, 3 s reload), homing missiles, nitro ramming, explosive barrels
- **Sound:** a different synthesised engine for each car (high-revving formula scream, burbling V8-style muscle car with exhaust pops, deep monster-truck rumble) that revs with speed and nitro, nearby enemy engines, tyre screech on braking and drifts, punchy gunshots, missile launch whoosh and in-flight rocket hiss, distance-based explosion booms, reload clicks
- **Weapon effects:** glowing tracer rounds, star-shaped muzzle flashes, ejected brass shell casings, missiles with fins, exhaust flame and smoke trail
- **Cameras:** third person and first person
- **Graphics:** Low / High / Ultra (Ultra on desktop: bloom, colour grading, FXAA, reflections), real-time shadows, procedural textures
- **Mobile:** landscape fullscreen, virtual joystick and Fire / Missile / Nitro / Cam buttons

## Controls

| Action | PC | Mobile |
|---|---|---|
| Drive | W A S D / arrow keys | Left-side joystick |
| Fire (hold) | Space / left mouse | Fire button |
| Reload | R | automatic |
| Missile | F / right-click | Missile button |
| Nitro | Shift | Nitro button |
| Camera | V / C | Cam button |
| Pause & settings | P / Esc | II button |

## Tech

Single self-contained `index.html` using [three.js r128](https://threejs.org/) from a CDN. All models, textures and sounds are generated in code — no external assets. Progress (wins, car setup, map, camera, graphics level) is saved in `localStorage`.

Run locally by opening `index.html` in a browser, or serve the folder with any static server.

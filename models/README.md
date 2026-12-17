# 3D car models

Put `.glb` car models in this folder and say in `cars.json` which model belongs to which car type. For a type with no model, the game builds its own built-in car. If there is no `cars.json` at all, every car stays built-in.

## cars.json

Copy `cars.example.json` to `cars.json`:

```json
{
  "sports":  { "url": "models/sports.glb" },
  "muscle":  { "url": "models/muscle.glb", "rotY": 3.14159 },
  "offroad": { "url": "models/offroad.glb", "paint": ["Body_Paint"], "wheel": "^Wheel" }
}
```

| Field | Required? | Meaning |
| --- | --- | --- |
| `url` | Yes | Path to the model file |
| `rotY` | No | Turns the model (radians). Use `3.14159` if the car faces backwards |
| `len` | No | Car length in game units (default: sports 5.2, muscle 4.7, offroad 4.9) |
| `paint` | No | Materials that take the garage colour. Default: those with paint/body/exterior in the name |
| `wheel` | No | Name pattern (regex) for the wheel nodes. Default: wheel/tire/tyre |
| `gunY`, `gunZ` | No | Gun height and front/back position, if the default spot looks wrong |
| `tintMap` | No | Set `false` to drop the paint texture and use a clean colour |

## What makes a good model

- **Format:** `.glb` (glTF binary). Draco compression works.
- **Licence:** CC0, or CC-BY (CC-BY needs the author named in the README and in the game's credits). No real brand's model, name or logo (Ferrari, Ford Mustang, Lamborghini).
- **Separate wheels:** all four wheels are separate nodes with wheel/tire/tyre in their names, so they spin and the front ones steer.
- **Separate paint:** the body paint is its own material, so the garage colour can be applied.
- **Light:** up to 10,000-20,000 triangles per car and textures up to 1024px, or phones will lag. The game logs each model's triangles in the console: `[models] muscle: ... (12866 triangles)`.
- **Size:** all models together under 10-15MB. Compress with [gltf.report](https://gltf.report) or `gltf-transform`.

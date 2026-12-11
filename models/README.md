# 3D car models

Is folder mein `.glb` car models daalo, aur `cars.json` file mein batao ki kaunsa model kis car type ka hai. Jis type ka model nahi hai, uske liye game apni built-in car banata hai. `cars.json` hi na ho to saari cars built-in rehti hain.

## cars.json

`cars.example.json` ko copy karke `cars.json` banao:

```json
{
  "sports":  { "url": "models/sports.glb" },
  "muscle":  { "url": "models/muscle.glb", "rotY": 3.14159 },
  "offroad": { "url": "models/offroad.glb", "paint": ["Body_Paint"], "wheel": "^Wheel" }
}
```

| Field | Zaroori? | Matlab |
| --- | --- | --- |
| `url` | Haan | Model file ka path |
| `rotY` | Nahi | Model ko ghumaana (radian). Car ka aage wala hissa ulta dikhe to `3.14159` |
| `len` | Nahi | Car ki lambai game units mein (default: sports 5.2, muscle 4.7, offroad 4.9) |
| `paint` | Nahi | Kin materials par garage ka rang lagega. Default: jinke naam mein paint/body/exterior ho |
| `wheel` | Nahi | Pahiyon ke node naam ka pattern (regex). Default: wheel/tire/tyre |
| `gunY`, `gunZ` | Nahi | Gun ki oonchai aur aage-peeche jagah, agar default jagah achhi na lage |
| `tintMap` | Nahi | `false` rakho to paint wale hisse ka texture hata kar saaf rang lagega |

## Achha model kaisa ho

- **Format:** `.glb` (glTF binary). Draco compression chalega.
- **License:** CC0, ya CC-BY (CC-BY par README aur game ke credits mein naam dena zaroori hai). Kisi asli brand (Ferrari, Ford Mustang, Lamborghini) ka model, naam ya logo nahi.
- **Pahiye alag:** chaaron pahiye alag node hone chahiye, aur unke naam mein wheel/tire/tyre ho, taaki wo ghoomein aur aage wale mudein.
- **Paint alag:** body ka paint ek alag material ho, taaki garage ka rang lag sake.
- **Halka:** har car 10,000-20,000 triangles tak aur textures 1024px tak, warna mobile par lag aayega. Game console mein har model ke triangles likhta hai: `[models] muscle: ... (12866 triangles)`.
- **Size:** saare models milakar 10-15MB ke andar. [gltf.report](https://gltf.report) ya `gltf-transform` se compress karo.

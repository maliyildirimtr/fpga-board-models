# FPGA board models

3D models of 14 FPGA development boards and 39 Pmod modules, drawn from scratch in Blender with Python. Used in [Logic Lab](https://maliacademy.com/lab/logic/), a browser FPGA simulator where these boards run real designs.

**[Türkçe açıklama aşağıda](#türkçe)**

| <img src="images/de2.webp" width="260" alt="Altera/Terasic DE2"><br>**Altera/Terasic DE2**<br>203 × 153 mm<br>[`de2.glb`](models/de2.glb) | <img src="images/de2115.webp" width="260" alt="Terasic DE2-115"><br>**Terasic DE2-115**<br>203 × 152 mm<br>[`de2115.glb`](models/de2115.glb) | <img src="images/de1soc.webp" width="260" alt="Terasic DE1-SoC"><br>**Terasic DE1-SoC**<br>166 × 130 mm<br>[`de1soc.glb`](models/de1soc.glb) |
|---|---|---|
| <img src="images/de0cv.webp" width="260" alt="Terasic DE0-CV"><br>**Terasic DE0-CV**<br>125 × 95 mm<br>[`de0cv.glb`](models/de0cv.glb) | <img src="images/de10lite.webp" width="260" alt="Terasic DE10-Lite"><br>**Terasic DE10-Lite**<br>97.5 × 80 mm<br>[`de10lite.glb`](models/de10lite.glb) | <img src="images/de10nano.webp" width="260" alt="Terasic DE10-Nano"><br>**Terasic DE10-Nano**<br>107 × 69 mm<br>[`de10nano.glb`](models/de10nano.glb) |
| <img src="images/basys3.webp" width="260" alt="Digilent Basys 3"><br>**Digilent Basys 3**<br>121.9 × 71.1 mm<br>[`basys3.glb`](models/basys3.glb) | <img src="images/nexysa7.webp" width="260" alt="Digilent Nexys A7"><br>**Digilent Nexys A7**<br>121.9 × 109.2 mm<br>[`nexysa7.glb`](models/nexysa7.glb) | <img src="images/genesys2.webp" width="260" alt="Digilent Genesys 2"><br>**Digilent Genesys 2**<br>169.3 × 144.3 mm<br>[`genesys2.glb`](models/genesys2.glb) |
| <img src="images/artya7.webp" width="260" alt="Digilent Arty A7"><br>**Digilent Arty A7**<br>109 × 87 mm<br>[`artya7.glb`](models/artya7.glb) | <img src="images/artyz7.webp" width="260" alt="Digilent Arty Z7"><br>**Digilent Arty Z7**<br>109.2 × 81.4 mm<br>[`artyz7.glb`](models/artyz7.glb) | <img src="images/zyboz7.webp" width="260" alt="Digilent Zybo Z7-20"><br>**Digilent Zybo Z7-20**<br>122 × 84 mm<br>[`zyboz7.glb`](models/zyboz7.glb) |
| <img src="images/pynqz2.webp" width="260" alt="TUL PYNQ-Z2"><br>**TUL PYNQ-Z2**<br>136.1 × 86 mm<br>[`pynqz2.glb`](models/pynqz2.glb) | <img src="images/tangnano9k.webp" width="260" alt="Sipeed Tang Nano 9K"><br>**Sipeed Tang Nano 9K**<br>69.8 × 25.8 mm<br>[`tangnano9k.glb`](models/tangnano9k.glb) |

The 39 Pmod modules (buttons, displays, sensors, converters, motor drivers …) are in [`models/pmods`](models/pmods).

## Using the models

- Real size, in millimetres (scale by 0.001 for metres). Boards are Z up; the Pmod modules are Y up.
- The `.glb` files use meshopt compression. In three.js:

```js
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js';

new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).load('models/de2.glb', (gltf) => scene.add(gltf.scene));
```

- For a program that does not read meshopt, unpack a file first: `npx @gltf-transform/cli copy de2.glb de2-plain.glb`.

## How they are made

`source/` holds the scripts. `kart3b.py` is the parts library (connectors, chips, switches, displays), `yuz.py` draws the board surface, and each board has a `kart.py` with its layout. `hepsi.sh <board>` rebuilds one from nothing (needs Node with Playwright, and Python with `bpy`). Comments are in Turkish.

## Good to know

- Positions were read from the makers' manuals and photos and are right to about ±0.3 mm. For mechanical design use the maker's own drawings.
- Small parts on some undersides are representative.
- Maker logos are left out on purpose. Board and part names belong to their owners and only say what is modelled. These models are not made, sponsored or approved by the board makers.

## Licence

Models and textures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Scripts: MIT. See [`LICENSE`](LICENSE).

Please credit: *"FPGA board model by Mehmet Ali Yıldırım (Mali Academy, maliacademy.com), CC BY 4.0"*

---

## Türkçe

14 FPGA geliştirme kartının ve 39 Pmod modülünün 3B modelleri. Hepsi Blender'da Python koduyla sıfırdan çizildi. Bu kartların gerçek tasarım çalıştırdığı tarayıcı simülatörü: [Logic Lab](https://maliacademy.com/lab/logic/).

- Modeller gerçek ölçüde ve milimetre (metre için 0,001 ile ölçekle). Kartlarda Z yukarı, Pmod modüllerinde Y yukarı.
- `.glb` dosyaları meshopt ile sıkıştırıldı; three.js'te `MeshoptDecoder` gerekir. Başka program için önce aç: `npx @gltf-transform/cli copy de2.glb de2-acik.glb`.
- Konumlar üreticilerin kılavuz ve fotoğraflarından okundu, yaklaşık ±0,3 mm doğru. Mekanik tasarımda üreticinin çizimini kullan.
- Üretici logoları bilerek çizilmedi. Modeller üreticilerin ürünü değildir, onlarca onaylanmamıştır.
- Lisans: modeller CC BY 4.0, kod MIT. Kullanırken kaynak göster: *"FPGA board model by Mehmet Ali Yıldırım (Mali Academy, maliacademy.com), CC BY 4.0"*

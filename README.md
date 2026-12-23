<img width="2512" height="1000" alt="Shortforge" src="https://github.com/user-attachments/assets/cc64d7d2-440c-4335-a515-6bb2fe47b67b" />

> **Deterministic Video Engine.**
> Convierte un guion declarativo (`spec.json`) y una locución (`.mp3`) en un video vertical `1080×1920` a `30 fps` (YouTube Shorts, Instagram Reels, TikTok) con alineación palabra por palabra vía Whisper, escenas SVG/HTML animadas en Chromium, música y efectos de sonido procedurales, y validación geométrica automática.

---

## Índice

1. [Arquitectura y Pipeline (5 etapas)](#arquitectura-y-pipeline-5-etapas)
2. [Estructura del repositorio](#estructura-del-repositorio)
3. [Requisitos e instalación](#requisitos-e-instalación)
4. [Uso por CLI](#uso-por-cli)
5. [Referencia completa de `spec.json`](#referencia-completa-de-specjson)
   - [Campos raíz](#campos-raíz)
   - [`stage` (Escenario y utilería)](#stage-escenario-y-utilería)
   - [`characters` (Personajes SVG)](#characters-personajes-svg)
   - [`tomas[]` (Escenas y estado heredable)](#tomas-escenas-y-estado-heredable)
   - [`cards[]`, `switches[]` y `follow_pill`](#cards-switches-y-follow_pill)
   - [`sfx[]` (Efectos de sonido)](#sfx-efectos-de-sonido)
   - [`cta` (End Card)](#cta-end-card)
6. [Ejemplos incluidos](#ejemplos-incluidos)
7. [Personalización (marca e idioma)](#personalización-marca-e-idioma)

---

## Arquitectura y Pipeline (5 etapas)

Cada ejecución de `build_short.py` procesa el video en 5 pasos determinísticos:

1. **`[1/5] WHISPER` — Transcripción y alineación (`lib/audio_pipeline.py`, `lib/timeline.py`)**
   - Convierte el `.mp3` a WAV mono `16 kHz` y ejecuta `faster-whisper` (`device="cpu"`, `compute_type="int8"`, `language="es"`, `word_timestamps=True`).
   - Cachea el resultado en `<work>/voice_words.json` usando el `SHA-1` del audio y el modelo solicitado (`voice_words.meta.json`).
   - Tokeniza `canonical_script` (normalizando tildes y signos) y lo alinea con los timestamps de Whisper mediante `difflib.SequenceMatcher`. Las palabras no coincidentes se interpolan proporcionalmente por longitud de carácter, garantizando tiempos exactos aun cuando Whisper cometa errores de transcripción.
   - Genera bloques de subtítulos dinámicos (`subtitle_chunks`): agrupa hasta 3 palabras o corta en puntuación (`. , ? !`), pausas `> 0.25s` o palabras largas (`> 14` caracteres).

2. **`[2/5] TIMELINE` — Compilación de escena (`lib/timeline.py`, `lib/scene_builder.py`, `templates/short_base.html`)**
   - Resuelve anclajes temporales de cada toma (`at_sentence`, `match_phrase`, `t_start`), estado heredable (`STICKY`), tarjetas (`cards`), interruptores (`switches`), `follow_pill`, eventos `sfx`, segmentos de música por `mood` y los frames clave de inspección geométrica (`geo`).
   - Ejecuta el validador `[PLAYBOOK]` (`analytics/reports/handoff_video_generator.md`) emitiendo avisos si el gancho inicial supera 12 palabras o menciona marca/promo, si aparece `"Quédate"` en la oración 1, si falta contraste/card/SFX en `tomas[0]`, o si la pieza excede la ventana objetivo (`26s–32s`).
   - Ensambla el SVG del escenario y los personajes e inyecta el JSON compilado en `templates/short_base.html` para generar un único `scene.html` controlado por `window.renderFrame(f)`.

3. **`[3/5] AUDIO` — Mezcla procedural (`lib/audio_pipeline.py`)**
   - Normaliza la voz por RMS (`44.1 kHz` estéreo) con saturación suave (`tanh`) y calcula una envolvente VAD para aplicar *ducking* automático a la música (reduce hasta un 68 % cuando hay habla).
   - Sintetiza desde cero con `numpy` y `scipy` tanto la música de fondo según el `mood` (`clean`, `tense` a 112 BPM, `uplift` a 116 BPM) como los 7 tipos de SFX.
   - Mezcla voz + música + SFX, exporta `final_mix.wav` y `final_mix.m4a` (`AAC 192k`) y reporta métricas QA: duración, pico (`peak`), muestras saturadas (`clip`) y silencio interno máximo (`max_silence`).

4. **`[4/5] GEOMETRY` — Validador visual en Chromium (`lib/validator_render.py`)**
   - Abre `scene.html` en Playwright Chromium (`1080×1920`, esperando `document.fonts.ready`) y evalúa `renderFrame(f, {nocam: true})` en el momento pico de cada toma y en la End Card.
   - Detecta automáticamente tres tipos de error antes de renderizar:
     - `OUT_OF_BOUNDS`: tarjeta o elemento del CTA fuera del margen seguro (`x < 24` o `x > 1056`, o `top < 0`).
     - `TEXT_OVERFLOW`: texto que desborda la caja de una tarjeta (`scrollWidth > clientWidth` o `scrollHeight > clientHeight`).
     - `OVERLAP`: colisión entre tarjetas entre sí, tarjetas contra personajes (`char-main`, `char-advisor`) o tarjetas contra subtítulos (`subtitle-box`).
   - Si encuentra problemas, aborta con código de salida `2` indicando la toma, segundo exacto y elementos afectados (salvo que se pase `--force`).

5. **`[5/5] RENDER & MUX` — Render paralelo, empaquetado y QA (`lib/validator_render.py`)**
   - Renderiza todos los frames (`int(dur * 30) + 3`) en `4` procesos paralelos (`ProcessPoolExecutor`) mediante capturas JPEG (`quality=95`) en Chromium headless.
   - Empaqueta el MP4 final con `ffmpeg` (`libx264`, `-preset medium`, `-crf 18`, `yuv420p`, `-movflags +faststart`, audio `copy`).
   - Verifica el archivo resultante con `ffprobe` y genera una hoja de contacto `6×4` (`<stem>-qa.jpg`, mosaico de 24 frames escalados a `270×480`) para revisión visual rápida.

---

## Estructura del repositorio

```text
shortforge/
├── build_short.py              # CLI principal (single y --batch)
├── requirements.txt            # Dependencias Python
├── .gitignore
├── lib/
│   ├── __init__.py
│   ├── audio_pipeline.py       # Whisper cacheado, síntesis de música/SFX, VAD ducking y mezcla
│   ├── characters.py           # Rig SVG articulado con extremidades, parpadeo, talk_lip y props
│   ├── prefabs.py              # Registro, selector por intent y 11 prefabs de escena SVG
│   ├── props_scenes.py         # Fondos, header, widgets, pared izquierda y mostrador SVG
│   ├── scene_builder.py        # Ensamblaje de SVG + HUD + CTA en templates/short_base.html
│   ├── timeline.py             # Alineación Whisper, subtítulos, tomas, animaciones y cámara
│   └── validator_render.py     # Check geométrico, render paralelo (Playwright), mux y QA sheet
├── templates/
│   └── short_base.html         # Runtime 1080x1920 (prefabs, cámara, rig articulado, subtítulos)
├── specs/                      # 22 specs de ejemplo (incluye demo_anims.json sin audio)
└── web/                        # Landing desplegable (Vite + React + Tailwind v4 + Motion)
```

---

## Requisitos e instalación

### Requisitos del sistema
- **Python 3.10+**
- **`ffmpeg` y `ffprobe`** instalados y disponibles en el `PATH`.
- **Conexión a internet en el render** para cargar las fuentes de Google Fonts (`Space Grotesk`, `JetBrains Mono`, `Montserrat`) definidas en `templates/short_base.html` y para descargar el modelo de `faster-whisper` la primera vez que se ejecuta.

### Instalación

```bash
pip install -r requirements.txt
playwright install chromium
```

---

## Uso por CLI

```bash
# Construir un video individual
python build_short.py --spec specs/minimarket.json --audio ruta/locucion.mp3

# Validar audio, timeline y geometría sin renderizar el MP4
python build_short.py --spec specs/minimarket.json --audio ruta/locucion.mp3 --check-only

# Procesar en lote todos los .json de una carpeta (cada spec debe incluir "audio")
python build_short.py --batch specs

# Probar animaciones sin audio ni Whisper (usa demo_anims.json y exporta MP4 mudo)
python build_short.py --spec specs/demo_anims.json --silent --dur 20 --previews
```

### Flags disponibles

| Flag | Descripción |
| :--- | :--- |
| `--spec <ruta.json>` | Ruta al archivo de especificación del video. |
| `--audio <ruta.mp3>` | Ruta al audio de voz (sobreescribe `spec["audio"]`). |
| `--batch <carpeta>` | Procesa en orden alfabético todos los `*.json` dentro de la carpeta indicada. |
| `--silent` | Omite Whisper y la mezcla de audio; distribuye el guion sobre `--dur` (o `spec["duration"]`) y exporta un MP4 sin pista de audio (`-an`). |
| `--dur <segundos>` | Duración del video en modo `--silent` (default: `spec["duration"]` o `18.0`). |
| `--check-only` | Ejecuta Whisper, compilación, mezcla de audio y check geométrico, sin renderizar frames ni MP4. |
| `--force` | Continúa al render aunque `check_geometry` reporte `OVERLAP`, `OUT_OF_BOUNDS` o `TEXT_OVERFLOW`. |
| `--previews` | Guarda capturas JPEG de cada frame validado por geometría en `<work>/preview/`. |
| `--keep-frames` | Conserva los frames JPEG individuales en `<work>/frames/` tras el muxing. |

### Archivos generados

- **Salida final:** `out/<out_dir>/<filename>` (o `<carpeta_padre>/<out_dir>/<filename>` si el script se ejecuta desde una carpeta llamada `engine/`).
- **Hoja de QA:** `<out_dir>/<filename_sin_ext>-qa.jpg` (grilla `6×4`).
- **Directorio de trabajo:** `<out_dir>/_engine/` con `voice16k.wav`, `voice_words.json`, `voice_words.meta.json`, `scene.html`, `voice_44k.wav`, `final_mix.wav`, `final_mix.m4a` y (opcionalmente) `preview/` y `frames/`.

---

## Referencia completa de `spec.json`

### Campos raíz

| Campo | Tipo | Obligatorio | Descripción |
| :--- | :--- | :--- | :--- |
| `out_dir` | `string` | Sí | Subcarpeta donde se guardan el MP4, el QA y `_engine/`. |
| `filename` | `string` | No | Nombre del MP4 final (default: `"video.mp4"`). |
| `audio` | `string` | Condicional | Ruta al `.mp3` de voz. Obligatorio en `--batch` o si no se pasa `--audio`. |
| `whisper_model` | `string` | No | Modelo de `faster-whisper`: `"small"` (default) o `"medium"`. |
| `canonical_script` | `string[]` | Sí | Lista de oraciones exactamente como fueron locutadas. Sirve de base para subtítulos y anclajes. |
| `stage` | `object` | No | Configuración del escenario (`prefab` base, cabecera y utilería del mostrador). |
| `characters` | `object` | No | Configuración del personaje principal y aparición del asesor. |
| `tomas` | `object[]` | Sí | Secuencia de escenas, tarjetas, expresiones, props y efectos sincronizados al guion. |
| `cta` | `object` | No | Configuración de la End Card final. |

---

### `stage` (Escenario y utilería)

| Campo | Valores / Estructura | Default | Descripción |
| :--- | :--- | :--- | :--- |
| `prefab` | `"counter"` \| `"chaos_desk"` \| `"call_live"` \| `"ui_focus"` \| `"split_screen"` \| `"studio"` \| `"road_stop"` \| `"workshop_crane"` \| `"xmas_story"` \| `"gift_exchange"` \| `"two_stores"` \| `"cash_audit"` \| `"quote_race"` \| `"pet_grooming"` \| `"supplier_bidding"` | `"counter"` | Prefab base (`studio` = cuerpo entero; `road_stop` = camión + policía; `workshop_crane` = mecánico + grúa; `xmas_story` = trineo + duende; `gift_exchange` = cambios post-Navidad + Kardex; `two_stores` = duelo Tienda A vs Tienda B; `cash_audit` = arqueo multipersonaje; `quote_race` = carrera Excel vs PDF; `pet_grooming` = veterinaria/grooming; `supplier_bidding` = subasta de 3 proveedores). |
| `header` | `string` | `""` | Letrero superior izquierdo (si está vacío no se dibuja). |
| `header_bg` | hex color | `"#1e293b"` | Color de fondo del letrero superior. |
| `header_fg` | hex color | `"#cdff2a"` | Color del texto del letrero superior. |
| `right_widget` | `"clock"` \| `"badge"` \| `"timer"` \| `"none"` | `"clock"` | Widget circular en la esquina superior derecha. |
| `left_wall` | `"none"` o `{ "type": "...", "rows": [...] }` | `"none"` | Elemento de pared izquierda: `shelf` (estante de 3 filas), `branches` (3 locales), `files` (3 carpetas/etiquetas), `oven` (horno rotativo) o `none`. |
| `desk_left` | `"pos"` \| `"laptop"` \| `"none"` (o `{ "type": "..." }`) | `"none"` | Dispositivo en el mostrador izquierdo con pantalla actualizable por toma. |
| `desk_right` | `"boxes"` \| `"phone"` \| `"plate"` \| `"none"` (o `{ "type": "boxes", "initial": 1 }`) | `"none"` | Utilería en el mostrador derecho (`initial` define cajas iniciales `0..3`). |

---

### `characters` (Personajes SVG articulados)

Todos los personajes (`main` y `advisor`) incluyen **extremidades articuladas** (brazos con hombro/codo/mano, piernas con cadera/rodilla/zapatilla, sombra en piso), **respiración (`idle_breathe`)**, **parpadeo determinístico (`idle_blink`)**, **balanceo sutil (`micro_sway`)**, **boca hablada sincronizada (`talk_lip`)** y **props en mano** (`phone`, `box`).

- **`full_body`:** activo automáticamente en `counter` (piernas tras mostrador) y `studio` (cuerpo entero visible); desactivado en `call_live` y `split_screen` (ventanas recortadas).
- **`main`**: acepta un `preset` base y sobreescritura por atributo. Si está presente `advisor`, `main` se posiciona en `x=430`; si no, centrado en `x=540`.

| Preset | `body` | `shirt` | `apron` | `hair` | `pants` | `mustache` | `hat` | `bob` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `dueno` *(default)* | `apron` | `#fefefe` | `#0f766e` | `#334155` | `#1e293b` | `true` | `null` | `false` |
| `duena` | `collar` | `#2563eb` | `null` | `#271c16` | `#1e293b` | `false` | `null` | `true` |
| `pollero` | `apron` | `#fefefe` | `#dc2626` | `#334155` | `#1f2937` | `false` | `"chef"` | `false` |
| `cajero` | `collar` | `#1e3a8a` | `null` | `#1c1917` | `#0f172a` | `false` | `null` | `false` |

Atributos personalizables en `characters.main`: `preset`, `body` (`"apron"` \| `"collar"`), `shirt`, `apron`, `hair`, `pants`, `skin`, `mustache` (`bool`), `bob` (`bool`), `hat` (`"chef"` \| `"cap"` \| `"santa"` \| `null`), `hat_color`, `cap` (atajo: establece `hat="cap"` y `hat_color=<valor>`).

- **`advisor`**: incluir `"advisor": {}` (o `{"preset": "asesor_apexcorp"}`) habilita al personaje asesor con tablet en escena; respira, parpadea de forma desfasada y saluda con el brazo al entrar (`advisor_in: true`).

---

### `tomas[]` (Escenas y estado heredable)

#### Anclaje temporal de cada toma
- La **primera toma (`tomas[0]`)** inicia siempre en `t = 0.0`.
- Las siguientes tomas deben definir exactamente uno de:
  - `at_sentence`: índice `0..N-1` en `canonical_script` (opcional: `offset` en segundos, puede ser positivo o negativo).
  - `match_phrase`: frase exacta dentro de `canonical_script`; inicia en su primera palabra.
  - `t_start`: tiempo absoluto en segundos.
- El compilador garantiza al menos `0.3s` entre tomas consecutivas y descarta cualquier toma que empiece después de `cta_start - 0.2s`.

#### Campos de estado heredable (`STICKY`)
Si no se especifican en una toma, **se heredan automáticamente de la toma anterior**:

| Campo | Valores / Estructura | Default inicial | Efecto |
| :--- | :--- | :--- | :--- |
| `mood` | `"clean"` \| `"tense"` \| `"uplift"` | `"clean"` | Controla la pista de música generada (`clean` = silencio musical, `tense` = tensión menor a 112 BPM, `uplift` = alegre mayor a 116 BPM) y velocidad del reloj. |
| `wall` | `"warm"` \| `"cold"` | `"warm"` | Gradiente de fondo cálido o nocturno/frío (también cambia el color activo del subtítulo). |
| `main_face` | `"shock"` \| `"stress"` \| `"happy"` o `[[offset, "face"], ...]` | `"shock"` | Expresión facial de `main` o cambios programados respecto al inicio de la toma. |
| `advisor_in` | `bool` | `false` | Hace entrar al asesor con paneo lateral y `whoosh` automático la primera vez que se activa. |
| `advisor_tab` | `string` | `"APEX BALANCE ✓"` | Texto mostrado en la tablet del asesor. |
| `desk_left` | `["linea1"]` o `["linea1", "linea2"]` | `[]` | Texto en pantalla de `pos` (1 línea) o `laptop` (2 líneas). |
| `desk_right_count` | `0..3` | `initial` (default `1`) | Número de cajas visibles si `desk_right` es `"boxes"`. |
| `cost_tag` | `string` | `""` | Etiqueta roja flotante junto a las cajas (ej. `"+S/ ↑"`). Enviar `""` para ocultarla. |
| `badge` | `{ "ico": "emoji/txt", "lbl": "texto", "tone": "ok|bad|neutral" }` | `null` | Contenido y color de `right_widget: "badge"`. |
| `phone` | `{ "ico": "emoji", "lbl": "texto", "tone": "ok|bad|neutral", "buzz": bool }` | `null` | Pantalla y vibración animada cuando `desk_right` es `"phone"`. |
| `wall_state` | `{ "dim_rows": [0,1,2] }` \| `{ "mode": "one|crash|ok" }` | `{}` | Atenúa filas de `shelf` (`dim_rows`) o cambia el estado de los 3 locales en `branches`. |

#### Campos puntuales por toma (no se heredan)

| Campo | Valores / Estructura | Descripción |
| :--- | :--- | :--- |
| `prefab` | `"counter"` \| `"chaos_desk"` \| `"call_live"` \| `"ui_focus"` \| `"split_screen"` \| `"studio"` \| `"road_stop"` \| `"workshop_crane"` \| `"xmas_story"` \| `"gift_exchange"` \| `"two_stores"` | Cambia el escenario activo de la toma (se hereda a las siguientes si no cambia). |
| `intent` | `"store"` \| `"chaos"` \| `"call"` \| `"ui"` \| `"compare"` \| `"studio"` \| `"road"` \| `"workshop"` \| `"xmas"` \| `"gift"` \| `"two_stores"` *(+ alias)* | Selector automático de prefab cuando no se indica `prefab` explícito (`lib/prefabs.py`). |
| `anim` *(alias `pose`)* | `"auto"` \| `"idle"` \| `"walk_side"` \| `"head_hold"` \| `"shock_jump"` \| `"point_up"` \| `"check_phone"` \| `"carry_box"` \| `"present_open"` \| `"shrug"` o `[[offset, "anim"], ...]` | Animación corporal del personaje principal (`"auto"` elige según `main_face` y `advisor_in`). |
| `talk_demo` | `bool` | Activa `talk_lip` manualmente durante la toma (útil en previews `--silent`). |
| `shot` | `"wide"` \| `"medium"` \| `"closeup_main"` \| `"closeup_advisor"` \| `"closeup_prop"` \| `"dutch_tense"` \| `"hero_ui"` | Encuadre/plano de cámara aplicado únicamente al mundo SVG (`#cam-stage`), manteniendo UI y subtítulos fijos. |
| `cam_move` | `"auto"` \| `"static"` \| `"push_in"` \| `"pull_out"` \| `"whip_pan"` \| `"shake"` \| `"cut"` | Movimiento o transición de cámara durante la toma. |
| `chaos` / `call` / `ui` / `split` / `road` / `workshop` / `xmas` / `gift` / `stores` | objetos de texto | Sobreescriben etiquetas y estado interno de cada prefab (`workshop`: `{mode, tag, pill}`; `xmas`: `{mode: "sleigh\|store\|elf\|solved\|takeoff", d1, d2, elf_msg, ban}`; `gift` y `stores` parametrizan devoluciones/Kardex/sorteo y duelo Tienda A vs Tienda B). |
| `red_pulse` | `bool` | Activa un pulso rojo de alerta sobre el fondo durante la toma. |
| `desk_tone` | `"ok"` \| `"bad"` \| `"neutral"` | Color de texto/pantalla en `desk_left` (por defecto `"bad"` si `mood == "tense"`, si no `"ok"`). |
| `timer` | `{ "delay": 0, "over": 1.5, "to": 3.0 }` | Configura el conteo progresivo de `right_widget: "timer"`. |
| `cam` | `[escala_inicio, escala_fin]` | Zoom suave clásico cuando no se usa `shot`. |
| `follow_pill` | `bool` (+ `follow_at` float) | Inserta una píldora animada `"🔔 + Seguir para más casos"` que cambia a `"✓ Siguiendo · Casos reales"` antes del CTA. |

---

### `cards[]`, `switches[]` y `follow_pill`

Las tarjetas se apilan automáticamente en el tercio superior (entre `top = 268px` y `bottom = 544px`, ancho `910px`, margen lateral `85px`) ajustando altura y tamaño de fuente según la cantidad.

- **Elemento de `cards[]`:**
  ```json
  { "text": "💸 ¿TE ESTÁ DEJANDO SIN PLATA?", "style": "red_alert", "at_word": "plata" }
  ```
  - Timing: usa `"at_word": "<palabra>"` (busca dentro de la oración de la toma, o desde `t0`) o `"delay": <segundos>` desde `t0` (por defecto escalonado `0.25 + 1.4 * idx`).
  - **Estilos disponibles (`style`):**
    `dark_gold`, `red_alert`, `red_dark`, `amber_dark`, `red_solid`, `green_neon`, `green_check`, `neon_solid`, `dark_white`, `ok_solid`, `purple`, `follow_off`.

- **Elemento de `switches[]`:**
  ```json
  { "label": "CAJA", "on_at": 0.8 }
  ```
  - Se dibujan en grilla de 2 columnas arriba de las tarjetas (`y = 268px`, `440×88px`), encendiéndose en `t0 + on_at` con un `pop` automático.

---

### `sfx[]` (Efectos de sonido)

Cada evento tiene `{ "type": "<tipo>", "at": <seg> }` o `{ "type": "<tipo>", "at_word": "<palabra>" }` (más parámetros opcionales según tipo):

| Tipo (`type`) | Parámetros opcionales | Descripción |
| :--- | :--- | :--- |
| `pop` | `pitch` (Hz, default `740`) | Pop corto de aparición. *(Automático al aparecer cada `card`, `switch`, `follow_pill` y botón del CTA)* |
| `thud` | — | Golpe grave descendente de impacto. |
| `whoosh` | — | Barrido de aire estéreo. *(Automático en la entrada del asesor y en la transición a la End Card)* |
| `error_buzz` | — | Doble tono grave disonante de error. |
| `chime_up` | `step` (int `0..3`, default `1`) | Nota brillante ascendente en acorde C mayor (`C5, E5, G5, C6`). |
| `cash_bell` | — | Timbre metálico tipo caja registradora. |
| `phone_buzz` | — | Doble pulso agudo tipo notificación de celular. |

---

### `cta` (End Card)

Cuando se alcanza la palabra de inicio del CTA, ocurre un flash blanco, entra la pantalla final oscura con efecto de tipeo en la barra de comentarios, corazón reactivo y botón pulsante:

| Campo | Default | Descripción |
| :--- | :--- | :--- |
| `start_word` | `"comenta"` | Palabra dentro de la última oración de `canonical_script` que dispara la End Card (si no se encuentra, usa la mitad de la última oración; también acepta `end_card_phrase` en alguna toma). |
| `keyword` | `"BALANCE"` | Palabra clave que se escribe automáticamente letra por letra en el cuadro de comentario. |
| `pill` | `"ASESORES APEXCORP"` | Etiqueta superior morada dentro de la tarjeta CTA. |
| `url` | `"balance.apexcorpsac.com"` | Dominio destacado en fuente monoespaciada. |
| `subtitle` | `""` | Subtítulo descriptivo debajo de la URL. |
| `button` | `"Pedir Asesoría Gratis →"` | Texto del botón principal pulsante. |

---

## Ejemplos incluidos

En `specs/` hay **22 guiones** listos como referencia:
- **Demo del rig (sin audio):** `demo_anims.json` (`studio`).
- **Mostrador clásico (`counter`):** `minimarket.json`, `creditos.json`, `precio.json`, `yape.json`.
- **Negocios y prefabs mixtos (`chaos_desk`, `call_live`, `ui_focus`, `split_screen`):** `asesor.json`, `botica.json`, `gastos.json`, `gym.json`, `pedido.json`, `permisos.json`, `turno.json`, `proveedor.json`, `ranking.json`, `anio_2027.json`.
- **Ruta y taller:** `guia.json` (`road_stop`), `taller.json` (`workshop_crane`).
- **Campañas y duelos:** `navidad.json` (`xmas_story`), `cambio_navidad.json` y `sorteo_navidad.json` (`gift_exchange`), `cuaderno.json` y `diciembre.json` (`two_stores`).

Para probar cualquiera con un audio propio (o en modo silencioso):

```bash
python build_short.py --spec specs/minimarket.json --audio mi_locucion.mp3 --check-only
python build_short.py --spec specs/demo_anims.json --silent --dur 20
```

---

## Personalización (marca e idioma)

- **Marca del CTA y del asesor:** El lockup visual del CTA (`ApexCorp` / `Apex Balance`) está definido en `lib/scene_builder.py` (`build_html`), el nombre en la tablet del asesor en `lib/characters.py` (`advisor_char`), y la detección de tamaño especial para URLs en subtítulos (`apexcorpsac`) en `templates/short_base.html` (`renderSubs`).
- **Idioma de Whisper:** `lib/audio_pipeline.py` (`transcribe`) pasa `language="es"` a `faster-whisper`. Para otro idioma, ajusta ese parámetro o pásalo a `model.transcribe`.

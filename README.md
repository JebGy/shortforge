<img width="2512" height="1000" alt="Shortforge" src="https://github.com/user-attachments/assets/cc64d7d2-440c-4335-a515-6bb2fe47b67b" />

Motor determinístico que convierte un guion en JSON (`spec.json`) + audio de voz (`.mp3`) en videos verticales `1080x1920` (Shorts / Reels / TikTok) con alineación palabra por palabra vía Whisper, escenas SVG/HTML renderizadas con Chromium, música y SFX procedurales y validación geométrica de solapamientos.

## Requisitos e instalación

- Python 3.10+
- `ffmpeg` y `ffprobe` disponibles en el `PATH`

```bash
pip install -r requirements.txt
playwright install chromium
```

## Uso

```bash
python build_short.py --spec specs/<video>.json --audio <audio.mp3> [--check-only] [--force] [--previews] [--keep-frames]
python build_short.py --batch specs        # cada spec trae "audio": "ruta.mp3"
```

Salida: `out/<out_dir>/<filename>` (o `<parent>/<out_dir>/<filename>` si se ejecuta dentro de una carpeta llamada `engine/`) + `<filename sin ext>-qa.jpg` (6x4). Trabajo intermedio en `<out_dir>/_engine/` (cache de Whisper por sha1 del audio).
Si el check geométrico falla el build aborta con la línea exacta (`OVERLAP`, `OUT_OF_BOUNDS`, `TEXT_OVERFLOW`): corregir el spec o usar `--force`.

## Spec (campos)
- `out_dir`, `filename`, `audio`, `whisper_model` (`small` | `medium`)
- `canonical_script`: lista de oraciones (texto hablado; se alinea palabra por palabra, tolera errores de Whisper)
- `stage`: `header`, `header_bg`, `header_fg`, `right_widget` (`clock|badge|timer|none`),
  `left_wall` {`type`: `shelf|branches|files|oven|none`, `rows`}, `desk_left` {`type`: `pos|laptop|none`},
  `desk_right` {`type`: `boxes|phone|plate|none`, `initial`}
- `characters`: `main` {`preset`: `dueno|duena|pollero|cajero`, `shirt`, `apron`, `hair`, `mustache`, `hat` (`chef|cap`), `cap` (color)}, `advisor` {}
- `tomas[]` (anclaje: `at_sentence` [+`offset`] | `match_phrase` | `t_start`). Los campos marcados * se heredan a la toma siguiente:
  `mood`* (`clean|tense|uplift` = música), `wall`* (`warm|cold`), `red_pulse`, `main_face`* (`shock|stress|happy` o `[[offset,"face"],...]`),
  `advisor_in`*, `advisor_tab`*, `desk_left`* (`["l1","l2"]`), `desk_tone` (`ok|bad|neutral`), `desk_right_count`* (0-3 cajas),
  `cost_tag`*, `badge`* `{ico,lbl,tone}`, `phone`* `{ico,lbl,tone,buzz}`, `timer` `{delay,over,to}`, `wall_state`* (`{dim_rows:[1,2]}` | `{mode:"one|crash|ok"}`),
  `cards[]` `{text, style, delay | at_word}`, `switches[]` `{label, on_at}`, `follow_pill`, `sfx[]` `{type, at | at_word, step?, pitch?}`
  estilos de card: dark_gold red_alert red_dark amber_dark red_solid green_neon green_check neon_solid dark_white ok_solid purple
  sfx: pop thud whoosh error_buzz chime_up cash_bell phone_buzz (pop por card, whoosh del asesor y de la End Card son automáticos)
- `cta`: `keyword`, `pill`, `subtitle`, `button`, `start_word` (default `comenta`: inicio de la End Card)

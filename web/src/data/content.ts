export const REPO_URL = 'https://github.com/JebGy/shortforge';

export type MoodId = 'calma' | 'tension' | 'alerta' | 'solucion';

export interface HeroStageFrame {
  id: MoodId;
  label: string;
  image: string;
  alt: string;
  caption: string;
  meta: string;
}

export const HERO_FRAMES: HeroStageFrame[] = [
  {
    id: 'solucion',
    label: 'Duelo',
    image: '/assets/prefab-duel.webp',
    alt: 'Escena two_stores comparando Tienda A y Tienda B con marcador VS',
    caption: 'prefab: "two_stores" con foco dinámico',
    meta: 'diciembre / 1080x1920',
  },
  {
    id: 'calma',
    label: 'Ruta',
    image: '/assets/prefab-road.webp',
    alt: 'Camión de reparto detenido en control vial con policía preguntando por la guía',
    caption: 'prefab: "road_stop" con camión animado',
    meta: 'guia / 1080x1920',
  },
  {
    id: 'alerta',
    label: 'Taller',
    image: '/assets/prefab-crane.webp',
    alt: 'Mecánico con camión grúa en escena de taller y control de costos',
    caption: 'prefab: "workshop_crane" en obra',
    meta: 'taller / 1080x1920',
  },
  {
    id: 'tension',
    label: 'Navidad',
    image: '/assets/prefab-xmas.webp',
    alt: 'Santa en trineo con renos sobrevolando la tienda en escena nocturna',
    caption: 'prefab: "xmas_story" con trineo y renos',
    meta: 'navidad / 1080x1920',
  },
];

export const STACK_LOGOS = [
  { name: 'Python', slug: 'python' },
  { name: 'Chromium', slug: 'googlechrome' },
  { name: 'FFmpeg', slug: 'ffmpeg' },
  { name: 'NumPy', slug: 'numpy' },
  { name: 'SciPy', slug: 'scipy' },
  { name: 'GitHub', slug: 'github' },
];

export interface PipelineStage {
  id: string;
  label: string;
  module: string;
  title: string;
  summary: string;
  log: string;
  image: string;
  imageAlt: string;
  imageCaption: string;
}

export const PIPELINE_STAGES: PipelineStage[] = [
  {
    id: 'transcribe',
    label: 'Transcribir',
    module: 'lib/audio_pipeline.py + lib/timeline.py',
    title: 'Alineación tolerante con Whisper cacheado',
    summary:
      'Convierte la voz a 16 kHz, guarda el resultado por SHA1 del MP3 y alinea palabra por palabra contra canonical_script con SequenceMatcher.',
    log: `[1/5] WHISPER_OK (small, cache) -> 98/104 words matched (interpolated=6)`,
    image: '/assets/qa-yape.webp',
    imageAlt: 'Hoja de contacto QA mostrando subtítulos sincronizados palabra por palabra',
    imageCaption: 'Subtítulos agrupados en bloques de hasta 3 palabras con corte por pausa o puntuación.',
  },
  {
    id: 'compile',
    label: 'Compilar',
    module: 'lib/prefabs.py + lib/timeline.py + lib/scene_builder.py',
    title: '11 prefabs, cámara y rig articulado en HTML',
    summary:
      'Resuelve tomas, selector por intent, planos de cámara, poses del rig con extremidades y genera scene.html gobernado por renderFrame(f).',
    log: `[2/5] TIMELINE_OK (8 tomas, 11 cards, 0 switches, cta@33.10s)`,
    image: '/assets/qa-diciembre.webp',
    imageAlt: 'Hoja QA mostrando múltiples prefabs en el caso diciembre: two_stores, chaos_desk, call_live y studio',
    imageCaption: 'Un mismo guion alterna duelos, escritorio, videollamada y rig de cuerpo entero.',
  },
  {
    id: 'mix',
    label: 'Mezclar',
    module: 'lib/audio_pipeline.py',
    title: 'Música y efectos sintetizados localmente',
    summary:
      'Normaliza la locución por RMS, aplica ducking por VAD (-68% cuando hay habla) y sintetiza acordes por mood más 7 tipos de SFX en NumPy/SciPy.',
    log: `[3/5] AUDIO_OK (dur=36.85s, peak=0.94, clip=0, max_silence=0.45s)`,
    image: '/assets/frame-cold.webp',
    imageAlt: 'Escena en mood tense con acompañamiento musical menor a 112 BPM',
    imageCaption: 'Pistas procedurales clean, tense (112 BPM) y uplift (116 BPM) exportadas a AAC 192k.',
  },
  {
    id: 'validate',
    label: 'Validar',
    module: 'lib/validator_render.py',
    title: 'Check geométrico antes de gastar render',
    summary:
      'Inspecciona en Chromium cada toma clave sin cámara y aborta si detecta OUT_OF_BOUNDS, TEXT_OVERFLOW u OVERLAP contra personajes o subtítulos.',
    log: `[4/5] GEOMETRY_OK (checked=8 frames, issues=0)`,
    image: '/assets/frame-stress.webp',
    imageAlt: 'Frame inspeccionado en Chromium verificando márgenes seguros y ausencia de solapamientos',
    imageCaption: 'Verifica márgenes de 24px a 1056px y colisiones reales con getBoundingClientRect().',
  },
  {
    id: 'render',
    label: 'Renderizar',
    module: 'lib/validator_render.py',
    title: 'Captura paralela, mux y hoja QA 6x4',
    summary:
      'Reparte todos los frames entre 4 procesos con Playwright, empaqueta con ffmpeg (libx264, CRF 18, yuv420p) y genera una grilla QA de 24 frames.',
    log: `[5/5] MP4_OK (1080x1920, 30fps, 1108f, 36.85s, audio=aac/44100Hz)\nQA_SHEET -> out/BalanceMinimarket/balance-minimarket-engine-qa.jpg`,
    image: '/assets/qa-minimarket.webp',
    imageAlt: 'Hoja de contacto QA 6x4 generada automáticamente tras renderizar el MP4',
    imageCaption: 'Mosaico de 24 frames (270x480) exportado junto al MP4 final para revisión inmediata.',
  },
];

export const SPEC_SECTIONS = [
  {
    id: 'stage',
    label: 'stage',
    description: 'Prefab base (11 disponibles), header, widget superior y props del mostrador.',
    code: `"stage": {
  "prefab": "counter",
  "header": "MINIMARKET",
  "header_bg": "#0f766e",
  "header_fg": "#fef08a",
  "right_widget": "clock",
  "left_wall": { "type": "shelf" },
  "desk_left": { "type": "pos" },
  "desk_right": { "type": "boxes", "initial": 1 }
}`,
  },
  {
    id: 'characters',
    label: 'characters',
    description: '4 presets SVG articulados (con gorros chef, cap o santa), talk_lip y asesor.',
    code: `"characters": {
  "main": {
    "preset": "dueno",
    "apron": "#0f766e",
    "hat": "santa",
    "mustache": true
  },
  "advisor": {
    "preset": "asesor_apexcorp"
  }
}`,
  },
  {
    id: 'tomas',
    label: 'tomas[]',
    description: 'Cambia de prefab por toma o intent, plano de cámara, pose corporal y SFX por palabra.',
    code: `{
  "at_sentence": 2,
  "prefab": "road_stop",
  "shot": "medium",
  "cam_move": "push_in",
  "mood": "tense",
  "wall": "cold",
  "main_face": "shock",
  "anim": "check_phone",
  "cards": [
    { "text": "CONTROL EN RUTA: ¿SU GUÍA?", "style": "red_dark", "delay": 0.2 }
  ],
  "sfx": [{ "at_word": "guía", "type": "error_buzz" }]
}`,
  },
  {
    id: 'cta',
    label: 'cta',
    description: 'End Card automática al detectar start_word en la última oración.',
    code: `"cta": {
  "keyword": "MINIMARKET",
  "pill": "ASESORES APEXCORP · MINIMARKET",
  "subtitle": "Precios al día · Alertas de stock · Caja y SUNAT",
  "start_word": "comenta"
}`,
  },
];

export const GALLERY_FRAMES = [
  {
    src: '/assets/prefab-duel.webp',
    alt: 'Duelo comparativo entre Tienda A y Tienda B con marcador VS',
    title: 'Duelo entre tiendas',
    meta: 'prefab: "two_stores"',
  },
  {
    src: '/assets/prefab-road.webp',
    alt: 'Control vial con camión de reparto y policía preguntando por la guía',
    title: 'Control en ruta',
    meta: 'prefab: "road_stop"',
  },
  {
    src: '/assets/prefab-crane.webp',
    alt: 'Mecánico frente a camión grúa en taller',
    title: 'Taller y grúa',
    meta: 'prefab: "workshop_crane"',
  },
  {
    src: '/assets/prefab-xmas.webp',
    alt: 'Santa y renos sobrevolando la tienda en escena nocturna',
    title: 'Trineo navideño',
    meta: 'prefab: "xmas_story"',
  },
  {
    src: '/assets/prefab-gift.webp',
    alt: 'Cambio de regalo post Navidad con cliente y mostrador',
    title: 'Cambios y Kardex',
    meta: 'prefab: "gift_exchange"',
  },
  {
    src: '/assets/rig-walk.webp',
    alt: 'Personaje de cuerpo entero caminando con piernas articuladas',
    title: 'Rig articulado',
    meta: 'anim: "walk_side"',
  },
  {
    src: '/assets/frame-ui.webp',
    alt: 'Escena con switches interactivos y panel UI del punto de venta',
    title: 'Prefab ui_focus',
    meta: 'prefab: "ui_focus"',
  },
];

export const ROADMAP_ITEMS = [
  {
    title: 'Más locaciones y planos de cámara',
    detail:
      'Sumar street_walk (calle con parallax), warehouse_aisle, phone_macro y customer_line junto a movimientos tracking_side y over_shoulder.',
    status: 'Siguiente',
  },
  {
    title: 'Transiciones y ritmo editorial',
    detail:
      'Agregar kinetic_minimal, receipt_zoom, focus_rack y wipe_transition para variar aún más el montaje entre tomas.',
    status: 'Planeado',
  },
  {
    title: 'Escenas 3D con Three.js',
    detail:
      'Exponer escenas WebGL determinísticas sincronizadas a renderFrame(f) para combinar objetos 3D con subtítulos y validación HTML.',
    status: 'Exploración',
  },
];

export const QUICKSTART_COMMANDS = `git clone https://github.com/JebGy/shortforge.git
cd shortforge
pip install -r requirements.txt
playwright install chromium

# Render con voz real
python build_short.py --spec specs/minimarket.json \\
  --audio locucion.mp3 --check-only

# Demo de animaciones sin audio
python build_short.py --spec specs/demo_anims.json \\
  --silent --dur 20 --previews`;

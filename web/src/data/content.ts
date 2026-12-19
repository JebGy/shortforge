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
    label: 'Asesor',
    image: '/assets/rig-present.webp',
    alt: 'Personaje articulado con brazos abiertos y asesor saludando en piso de estudio',
    caption: 'anim: "present_open" + advisor saludando',
    meta: 'studio / 1080x1920',
  },
  {
    id: 'calma',
    label: 'Caminar',
    image: '/assets/rig-walk.webp',
    alt: 'Personaje de cuerpo entero realizando ciclo de caminata lateral con piernas articuladas',
    caption: 'anim: "walk_side" con piernas y sombra',
    meta: 'studio / 1080x1920',
  },
  {
    id: 'alerta',
    label: 'Estrés',
    image: '/assets/rig-head-hold.webp',
    alt: 'Personaje con manos en las sienes, rostro estresado y fondo frío',
    caption: 'anim: "head_hold" y wall: "cold"',
    meta: 'studio / 1080x1920',
  },
  {
    id: 'tension',
    label: 'Celular',
    image: '/assets/rig-phone.webp',
    alt: 'Personaje sosteniendo un smartphone frente al pecho mirando hacia abajo',
    caption: 'anim: "check_phone" con prop en mano',
    meta: 'studio / 1080x1920',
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
    title: '6 prefabs, cámara y rig articulado en HTML',
    summary:
      'Resuelve tomas, selector de prefab por intent, planos de cámara, poses del rig con extremidades y genera scene.html gobernado por renderFrame(f).',
    log: `[2/5] TIMELINE_OK (9 tomas, 9 cards, 0 switches, cta@18.00s)`,
    image: '/assets/qa-rig.webp',
    imageAlt: 'Hoja QA mostrando las 9 animaciones del rig articulado en prefab studio',
    imageCaption: 'Respiración, parpadeo, talk_lip y 9 poses compiladas de forma determinística.',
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
    description: 'Prefab base (6 disponibles), header, widget superior y props del mostrador.',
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
    description: '4 presets SVG articulados con extremidades, parpadeo, talk_lip y asesor.',
    code: `"characters": {
  "main": {
    "preset": "dueno",
    "apron": "#0f766e",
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
    description: 'Prefab por intent, plano de cámara, pose corporal (anim) y SFX por palabra.',
    code: `{
  "at_sentence": 2,
  "prefab": "studio",
  "shot": "medium",
  "cam_move": "push_in",
  "mood": "tense",
  "wall": "cold",
  "main_face": "stress",
  "anim": "head_hold",
  "cards": [
    { "text": "PROVEEDOR SUBIÓ EL PRECIO", "style": "red_dark", "delay": 0.2 }
  ],
  "sfx": [{ "at_word": "precio", "type": "error_buzz" }]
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
    src: '/assets/rig-walk.webp',
    alt: 'Personaje de cuerpo entero caminando con piernas y brazos alternados',
    title: 'Caminata lateral',
    meta: 'anim: "walk_side"',
  },
  {
    src: '/assets/rig-head-hold.webp',
    alt: 'Personaje estresado sosteniéndose la cabeza con fondo frío',
    title: 'Manos a la cabeza',
    meta: 'anim: "head_hold"',
  },
  {
    src: '/assets/rig-phone.webp',
    alt: 'Personaje sosteniendo un celular brillante frente al torso',
    title: 'Revisión de celular',
    meta: 'anim: "check_phone"',
  },
  {
    src: '/assets/rig-present.webp',
    alt: 'Personaje principal con brazos abiertos junto al asesor saludando',
    title: 'Presentación con asesor',
    meta: 'anim: "present_open"',
  },
  {
    src: '/assets/frame-ui.webp',
    alt: 'Escena con switches interactivos y panel UI del punto de venta',
    title: 'Prefab ui_focus',
    meta: 'prefab: "ui_focus"',
  },
  {
    src: '/assets/frame-cta.webp',
    alt: 'Pantalla final CTA con barra de comentario animada y botón',
    title: 'End Card con tipeo',
    meta: 'cta.keyword',
  },
];

export const ROADMAP_ITEMS = [
  {
    title: 'Tanda 2: exteriores y planos nuevos',
    detail:
      'Nuevos prefabs street_walk (calle con parallax), warehouse_aisle, phone_macro, customer_line y two_shot_talk con cámara tracking_side y over_shoulder.',
    status: 'Siguiente',
  },
  {
    title: 'Tanda 3: escenas de detalle y ritmo',
    detail:
      'Prefabs store_front, backoffice_night, receipt_zoom, delivery_route y kinetic_minimal, más transiciones focus_rack y wipe_transition.',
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

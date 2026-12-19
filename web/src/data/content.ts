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
    label: 'Solución',
    image: '/assets/frame-warm.webp',
    alt: 'Escena cálida generada por ShortForge con personaje principal y asesor',
    caption: 'mood: "uplift" y asesor activo en escena',
    meta: 'toma 4 / 1080x1920',
  },
  {
    id: 'tension',
    label: 'Tensión',
    image: '/assets/frame-cold.webp',
    alt: 'Escena fría generada por ShortForge mostrando cambio de expresión a shock',
    caption: 'wall: "cold" con etiqueta cost_tag activa',
    meta: 'toma 2 / 1080x1920',
  },
  {
    id: 'alerta',
    label: 'Alerta',
    image: '/assets/frame-stress.webp',
    alt: 'Escena de alerta con estantería atenuada y rostro estresado',
    caption: 'wall_state dim_rows y pulso rojo de alerta',
    meta: 'toma 3 / 1080x1920',
  },
  {
    id: 'calma',
    label: 'Tarjetas',
    image: '/assets/frame-cards.webp',
    alt: 'Escena final con tres tarjetas apiladas y tres cajas sobre el mostrador',
    caption: 'cards apiladas con auto-layout y desk_right_count: 3',
    meta: 'toma 5 / 1080x1920',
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
    module: 'lib/timeline.py + lib/scene_builder.py',
    title: 'De spec declarativo a un único HTML',
    summary:
      'Resuelve tomas, propiedades heredables entre escenas, tarjetas, switches, segmentos musicales y genera scene.html gobernado por renderFrame(f).',
    log: `[2/5] TIMELINE_OK (7 tomas, 12 cards, 0 switches, cta@32.40s)`,
    image: '/assets/frame-cards.webp',
    imageAlt: 'Toma compilada con tarjetas de estilo neon_solid, green_check y green_neon',
    imageCaption: 'Auto-layout vertical entre 268px y 544px con ajuste de fuente por longitud.',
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
    description: 'Header, widget superior derecho, pared izquierda y props del mostrador.',
    code: `"stage": {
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
    description: '4 presets SVG (dueno, duena, pollero, cajero), overrides y asesor.',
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
    description: 'Ancladas a oraciones o frases exactas con estado heredable y SFX por palabra.',
    code: `{
  "at_sentence": 2,
  "mood": "tense",
  "wall": "cold",
  "main_face": "shock",
  "desk_left": ["PRECIO VIEJO"],
  "cost_tag": "+S/ ↑",
  "cards": [
    { "text": "PROVEEDOR SUBIÓ EL PRECIO", "style": "red_dark", "delay": 0.2 },
    { "text": "SEGUÍA COBRANDO IGUAL", "style": "amber_dark", "at_word": "cobrando" }
  ],
  "sfx": [{ "at_word": "cobrando", "type": "error_buzz" }]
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
    src: '/assets/frame-cold.webp',
    alt: 'Escena en mood tense con fondo frío y personaje sorprendido',
    title: 'Mood frío con cost_tag',
    meta: 'specs/minimarket.json',
  },
  {
    src: '/assets/frame-stress.webp',
    alt: 'Estantería parcialmente atenuada y expresión de estrés',
    title: 'Alerta y stock bajo',
    meta: 'dim_rows: [1, 2]',
  },
  {
    src: '/assets/frame-warm.webp',
    alt: 'Personaje principal y asesor con tablet en fondo cálido',
    title: 'Entrada del asesor',
    meta: 'advisor_in: true',
  },
  {
    src: '/assets/frame-cards.webp',
    alt: 'Tres tarjetas apiladas con colores de confirmación y tres cajas',
    title: 'Cierre de beneficios',
    meta: 'desk_right_count: 3',
  },
  {
    src: '/assets/frame-ui.webp',
    alt: 'Escena con switches interactivos y panel UI del punto de venta',
    title: 'Switches y vista UI',
    meta: 'switches[] + badge',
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
    title: 'Prefabs de escena 2D',
    detail:
      'Separar la composición de mostrador actual para elegir por toma entre comparativas antes y después, tipografía cinética o vistas de producto.',
    status: 'En diseño',
  },
  {
    title: 'Animación viva de personajes',
    detail:
      'Agregar movimiento idle sutil, parpadeo periódico, entradas escalonadas de tarjetas y transiciones con corte o wipe al compás del SFX.',
    status: 'Próximo',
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

python build_short.py \\
  --spec specs/minimarket.json \\
  --audio locucion.mp3 \\
  --check-only`;

import { motion, useReducedMotion } from 'motion/react';
import {
  BoundingBox,
  GridFour,
  SpeakerHigh,
  Stack,
  Waveform,
} from '@phosphor-icons/react';

export function CapabilitiesBento() {
  const reduce = useReducedMotion();

  const itemMotion = (delay: number) => ({
    initial: reduce ? false : { opacity: 0, y: 20 },
    whileInView: { opacity: 1, y: 0 },
    viewport: { once: true, amount: 0.08 },
    transition: { duration: 0.5, delay, ease: [0.16, 1, 0.3, 1] as const },
  });

  return (
    <section
      id="capacidades"
      className="border-b border-border-light bg-canvas-light py-20 md:py-28 dark:border-border-dark dark:bg-canvas-dark"
    >
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl">
          <h2 className="font-display text-3xl font-bold tracking-tight text-ink-light sm:text-4xl dark:text-ink-dark">
            Diseñado para iterar guiones sin romper el diseño
          </h2>
          <p className="mt-4 text-base leading-relaxed text-muted-light dark:text-muted-dark">
            Separar datos declarativos de gráficos vectoriales permite cambiar
            el texto, los tiempos y la atmósfera con seguridad.
          </p>
        </div>

        <div className="mt-12 grid grid-cols-1 gap-5 md:grid-cols-6">
          {/* Cell 1: col-span-4, dark visual card */}
          <motion.article
            {...itemMotion(0)}
            className="flex flex-col justify-between overflow-hidden rounded-2xl border border-border-light bg-[#141619] text-[#f1f3f2] md:col-span-4 dark:border-border-dark"
          >
            <div className="p-7 pb-4">
              <Waveform size={22} className="text-accent" />
              <h3 className="mt-4 font-display text-2xl font-bold tracking-tight">
                Alineación tolerante con Whisper
              </h3>
              <p className="mt-2 max-w-[54ch] text-sm leading-relaxed text-[#a6aeb7]">
                Cachea transcripciones por SHA1 del MP3 y empareja contra
                canonical_script. Si Whisper cambia una palabra, su tiempo se
                interpola en lugar de romper las tarjetas.
              </p>
            </div>
            <div className="mt-2 px-7">
              <div className="overflow-hidden rounded-t-2xl border-x border-t border-[#262b31]">
                <img
                  src="/assets/qa-yape.webp"
                  alt="Hoja de contacto QA del caso Yape mostrando subtítulos alineados"
                  className="h-44 w-full object-cover object-top"
                />
              </div>
            </div>
          </motion.article>

          {/* Cell 2: col-span-2, solid accent tile */}
          <motion.article
            {...itemMotion(0.06)}
            className="flex flex-col justify-between rounded-2xl bg-accent p-7 text-accent-ink md:col-span-2"
          >
            <div>
              <BoundingBox size={22} />
              <h3 className="mt-4 font-display text-2xl font-bold tracking-tight">
                Check geométrico previo
              </h3>
              <p className="mt-3 text-sm leading-relaxed text-[#1e2412]">
                Evalúa cada toma en Chromium antes de renderizar y aborta con la
                línea exacta si encuentra colisiones o desbordes.
              </p>
            </div>
            <div className="mt-8 space-y-2 font-mono text-xs font-medium">
              <p className="rounded-lg bg-[#111315]/10 px-3 py-2">OUT_OF_BOUNDS</p>
              <p className="rounded-lg bg-[#111315]/10 px-3 py-2">TEXT_OVERFLOW</p>
              <p className="rounded-lg bg-[#111315]/10 px-3 py-2">OVERLAP</p>
            </div>
          </motion.article>

          {/* Cell 3: col-span-2, neutral surface */}
          <motion.article
            {...itemMotion(0.1)}
            className="flex flex-col justify-between rounded-2xl border border-border-light bg-surface-light p-7 md:col-span-2 dark:border-border-dark dark:bg-surface-dark"
          >
            <div>
              <SpeakerHigh
                size={22}
                className="text-accent-text-light dark:text-accent"
              />
              <h3 className="mt-4 font-display text-2xl font-bold tracking-tight text-ink-light dark:text-ink-dark">
                Audio procedural con ducking
              </h3>
              <p className="mt-3 text-sm leading-relaxed text-muted-light dark:text-muted-dark">
                Sintetiza música según el mood (clean, tense, uplift) y 7 SFX
                locales. Baja la música automáticamente durante la voz mediante
                envolvente VAD.
              </p>
            </div>
            <div className="mt-8 flex flex-wrap gap-1.5 font-mono text-[11px] text-muted-light dark:text-muted-dark">
              {['pop', 'thud', 'whoosh', 'error_buzz', 'chime_up', 'cash_bell', 'phone_buzz'].map(
                (sfx) => (
                  <span
                    key={sfx}
                    className="rounded-lg border border-border-light bg-subtle-light px-2.5 py-1 dark:border-border-dark dark:bg-subtle-dark"
                  >
                    {sfx}
                  </span>
                ),
              )}
            </div>
          </motion.article>

          {/* Cell 4: col-span-4, visual showcase tile */}
          <motion.article
            {...itemMotion(0.14)}
            className="grid grid-cols-1 items-center gap-6 overflow-hidden rounded-2xl border border-border-light bg-subtle-light p-7 sm:grid-cols-12 md:col-span-4 dark:border-border-dark dark:bg-subtle-dark"
          >
            <div className="sm:col-span-7">
              <Stack
                size={22}
                className="text-accent-text-light dark:text-accent"
              />
              <h3 className="mt-4 font-display text-2xl font-bold tracking-tight text-ink-light dark:text-ink-dark">
                Rig articulado y 11 prefabs de escena
              </h3>
              <p className="mt-3 text-sm leading-relaxed text-muted-light dark:text-muted-dark">
                Extremidades con respiración, parpadeo, talk_lip y 9 poses
                combinadas con 11 prefabs parametrizables (incluidos ruta,
                taller, duelo entre tiendas, devoluciones y escenas navideñas)
                y 22 specs de ejemplo.
              </p>
              <p className="mt-5 font-mono text-xs text-muted-light dark:text-muted-dark">
                counter, chaos_desk, call_live, ui_focus, split_screen, studio,
                road_stop, workshop_crane, xmas_story, gift_exchange, two_stores
              </p>
            </div>
            <div className="sm:col-span-5">
              <div className="mx-auto max-w-[190px] overflow-hidden rounded-2xl border border-border-light bg-[#111315] dark:border-border-dark">
                <img
                  src="/assets/prefab-gift.webp"
                  alt="Render real del prefab gift_exchange con cliente y mostrador de cambios"
                  className="aspect-[9/16] w-full object-cover"
                />
              </div>
            </div>
          </motion.article>

          {/* Cell 5: col-span-6, full-width horizontal split */}
          <motion.article
            {...itemMotion(0.18)}
            className="grid grid-cols-1 items-center gap-8 overflow-hidden rounded-2xl border border-border-light bg-surface-light p-7 lg:grid-cols-12 md:col-span-6 dark:border-border-dark dark:bg-surface-dark"
          >
            <div className="lg:col-span-5">
              <GridFour
                size={22}
                className="text-accent-text-light dark:text-accent"
              />
              <h3 className="mt-4 font-display text-2xl font-bold tracking-tight text-ink-light dark:text-ink-dark">
                Hoja QA 6x4 y modo --silent
              </h3>
              <p className="mt-3 text-sm leading-relaxed text-muted-light dark:text-muted-dark">
                Al terminar el muxing, ffmpeg exporta una grilla 6x4 con 24
                capturas repartidas en todo el video. También puedes previsualizar
                animaciones sin audio ni Whisper con --silent --dur.
              </p>
            </div>
            <div className="lg:col-span-7">
              <div className="overflow-hidden rounded-2xl border border-border-light dark:border-border-dark">
                <img
                  src="/assets/qa-diciembre.webp"
                  alt="Grilla QA 6x4 combinando duelo two_stores, escritorio, videollamada y studio"
                  className="aspect-[16/9] w-full object-cover object-top"
                />
              </div>
            </div>
          </motion.article>
        </div>
      </div>
    </section>
  );
}

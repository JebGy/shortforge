import { motion, useReducedMotion } from 'motion/react';
import { GALLERY_FRAMES } from '../data/content';

export function GallerySection() {
  const reduce = useReducedMotion();

  return (
    <section
      id="galeria"
      className="border-b border-border-light bg-canvas-light py-20 md:py-28 dark:border-border-dark dark:bg-canvas-dark"
    >
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl">
          <h2 className="font-display text-3xl font-bold tracking-tight text-ink-light sm:text-4xl dark:text-ink-dark">
            Capturas reales exportadas por el motor
          </h2>
          <p className="mt-4 text-base leading-relaxed text-muted-light dark:text-muted-dark">
            Cada cuadro sale directamente de scene.html renderizado en Chromium
            a 1080x1920 con fuentes, subtítulos y validación geométrica real.
          </p>
        </div>

        <div className="gallery-strip mt-10 flex snap-x snap-mandatory gap-5 overflow-x-auto pb-4">
          {GALLERY_FRAMES.map((frame, i) => (
            <motion.figure
              key={frame.src}
              initial={reduce ? false : { opacity: 0, y: 16 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, amount: 0.08 }}
              transition={{
                duration: 0.45,
                delay: i * 0.05,
                ease: [0.16, 1, 0.3, 1],
              }}
              className="w-[220px] shrink-0 snap-start sm:w-[240px]"
            >
              <div className="overflow-hidden rounded-2xl border border-border-light bg-[#111315] dark:border-border-dark">
                <img
                  src={frame.src}
                  alt={frame.alt}
                  loading="lazy"
                  className="aspect-[9/16] w-full object-cover"
                />
              </div>
              <figcaption className="mt-3">
                <p className="text-sm font-semibold text-ink-light dark:text-ink-dark">
                  {frame.title}
                </p>
                <p className="mt-0.5 font-mono text-xs text-muted-light dark:text-muted-dark">
                  {frame.meta}
                </p>
              </figcaption>
            </motion.figure>
          ))}
        </div>
      </div>
    </section>
  );
}

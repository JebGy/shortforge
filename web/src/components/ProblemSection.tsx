import { motion, useReducedMotion } from 'motion/react';

export function ProblemSection() {
  const reduce = useReducedMotion();

  return (
    <section className="border-b border-border-light bg-canvas-light py-20 md:py-28 dark:border-border-dark dark:bg-canvas-dark">
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl">
          <h2 className="font-display text-3xl font-bold tracking-tight text-ink-light sm:text-4xl dark:text-ink-dark">
            Sin gastar tokens regenerando cada video
          </h2>
          <p className="mt-4 text-base leading-relaxed text-muted-light dark:text-muted-dark">
            En lugar de pedirle al modelo que vuelva a dibujar escenas y
            sincronizar el audio, ShortForge componentiza personajes y utilería
            en SVG para renderizar localmente desde un spec.
          </p>
        </div>

        <div className="mt-12 grid grid-cols-1 gap-6 md:grid-cols-2">
          <motion.figure
            initial={reduce ? false : { opacity: 0, y: 18 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true, amount: 0.08 }}
            transition={{ duration: 0.5, ease: [0.16, 1, 0.3, 1] }}
            className="flex flex-col"
          >
            <div className="overflow-hidden rounded-2xl border border-border-light bg-[#141619] p-6 dark:border-border-dark">
              <div className="mx-auto max-w-[260px] overflow-hidden rounded-2xl border border-[#262b31]">
                <img
                  src="/assets/frame-cold.webp"
                  alt="Mismo personaje en estado de tensión y fondo frío"
                  className="aspect-[9/16] w-full object-cover"
                />
              </div>
            </div>
            <figcaption className="mt-3 text-sm text-muted-light dark:text-muted-dark">
              Un cambio de estado en JSON altera fondo, rostro, pantalla y
              música al instante.
            </figcaption>
          </motion.figure>

          <motion.figure
            initial={reduce ? false : { opacity: 0, y: 18 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true, amount: 0.08 }}
            transition={{ duration: 0.5, delay: 0.08, ease: [0.16, 1, 0.3, 1] }}
            className="flex flex-col"
          >
            <div className="overflow-hidden rounded-2xl border border-border-light bg-subtle-light p-6 dark:border-border-dark dark:bg-subtle-dark">
              <div className="mx-auto max-w-[260px] overflow-hidden rounded-2xl border border-border-light dark:border-border-dark">
                <img
                  src="/assets/frame-warm.webp"
                  alt="Mismo personaje acompañado del asesor en fondo cálido"
                  className="aspect-[9/16] w-full object-cover"
                />
              </div>
            </div>
            <figcaption className="mt-3 text-sm text-muted-light dark:text-muted-dark">
              Los mismos vectores se reutilizan en lotes completos mediante
              build_short.py --batch.
            </figcaption>
          </motion.figure>
        </div>
      </div>
    </section>
  );
}

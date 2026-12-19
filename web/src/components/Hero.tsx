import { useState } from 'react';
import { AnimatePresence, motion, useReducedMotion } from 'motion/react';
import { ArrowDownRight, GithubLogo } from '@phosphor-icons/react';
import { HERO_FRAMES, REPO_URL, type MoodId } from '../data/content';

export function Hero() {
  const [activeId, setActiveId] = useState<MoodId>('solucion');
  const reduce = useReducedMotion();
  const activeFrame =
    HERO_FRAMES.find((f) => f.id === activeId) ?? HERO_FRAMES[0];
  const sideFrames = HERO_FRAMES.filter((f) => f.id !== activeId).slice(0, 2);

  return (
    <section className="relative overflow-hidden border-b border-border-light bg-canvas-light dark:border-border-dark dark:bg-canvas-dark">
      <div className="mx-auto grid min-h-[calc(100dvh-4rem)] max-w-7xl grid-cols-1 items-center gap-12 px-4 pt-12 pb-16 sm:px-6 md:pt-20 md:pb-20 lg:grid-cols-12 lg:gap-8 lg:px-8">
        <div className="lg:col-span-6">
          <motion.p
            initial={reduce ? false : { opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.45, ease: [0.16, 1, 0.3, 1] }}
            className="mb-5 font-mono text-xs font-medium uppercase tracking-[0.16em] text-accent-text-light dark:text-accent"
          >
            Motor determinístico de video vertical
          </motion.p>

          <motion.h1
            initial={reduce ? false : { opacity: 0, y: 18 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.55, delay: 0.05, ease: [0.16, 1, 0.3, 1] }}
            className="font-display text-4xl font-bold leading-[1.06] tracking-tighter text-ink-light sm:text-5xl lg:text-6xl dark:text-ink-dark"
          >
            Specs en JSON.
            <br />
            Shorts en MP4.
          </motion.h1>

          <motion.p
            initial={reduce ? false : { opacity: 0, y: 16 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.55, delay: 0.12, ease: [0.16, 1, 0.3, 1] }}
            className="mt-6 max-w-[46ch] text-base leading-relaxed text-muted-light sm:text-lg dark:text-muted-dark"
          >
            Convierte un guion y una locución en videos 1080x1920 con Whisper,
            escenas SVG y mezcla de audio local.
          </motion.p>

          <motion.div
            initial={reduce ? false : { opacity: 0, y: 14 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: 0.18, ease: [0.16, 1, 0.3, 1] }}
            className="mt-8 flex flex-wrap items-center gap-3"
          >
            <a
              href={REPO_URL}
              target="_blank"
              rel="noreferrer"
              className="inline-flex items-center gap-2 whitespace-nowrap rounded-lg bg-accent px-5 py-3 text-sm font-semibold text-accent-ink transition-transform transition-colors hover:bg-accent-hover active:scale-[0.98]"
            >
              <GithubLogo size={18} />
              Ver en GitHub
            </a>
            <a
              href="#quickstart"
              className="inline-flex items-center gap-2 whitespace-nowrap rounded-lg border border-border-light bg-surface-light px-5 py-3 text-sm font-semibold text-ink-light transition-colors hover:bg-subtle-light active:scale-[0.98] dark:border-border-dark dark:bg-surface-dark dark:text-ink-dark dark:hover:bg-subtle-dark"
            >
              Probar CLI
              <ArrowDownRight size={17} />
            </a>
          </motion.div>
        </div>

        <div className="lg:col-span-6">
          <div className="flex flex-col items-center lg:items-end">
            <div className="relative flex w-full max-w-[480px] items-start justify-center gap-4 lg:justify-end">
              <div className="hidden w-36 shrink-0 flex-col gap-4 sm:flex">
                {sideFrames.map((frame) => (
                  <button
                    key={frame.id}
                    type="button"
                    onClick={() => setActiveId(frame.id)}
                    aria-label={`Ver escena ${frame.label}`}
                    className="overflow-hidden rounded-2xl border border-border-light bg-surface-light text-left opacity-70 transition-all hover:opacity-100 active:scale-[0.98] dark:border-border-dark dark:bg-surface-dark"
                  >
                    <img
                      src={frame.image}
                      alt={frame.alt}
                      className="aspect-[9/16] w-full object-cover"
                    />
                  </button>
                ))}
              </div>

              <div className="flex w-full max-w-[300px] flex-col">
                <div className="overflow-hidden rounded-[24px] border border-border-light bg-surface-dark shadow-2xl shadow-zinc-900/15 dark:border-border-dark dark:shadow-black/50">
                  <div className="relative aspect-[9/16] w-full">
                    <AnimatePresence mode="wait">
                      <motion.img
                        key={activeFrame.id}
                        src={activeFrame.image}
                        alt={activeFrame.alt}
                        initial={reduce ? false : { opacity: 0, scale: 1.02 }}
                        animate={{ opacity: 1, scale: 1 }}
                        exit={reduce ? undefined : { opacity: 0, scale: 0.98 }}
                        transition={{ duration: 0.28, ease: [0.16, 1, 0.3, 1] }}
                        className="absolute inset-0 h-full w-full object-cover"
                      />
                    </AnimatePresence>
                  </div>
                </div>
                <p className="mt-3 truncate text-center font-mono text-[11px] text-muted-light dark:text-muted-dark">
                  {activeFrame.caption}
                </p>
                <div
                  className="mt-3 flex w-full justify-between gap-1 rounded-lg border border-border-light bg-subtle-light p-1 dark:border-border-dark dark:bg-subtle-dark"
                  role="tablist"
                  aria-label="Selector de estado visual"
                >
                  {HERO_FRAMES.map((frame) => {
                    const isActive = frame.id === activeId;
                    return (
                      <button
                        key={frame.id}
                        type="button"
                        role="tab"
                        aria-selected={isActive}
                        onClick={() => setActiveId(frame.id)}
                        className={`relative flex-1 rounded-lg px-2 py-1.5 text-center text-xs font-medium transition-colors ${
                          isActive
                            ? 'text-accent-ink'
                            : 'text-muted-light hover:text-ink-light dark:text-muted-dark dark:hover:text-ink-dark'
                        }`}
                      >
                        {isActive && (
                          <motion.span
                            layoutId="hero-mood-pill"
                            transition={
                              reduce
                                ? { duration: 0 }
                                : { type: 'spring', stiffness: 360, damping: 32 }
                            }
                            className="absolute inset-0 rounded-lg bg-accent"
                          />
                        )}
                        <span className="relative z-10">{frame.label}</span>
                      </button>
                    );
                  })}
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

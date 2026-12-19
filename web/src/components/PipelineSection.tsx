import { useState } from 'react';
import { AnimatePresence, motion, useReducedMotion } from 'motion/react';
import {
  CheckCircle,
  CodeBlock,
  FilmSlate,
  Waveform,
  Sliders,
} from '@phosphor-icons/react';
import { PIPELINE_STAGES } from '../data/content';

const STAGE_ICONS = [Waveform, CodeBlock, Sliders, CheckCircle, FilmSlate];

export function PipelineSection() {
  const [selected, setSelected] = useState(0);
  const reduce = useReducedMotion();
  const stage = PIPELINE_STAGES[selected];

  return (
    <section
      id="pipeline"
      className="border-b border-border-light bg-surface-light py-20 md:py-28 dark:border-border-dark dark:bg-surface-dark"
    >
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl">
          <h2 className="font-display text-3xl font-bold tracking-tight text-ink-light sm:text-4xl dark:text-ink-dark">
            Cinco etapas locales, cero llamadas a modelos por render
          </h2>
          <p className="mt-4 text-base leading-relaxed text-muted-light dark:text-muted-dark">
            Cada ejecución de build_short.py sigue un flujo reproducible desde
            la locución original hasta el MP4 verificado.
          </p>
        </div>

        <div
          className="mt-10 flex flex-wrap gap-2 border-b border-border-light pb-4 dark:border-border-dark"
          role="tablist"
          aria-label="Etapas del pipeline"
        >
          {PIPELINE_STAGES.map((item, idx) => {
            const Icon = STAGE_ICONS[idx];
            const active = idx === selected;
            return (
              <button
                key={item.id}
                type="button"
                role="tab"
                aria-selected={active}
                onClick={() => setSelected(idx)}
                className={`relative inline-flex items-center gap-2 rounded-lg px-4 py-2.5 text-sm font-medium transition-colors active:scale-[0.98] ${
                  active
                    ? 'text-accent-ink'
                    : 'border border-border-light text-ink-light hover:bg-subtle-light dark:border-border-dark dark:text-ink-dark dark:hover:bg-subtle-dark'
                }`}
              >
                {active && (
                  <motion.span
                    layoutId="pipeline-active-tab"
                    transition={
                      reduce
                        ? { duration: 0 }
                        : { type: 'spring', stiffness: 360, damping: 32 }
                    }
                    className="absolute inset-0 rounded-lg bg-accent"
                  />
                )}
                <Icon size={17} className="relative z-10" />
                <span className="relative z-10">{item.label}</span>
              </button>
            );
          })}
        </div>

        <AnimatePresence mode="wait">
          <motion.div
            key={stage.id}
            initial={reduce ? false : { opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            exit={reduce ? undefined : { opacity: 0, y: -8 }}
            transition={{ duration: 0.25, ease: [0.16, 1, 0.3, 1] }}
            className="mt-10 grid grid-cols-1 items-start gap-8 lg:grid-cols-12"
          >
            <div className="lg:col-span-6">
              <p className="font-mono text-xs text-accent-text-light dark:text-accent">
                {stage.module}
              </p>
              <h3 className="mt-3 font-display text-2xl font-bold tracking-tight text-ink-light dark:text-ink-dark">
                {stage.title}
              </h3>
              <p className="mt-4 max-w-[58ch] text-base leading-relaxed text-muted-light dark:text-muted-dark">
                {stage.summary}
              </p>

              <div className="mt-6 overflow-x-auto rounded-lg border border-border-light bg-canvas-light p-4 dark:border-border-dark dark:bg-canvas-dark">
                <pre className="whitespace-pre-wrap break-words font-mono text-xs leading-relaxed text-ink-light dark:text-accent">
                  <code>{stage.log}</code>
                </pre>
              </div>
            </div>

            <div className="lg:col-span-6">
              <figure>
                <div className="overflow-hidden rounded-2xl border border-border-light bg-subtle-light dark:border-border-dark dark:bg-subtle-dark">
                  <img
                    src={stage.image}
                    alt={stage.imageAlt}
                    className={`w-full object-cover ${
                      stage.image.includes('qa-')
                        ? 'aspect-[4/3] object-top'
                        : 'mx-auto max-h-[420px] object-contain bg-[#111315]'
                    }`}
                  />
                </div>
                <figcaption className="mt-3 text-sm text-muted-light dark:text-muted-dark">
                  {stage.imageCaption}
                </figcaption>
              </figure>
            </div>
          </motion.div>
        </AnimatePresence>
      </div>
    </section>
  );
}

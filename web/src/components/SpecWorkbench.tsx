import { useState } from 'react';
import { motion, useReducedMotion } from 'motion/react';
import { Check, Copy, TerminalWindow } from '@phosphor-icons/react';
import { QUICKSTART_COMMANDS, SPEC_SECTIONS } from '../data/content';

export function SpecWorkbench() {
  const [sectionIdx, setSectionIdx] = useState(2);
  const [copied, setCopied] = useState(false);
  const reduce = useReducedMotion();
  const active = SPEC_SECTIONS[sectionIdx];

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(QUICKSTART_COMMANDS);
      setCopied(true);
      window.setTimeout(() => setCopied(false), 2000);
    } catch {
      setCopied(false);
    }
  };

  return (
    <section
      id="quickstart"
      className="border-b border-border-light bg-surface-light py-20 md:py-28 dark:border-border-dark dark:bg-surface-dark"
    >
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl">
          <h2 className="font-display text-3xl font-bold tracking-tight text-ink-light sm:text-4xl dark:text-ink-dark">
            Un archivo JSON describe toda la toma
          </h2>
          <p className="mt-4 text-base leading-relaxed text-muted-light dark:text-muted-dark">
            Fragmento real de specs/minimarket.json junto a los comandos para
            levantar ShortForge en local.
          </p>
        </div>

        <div className="mt-12 grid grid-cols-1 gap-6 lg:grid-cols-12">
          <div className="flex flex-col overflow-hidden rounded-2xl border border-border-light bg-canvas-light lg:col-span-7 dark:border-border-dark dark:bg-canvas-dark">
            <div className="flex flex-wrap items-center gap-1.5 border-b border-border-light p-3 dark:border-border-dark">
              {SPEC_SECTIONS.map((sec, idx) => {
                const isActive = idx === sectionIdx;
                return (
                  <button
                    key={sec.id}
                    type="button"
                    onClick={() => setSectionIdx(idx)}
                    className={`rounded-lg px-3 py-1.5 font-mono text-xs font-medium transition-colors active:scale-[0.98] ${
                      isActive
                        ? 'bg-accent text-accent-ink'
                        : 'text-muted-light hover:bg-subtle-light hover:text-ink-light dark:text-muted-dark dark:hover:bg-subtle-dark dark:hover:text-ink-dark'
                    }`}
                  >
                    {sec.label}
                  </button>
                );
              })}
            </div>

            <div className="border-b border-border-light px-5 py-3 text-sm text-muted-light dark:border-border-dark dark:text-muted-dark">
              {active.description}
            </div>

            <motion.pre
              key={active.id}
              initial={reduce ? false : { opacity: 0.4 }}
              animate={{ opacity: 1 }}
              transition={{ duration: 0.2 }}
              className="flex-1 overflow-x-auto p-5 font-mono text-xs leading-6 text-ink-light sm:text-[13px] dark:text-[#d9e0d6]"
            >
              <code>{active.code}</code>
            </motion.pre>
          </div>

          <div className="flex flex-col justify-between overflow-hidden rounded-2xl border border-border-light bg-[#141619] text-[#f1f3f2] lg:col-span-5 dark:border-border-dark">
            <div>
              <div className="flex items-center justify-between border-b border-[#262b31] px-5 py-3.5">
                <div className="flex items-center gap-2 font-mono text-xs text-[#9ca4ad]">
                  <TerminalWindow size={16} />
                  <span>Inicio rápido local</span>
                </div>
                <button
                  type="button"
                  onClick={handleCopy}
                  className="inline-flex items-center gap-1.5 rounded-lg border border-[#2f363d] px-2.5 py-1 text-xs font-medium text-[#f1f3f2] transition-colors hover:border-accent hover:text-accent active:scale-[0.96]"
                >
                  {copied ? (
                    <>
                      <Check size={14} />
                      Copiado
                    </>
                  ) : (
                    <>
                      <Copy size={14} />
                      Copiar
                    </>
                  )}
                </button>
              </div>
              <pre className="overflow-x-auto p-5 font-mono text-xs leading-7 text-accent sm:text-[13px]">
                <code>{QUICKSTART_COMMANDS}</code>
              </pre>
            </div>

            <div className="border-t border-[#262b31] px-5 py-4 text-xs leading-relaxed text-[#9ca4ad]">
              Requiere Python 3.10+, ffmpeg y ffprobe en el PATH. Usa{' '}
              <code className="text-[#f1f3f2]">--batch specs</code> para
              procesar varios guiones en secuencia.
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

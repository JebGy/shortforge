import { GithubLogo } from '@phosphor-icons/react';
import { LogoMark } from './LogoMark';
import { REPO_URL, ROADMAP_ITEMS } from '../data/content';

export function RoadmapFooter() {
  return (
    <>
      <section
        id="roadmap"
        className="border-b border-border-light bg-surface-light py-20 md:py-28 dark:border-border-dark dark:bg-surface-dark"
      >
        <div className="mx-auto grid max-w-7xl grid-cols-1 gap-10 px-4 sm:px-6 lg:grid-cols-12 lg:px-8">
          <div className="lg:col-span-5">
            <h2 className="font-display text-3xl font-bold tracking-tight text-ink-light sm:text-4xl dark:text-ink-dark">
              Próximos pasos del repositorio
            </h2>
            <p className="mt-4 max-w-[42ch] text-base leading-relaxed text-muted-light dark:text-muted-dark">
              ShortForge está abierto a pull requests para ampliar escenas,
              movimiento y nuevos motores de renderizado.
            </p>
          </div>

          <div className="lg:col-span-7">
            <div className="space-y-8">
              {ROADMAP_ITEMS.map((item, idx) => (
                <div
                  key={item.title}
                  className={
                    idx < ROADMAP_ITEMS.length - 1
                      ? 'border-b border-border-light pb-8 dark:border-border-dark'
                      : ''
                  }
                >
                  <div className="flex flex-wrap items-baseline justify-between gap-2">
                    <h3 className="font-display text-xl font-bold text-ink-light dark:text-ink-dark">
                      {item.title}
                    </h3>
                    <span className="font-mono text-xs text-accent-text-light dark:text-accent">
                      {item.status}
                    </span>
                  </div>
                  <p className="mt-2 max-w-[60ch] text-sm leading-relaxed text-muted-light dark:text-muted-dark">
                    {item.detail}
                  </p>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>

      <section className="bg-canvas-light py-20 md:py-24 dark:bg-canvas-dark">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="flex flex-col items-start justify-between gap-8 rounded-2xl border border-border-light bg-surface-light p-8 sm:p-12 md:flex-row md:items-center dark:border-border-dark dark:bg-surface-dark">
            <div className="max-w-xl">
              <h2 className="font-display text-3xl font-bold tracking-tight text-ink-light sm:text-4xl dark:text-ink-dark">
                Listo para tu primer render local.
              </h2>
              <p className="mt-3 text-base text-muted-light dark:text-muted-dark">
                Clona el repositorio, pasa tu locución y adapta los specs a tu
                propia marca o flujo.
              </p>
            </div>
            <a
              href={REPO_URL}
              target="_blank"
              rel="noreferrer"
              className="inline-flex shrink-0 items-center gap-2 whitespace-nowrap rounded-lg bg-accent px-6 py-3.5 text-sm font-semibold text-accent-ink transition-transform transition-colors hover:bg-accent-hover active:scale-[0.98]"
            >
              <GithubLogo size={18} />
              Ver en GitHub
            </a>
          </div>
        </div>
      </section>

      <footer className="border-t border-border-light bg-canvas-light py-10 dark:border-border-dark dark:bg-canvas-dark">
        <div className="mx-auto flex max-w-7xl flex-col items-start justify-between gap-4 px-4 sm:flex-row sm:items-center sm:px-6 lg:px-8">
          <div className="flex items-center gap-2.5 text-ink-light dark:text-ink-dark">
            <LogoMark className="h-5 w-5" />
            <span className="font-display text-sm font-bold">ShortForge</span>
          </div>
          <div className="flex flex-wrap items-center gap-6 text-xs text-muted-light dark:text-muted-dark">
            <a href="#pipeline" className="hover:text-ink-light dark:hover:text-ink-dark">
              Pipeline
            </a>
            <a href="#capacidades" className="hover:text-ink-light dark:hover:text-ink-dark">
              Capacidades
            </a>
            <a href="#quickstart" className="hover:text-ink-light dark:hover:text-ink-dark">
              Spec y CLI
            </a>
            <a
              href={REPO_URL}
              target="_blank"
              rel="noreferrer"
              className="hover:text-ink-light dark:hover:text-ink-dark"
            >
              Código abierto en GitHub
            </a>
          </div>
        </div>
      </footer>
    </>
  );
}

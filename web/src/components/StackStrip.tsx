import { STACK_LOGOS } from '../data/content';

export function StackStrip() {
  return (
    <section
      aria-label="Tecnologías base"
      className="border-b border-border-light bg-canvas-light py-10 dark:border-border-dark dark:bg-canvas-dark"
    >
      <div className="mx-auto flex max-w-7xl flex-col items-start justify-between gap-6 px-4 sm:px-6 md:flex-row md:items-center lg:px-8">
        <p className="text-sm font-medium text-muted-light dark:text-muted-dark">
          Construido sobre herramientas locales
        </p>
        <div className="flex flex-wrap items-center gap-8 sm:gap-10">
          {STACK_LOGOS.map((logo) => (
            <img
              key={logo.slug}
              src={`https://cdn.simpleicons.org/${logo.slug}/111315`}
              alt={logo.name}
              title={logo.name}
              loading="lazy"
              className="h-6 w-6 opacity-65 transition-opacity hover:opacity-100 dark:invert"
            />
          ))}
        </div>
      </div>
    </section>
  );
}

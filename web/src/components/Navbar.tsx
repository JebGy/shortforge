import { useState, useEffect } from 'react';
import { GithubLogo, List, Moon, Sun, X } from '@phosphor-icons/react';
import { LogoMark } from './LogoMark';
import { REPO_URL } from '../data/content';

const NAV_LINKS = [
  { href: '#pipeline', label: 'Pipeline' },
  { href: '#capacidades', label: 'Capacidades' },
  { href: '#quickstart', label: 'Spec y CLI' },
  { href: '#galeria', label: 'Galería' },
  { href: '#roadmap', label: 'Roadmap' },
];

export function Navbar() {
  const [dark, setDark] = useState(false);
  const [open, setOpen] = useState(false);

  useEffect(() => {
    setDark(document.documentElement.classList.contains('dark'));
  }, []);

  const toggleTheme = () => {
    const next = !dark;
    setDark(next);
    document.documentElement.classList.toggle('dark', next);
    try {
      localStorage.setItem('shortforge-theme', next ? 'dark' : 'light');
    } catch {
      // ignore storage errors
    }
  };

  return (
    <header className="sticky top-0 z-40 h-16 border-b border-border-light nav-glass dark:border-border-dark">
      <div className="mx-auto flex h-full max-w-7xl items-center justify-between px-4 sm:px-6 lg:px-8">
        <a
          href="#"
          className="flex items-center gap-2.5 whitespace-nowrap text-ink-light dark:text-ink-dark"
          aria-label="ShortForge inicio"
        >
          <LogoMark className="h-7 w-7" />
          <span className="font-display text-lg font-bold tracking-tight">
            ShortForge
          </span>
        </a>

        <nav className="hidden items-center gap-7 md:flex" aria-label="Principal">
          {NAV_LINKS.map((link) => (
            <a
              key={link.href}
              href={link.href}
              className="whitespace-nowrap text-sm font-medium text-muted-light transition-colors hover:text-ink-light dark:text-muted-dark dark:hover:text-ink-dark"
            >
              {link.label}
            </a>
          ))}
        </nav>

        <div className="flex items-center gap-2.5">
          <button
            type="button"
            onClick={toggleTheme}
            aria-label={dark ? 'Cambiar a modo claro' : 'Cambiar a modo oscuro'}
            className="inline-flex h-9 w-9 items-center justify-center rounded-lg border border-border-light text-ink-light transition-colors hover:bg-subtle-light active:scale-[0.96] dark:border-border-dark dark:text-ink-dark dark:hover:bg-subtle-dark"
          >
            {dark ? <Sun size={18} /> : <Moon size={18} />}
          </button>

          <a
            href={REPO_URL}
            target="_blank"
            rel="noreferrer"
            className="hidden items-center gap-2 whitespace-nowrap rounded-lg bg-accent px-4 py-2 text-sm font-semibold text-accent-ink transition-transform transition-colors hover:bg-accent-hover active:scale-[0.98] sm:inline-flex"
          >
            <GithubLogo size={17} />
            Ver en GitHub
          </a>

          <button
            type="button"
            onClick={() => setOpen((v) => !v)}
            aria-label={open ? 'Cerrar menú' : 'Abrir menú'}
            aria-expanded={open}
            className="inline-flex h-9 w-9 items-center justify-center rounded-lg border border-border-light text-ink-light md:hidden dark:border-border-dark dark:text-ink-dark"
          >
            {open ? <X size={18} /> : <List size={18} />}
          </button>
        </div>
      </div>

      {open && (
        <div className="border-b border-border-light bg-canvas-light px-4 py-4 md:hidden dark:border-border-dark dark:bg-canvas-dark">
          <div className="flex flex-col gap-3">
            {NAV_LINKS.map((link) => (
              <a
                key={link.href}
                href={link.href}
                onClick={() => setOpen(false)}
                className="py-1 text-base font-medium text-ink-light dark:text-ink-dark"
              >
                {link.label}
              </a>
            ))}
            <a
              href={REPO_URL}
              target="_blank"
              rel="noreferrer"
              onClick={() => setOpen(false)}
              className="mt-2 inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-lg bg-accent px-4 py-2.5 text-sm font-semibold text-accent-ink"
            >
              <GithubLogo size={17} />
              Ver en GitHub
            </a>
          </div>
        </div>
      )}
    </header>
  );
}

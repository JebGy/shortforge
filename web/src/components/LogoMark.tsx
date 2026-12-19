export function LogoMark({ className = 'h-7 w-7' }: { className?: string }) {
  return (
    <svg
      viewBox="0 0 100 100"
      className={className}
      fill="currentColor"
      aria-hidden="true"
    >
      <polygon points="50,4 92,27 92,50 50,27 50,50 8,27" />
      <polygon points="50,96 8,73 8,50 50,73 50,50 92,73" />
    </svg>
  );
}

// Small hand-drawn-style SVG accents used sparingly across the notes
// cards — decorative only, never used to convey mathematical content
// (all real maths goes through MathRenderer/KaTeX).
export function StarDoodle({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 24 24" className={className} fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <path d="M12 2 L14.2 9 L21 9.5 L15.5 14 L17.5 21 L12 17 L6.5 21 L8.5 14 L3 9.5 L9.8 9 Z" />
    </svg>
  );
}

export function SparkDoodle({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 24 24" className={className} fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round">
      <path d="M12 3 L12 9" />
      <path d="M12 15 L12 21" />
      <path d="M3 12 L9 12" />
      <path d="M15 12 L21 12" />
      <path d="M5.5 5.5 L8.5 8.5" />
      <path d="M15.5 15.5 L18.5 18.5" />
      <path d="M18.5 5.5 L15.5 8.5" />
      <path d="M8.5 15.5 L5.5 18.5" />
    </svg>
  );
}

export function ArrowDoodle({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 40 24" className={className} fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
      <path d="M2 14 C 12 4, 24 20, 36 8" />
      <path d="M28 6 L37 8 L33 16" />
    </svg>
  );
}

export function WarningDoodle({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 24 24" className={className} fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
      <path d="M12 3 L22 20 L2 20 Z" />
      <path d="M12 9 L12 14" />
      <circle cx="12" cy="17" r="0.6" fill="currentColor" />
    </svg>
  );
}

export function BulbDoodle({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 24 24" className={className} fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <path d="M9 18 L15 18" />
      <path d="M10 21 L14 21" />
      <path d="M12 3 C7.5 3 5 6 5 9.5 C5 12.2 6.6 13.6 8 15 C8.6 15.6 9 16.4 9 17.2 L9 18 L15 18 L15 17.2 C15 16.4 15.4 15.6 16 15 C17.4 13.6 19 12.2 19 9.5 C19 6 16.5 3 12 3 Z" />
    </svg>
  );
}

export function BrainSparkDoodle({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 24 24" className={className} fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <path d="M9 4 C6 4 5 6.5 5.5 8.5 C4 9.3 3.5 11.5 5 13 C4.6 15 6 17 8 17 L8 20 L16 20 L16 17 C18.5 16.7 19.7 14 18.3 12 C19.3 10 18 7.8 16 7.5 C16 5 13.8 3.5 12 4 C11.3 3.5 10 3.7 9 4 Z" />
      <path d="M12 7 L12 17" />
    </svg>
  );
}

export function PencilDoodle({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 24 24" className={className} fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <path d="M4 20 L4.8 16.5 L15 6.3 L17.7 9 L7.5 19.2 Z" />
      <path d="M15 6.3 L17 4.3 C17.6 3.7 18.6 3.7 19.2 4.3 L19.7 4.8 C20.3 5.4 20.3 6.4 19.7 7 L17.7 9" />
      <path d="M4.8 16.5 L7.5 19.2" />
    </svg>
  );
}

export default function SectionHeading({
  icon,
  children,
  className = "",
}: {
  icon?: React.ReactNode;
  children: React.ReactNode;
  className?: string;
}) {
  return (
    <h2
      className={`notes-heading flex items-center gap-2 text-2xl text-notes-ink sm:text-3xl print:break-after-avoid print:text-xl ${className}`}
    >
      {icon && <span className="h-6 w-6 shrink-0 text-notes-magenta sm:h-7 sm:w-7">{icon}</span>}
      <span className="marker-underline">{children}</span>
    </h2>
  );
}

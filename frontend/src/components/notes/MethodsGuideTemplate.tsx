import MathRenderer from "@/components/MathRenderer";
import type { MethodsGuideContent } from "@/lib/notesTypes";
import { ArrowDoodle, SparkDoodle, StarDoodle } from "./Doodle";
import CurriculumBadgeRow from "./CurriculumBadgeRow";
import MemoryTrickCard from "./MemoryTrickCard";
import MethodCard from "./MethodCard";
import PracticeQuestionCard from "./PracticeQuestionCard";
import PrintedAnswers from "./PrintedAnswers";
import PrintFit from "./PrintFit";
import SectionHeading from "./SectionHeading";
import SectionRibbon from "./SectionRibbon";
import StickyNote from "./StickyNote";

// Renders a "toolkit" page comparing several methods side by side (see
// backend MethodsGuideContent) — a different shape from NotesPageTemplate
// (which renders one topic's fixed 15 sections), but built from the same
// visual system (StickyNote, MathRenderer, doodles) so it still feels like
// part of the same notes product.
export default function MethodsGuideTemplate({ content }: { content: MethodsGuideContent }) {
  return (
    <div className="notes-page min-h-screen">
      <div className="mx-auto flex max-w-3xl flex-col gap-8 px-4 py-10 print:max-w-none print:gap-4 print:px-0 print:py-0">
        <header className="flex flex-col gap-3 print:break-inside-avoid">
          <SectionRibbon title={content.topic_title} />
          <PrintFit />
          <div className="flex items-center gap-2 text-notes-magenta">
            <StarDoodle className="h-6 w-6" />
            <span className="text-xs font-bold uppercase tracking-widest">Study notes by Newton</span>
          </div>
          <h1 className="notes-heading text-4xl text-notes-ink sm:text-5xl print:text-3xl">{content.topic_title}</h1>
          <CurriculumBadgeRow
            curriculum={content.curriculum}
            level={content.level}
            applicableCurricula={content.applicable_curricula}
            difficulty={content.difficulty}
            verified={content.verified}
          />
        </header>

        <StickyNote color="pink" tilt="right">
          <SectionHeading icon={<SparkDoodle className="h-6 w-6" />} className="mb-2 text-white">
            <span className="text-white">Why this matters</span>
          </SectionHeading>
          <p className="text-sm leading-relaxed text-white/95">
            <MathRenderer text={content.why_it_matters} />
          </p>
        </StickyNote>

        <section>
          <SectionHeading icon={<ArrowDoodle className="h-6 w-8" />}>Which method do I use?</SectionHeading>
          <ol className="mt-3 flex flex-col gap-2">
            {content.decision_guide.map((step, i) => (
              <li
                key={i}
                className="avoid-break flex items-start gap-3 rounded-lg border-2 border-notes-blue/20 bg-white p-3 text-sm"
              >
                <span className="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-notes-blue text-xs font-bold text-white">
                  {i + 1}
                </span>
                <span className="text-notes-ink">
                  <MathRenderer text={step} />
                </span>
              </li>
            ))}
          </ol>
        </section>

        <section>
          <SectionHeading>The methods</SectionHeading>
          <div className="mt-3 flex flex-col gap-6">
            {content.methods.map((method) => (
              <MethodCard key={method.name} method={method} />
            ))}
          </div>
        </section>

        <MemoryTrickCard trick={content.memory_trick} />

        <section>
          <SectionHeading>Your turn</SectionHeading>
          <div className="mt-3 grid grid-cols-1 gap-6 sm:grid-cols-2 print:grid-cols-1 print:gap-4">
            <PracticeQuestionCard question={content.quick_practice} label="Quick practice" color="blue" />
            <PracticeQuestionCard question={content.challenge_question} label="Challenge" color="pink" />
          </div>
        </section>

        <PrintedAnswers
          items={[
            { label: "Quick practice", question: content.quick_practice },
            { label: "Challenge", question: content.challenge_question },
          ]}
        />

        {content.verification_notes.length > 0 && (
          <p className="print-hide text-center text-xs text-slate-400">
            {content.verification_notes.join(" ")}
          </p>
        )}
      </div>
    </div>
  );
}

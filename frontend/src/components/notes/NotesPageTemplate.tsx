import MathRenderer from "@/components/MathRenderer";
import type { NoteContent } from "@/lib/notesTypes";
import { ArrowDoodle, SparkDoodle, StarDoodle } from "./Doodle";
import AreaModelGrid from "./AreaModelGrid";
import BinomialDiagram from "./BinomialDiagram";
import CommonMistakeBanner from "./CommonMistakeBanner";
import CompactNotesTemplate from "./CompactNotesTemplate";
import CurriculumBadgeRow from "./CurriculumBadgeRow";
import ExamTipCard from "./ExamTipCard";
import FormulaCard from "./FormulaCard";
import MemoryTrickCard from "./MemoryTrickCard";
import NoteDiagramView from "./NoteDiagramView";
import PracticeQuestionCard from "./PracticeQuestionCard";
import PrintedAnswers from "./PrintedAnswers";
import PrintFit from "./PrintFit";
import QuadraticGraph from "./QuadraticGraph";
import SectionHeading from "./SectionHeading";
import SectionRibbon from "./SectionRibbon";
import StickyNote from "./StickyNote";
import WorkedExampleCard from "./WorkedExampleCard";

// The reusable template every notes topic renders through — a topic only
// ever needs to supply a NoteContent object (live-generated or, for now,
// the one static verified sample); the visual system here stays identical
// topic to topic so future topics slot in without new layout work.
// A page with Newton's accurate diagrams shows those instead of the older
// single-quadratic `graph`, so the same curve isn't drawn twice.
export default function NotesPageTemplate({ content }: { content: NoteContent }) {
  if (content.compact) return <CompactNotesTemplate content={content} />;
  const hasFunctionDiagram = (content.diagrams ?? []).some((d) => d.kind === "function_graph");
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
          <SectionHeading icon={<ArrowDoodle className="h-6 w-8" />}>Key ideas</SectionHeading>
          <ul className="mt-3 grid grid-cols-1 gap-3 sm:grid-cols-2 print:grid-cols-1">
            {content.key_ideas.map((idea, i) => (
              <li key={i} className="avoid-break rounded-lg border-2 border-notes-blue/20 bg-white p-3 text-sm">
                <MathRenderer text={idea} />
              </li>
            ))}
          </ul>
        </section>

        <section>
          <SectionHeading>Essential formulas</SectionHeading>
          <div className="mt-3">
            <FormulaCard formulas={content.formulas} />
          </div>
        </section>

        <section>
          <SectionHeading>Picture it</SectionHeading>
          <StickyNote color="paper" breakable className="mt-3 border-2 border-dashed border-notes-lime">
            {content.diagrams && content.diagrams.length > 0 && (
              <div className="mb-4 flex flex-col gap-4">
                {content.diagrams.map((diagram, i) => (
                  <NoteDiagramView key={i} diagram={diagram} />
                ))}
              </div>
            )}
            <p className="text-sm leading-relaxed text-notes-ink">
              <MathRenderer text={content.visual_explanation} />
            </p>
            {content.graph && !hasFunctionDiagram && (
              <div className="avoid-break mt-4 rounded-lg bg-white p-2">
                <QuadraticGraph spec={content.graph} />
              </div>
            )}
            {content.area_model_grid && (
              <div className="avoid-break mt-4 rounded-lg bg-white p-4">
                <AreaModelGrid spec={content.area_model_grid} />
              </div>
            )}
            {content.binomial_diagram && (
              <div className="mt-4">
                <BinomialDiagram spec={content.binomial_diagram} />
              </div>
            )}
          </StickyNote>
        </section>

        <section>
          <SectionHeading>
            {content.extra_worked_examples?.length ? "Worked examples" : "Worked example"}
          </SectionHeading>
          <div className="mt-3 flex flex-col gap-4">
            <WorkedExampleCard example={content.worked_example} />
            {(content.extra_worked_examples ?? []).map((example, i) => (
              <WorkedExampleCard key={i} example={example} />
            ))}
          </div>
        </section>

        <section>
          <SectionHeading>Why the method works</SectionHeading>
          <StickyNote color="paper" className="mt-3 border-2 border-notes-purple/30">
            <p className="text-sm leading-relaxed text-notes-ink">
              <MathRenderer text={content.why_the_method_works} />
            </p>
          </StickyNote>
        </section>

        <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 print:grid-cols-1 print:gap-4">
          <CommonMistakeBanner mistakes={content.common_mistakes} />
          <ExamTipCard tips={content.exam_tips} calculatorGuidance={content.calculator_guidance} />
        </div>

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

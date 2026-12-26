import MathRenderer from "@/components/MathRenderer";
import type { NoteContent, WorkedExample } from "@/lib/notesTypes";
import { BrainSparkDoodle, BulbDoodle, PencilDoodle, StarDoodle, WarningDoodle } from "./Doodle";
import CurriculumBadgeRow from "./CurriculumBadgeRow";
import NoteDiagramView from "./NoteDiagramView";
import PracticeQuestionCard from "./PracticeQuestionCard";
import PrintedAnswers from "./PrintedAnswers";
import PrintFit from "./PrintFit";
import SectionHeading from "./SectionHeading";
import SectionRibbon from "./SectionRibbon";
import StickyNote from "./StickyNote";

// A short two-page revision sheet (NoteContent.compact): one-line
// explanations and several small worked examples, laid out in two columns
// on paper too. Each worked example stays whole on one page.
export default function CompactNotesTemplate({ content }: { content: NoteContent }) {
  const examples = [content.worked_example, ...(content.extra_worked_examples ?? [])];
  return (
    <div className="notes-page compact-notes min-h-screen">
      <div className="mx-auto flex max-w-3xl flex-col gap-6 px-4 py-10 print:max-w-none print:gap-3 print:px-0 print:py-0">
        <header className="flex flex-col gap-2 print:break-inside-avoid">
          <SectionRibbon title={content.topic_title} />
          <PrintFit />
          <div className="flex items-center gap-2 text-notes-magenta">
            <StarDoodle className="h-5 w-5" />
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
          <p className="text-sm italic text-slate-600">
            <MathRenderer text={content.why_it_matters} />
          </p>
        </header>

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 print:grid-cols-2 print:gap-3">
          <section>
            <SectionHeading>Key ideas</SectionHeading>
            <ul className="mt-2 flex flex-col gap-2">
              {content.key_ideas.map((idea, i) => (
                <li key={i} className="avoid-break rounded-lg border-2 border-notes-blue/20 bg-white px-3 py-2 text-sm">
                  <MathRenderer text={idea} />
                </li>
              ))}
            </ul>
          </section>
          <section>
            <SectionHeading>Formulas</SectionHeading>
            <ul className="mt-2 flex flex-col gap-1 rounded-lg border-2 border-dashed border-notes-blue/40 bg-white px-3 py-2">
              {content.formulas.map((f, i) => (
                <li key={i} className="avoid-break text-sm">
                  <MathRenderer text={f} />
                </li>
              ))}
            </ul>
            {content.diagrams && content.diagrams.length > 0 && (
              <div className="avoid-break mt-2 flex flex-col gap-1">
                {content.diagrams.map((diagram, i) => (
                  <NoteDiagramView key={i} diagram={diagram} />
                ))}
                <p className="text-xs text-slate-600">
                  <MathRenderer text={content.visual_explanation} />
                </p>
              </div>
            )}
          </section>
        </div>

        <section>
          <SectionHeading>Worked examples</SectionHeading>
          <div className="mt-2 grid grid-cols-1 gap-3 sm:grid-cols-2 print:grid-cols-2">
            {examples.map((example, i) => (
              <CompactExample key={i} number={i + 1} example={example} />
            ))}
          </div>
        </section>

        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 print:grid-cols-2">
          <StickyNote color="orange" className="!p-3">
            <TitleRow icon={<WarningDoodle className="h-5 w-5 shrink-0" />} title="Watch out!" />
            <ul className="flex flex-col gap-1">
              {content.common_mistakes.map((m, i) => (
                <li key={i} className="flex gap-2 text-sm leading-snug">
                  <span aria-hidden>✗</span>
                  <span><MathRenderer text={m} /></span>
                </li>
              ))}
            </ul>
          </StickyNote>
          <StickyNote color="lime" className="!p-3">
            <TitleRow icon={<BulbDoodle className="h-5 w-5 shrink-0" />} title="Exam tips" />
            <ul className="flex flex-col gap-1">
              {content.exam_tips.map((t, i) => (
                <li key={i} className="flex gap-2 text-sm leading-snug">
                  <span aria-hidden>★</span>
                  <span><MathRenderer text={t} /></span>
                </li>
              ))}
              <li className="mt-1 flex gap-2 rounded-md bg-white/60 px-2 py-1 text-sm leading-snug">
                <BrainSparkDoodle className="h-4 w-4 shrink-0 self-center" />
                <span>
                  <span className="font-bold">Memory trick: </span>
                  <MathRenderer text={content.memory_trick} />
                </span>
              </li>
            </ul>
          </StickyNote>
        </div>

        <section className="avoid-break">
          <SectionHeading>Your turn</SectionHeading>
          <div className="mt-2 grid grid-cols-1 gap-3 sm:grid-cols-2 print:grid-cols-2">
            <PracticeQuestionCard question={content.quick_practice} label="Quick practice" color="blue" className="!p-3 [&_p]:!mb-1 [&_p]:!text-sm" />
            <PracticeQuestionCard question={content.challenge_question} label="Challenge" color="pink" className="!p-3 [&_p]:!mb-1 [&_p]:!text-sm" />
          </div>
        </section>

        <PrintedAnswers
          items={[
            { label: "Quick practice", question: { ...content.quick_practice, answer: toInline(content.quick_practice.answer) } },
            { label: "Challenge", question: { ...content.challenge_question, answer: toInline(content.challenge_question.answer) } },
          ]}
        />

        {content.verification_notes.length > 0 && (
          <p className="print-hide text-center text-xs text-slate-400">{content.verification_notes.join(" ")}</p>
        )}
      </div>
    </div>
  );
}

// "$$...$$" (its own centred block) -> "$...$" (inline), so an answer sits
// on one line next to its label.
function toInline(math: string): string {
  return math.trim().replace(/^\$\$([\s\S]*)\$\$$/, (_, inner) => `$${inner}$`);
}

function TitleRow({ icon, title }: { icon: React.ReactNode; title: string }) {
  return (
    <div className="mb-1 flex items-center gap-2">
      {icon}
      <span className="notes-heading text-lg">{title}</span>
    </div>
  );
}

// One small worked example: question, one line per step (working, then a
// two- or three-word reason), and the highlighted answer — never split
// across a page.
function CompactExample({ number, example }: { number: number; example: WorkedExample }) {
  return (
    <div className="avoid-break flex flex-col gap-2 rounded-lg border-2 border-notes-ink/10 bg-white p-3">
      <div className="flex items-start gap-2 text-sm font-semibold text-notes-ink">
        <PencilDoodle className="mt-0.5 h-4 w-4 shrink-0 text-notes-orange" />
        <span>
          <span className="text-notes-blue">Example {number}. </span>
          <MathRenderer text={example.prompt} />
        </span>
      </div>
      <ol className="flex flex-col gap-1">
        {example.steps.map((step) => (
          <li key={step.step_number} className="flex flex-wrap items-baseline gap-x-2 rounded bg-notes-blue/5 px-2 py-1 text-sm">
            <span className="flex h-4 w-4 shrink-0 items-center justify-center self-center rounded-full bg-notes-blue text-[10px] font-bold text-white">
              {step.step_number}
            </span>
            <span className="text-notes-ink"><MathRenderer text={step.work} /></span>
            <span className="ml-auto text-xs text-slate-500">
              <MathRenderer text={step.explanation} />
            </span>
          </li>
        ))}
      </ol>
      <div className="highlight-box self-start px-1 text-sm font-semibold">
        <span>Answer: </span>
        <MathRenderer text={toInline(example.result)} />
      </div>
    </div>
  );
}

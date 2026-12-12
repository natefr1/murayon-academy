// Mirrors app/src-tauri/src/content.rs, store.rs, checks.rs, runner.rs, tools.rs.

export interface Module { id: string; title: string; summary: string; lessons: string[] }
export interface Course {
    id: string; code: string; title: string; short: string; track: string; major: string; lang?: string; hours: number; summary: string;
    requires: string[]; modules: Module[]; capstone?: string; projects: string[]; labs: string[]; note?: string;
}
export interface LessonMeta { id: string; course: string; module: string; title: string; minutes: number; steps: number; teaches: string[] }
export interface Catalog {
    version: string; courses: Course[]; lessons: LessonMeta[];
    concepts: Record<string, Record<string, string>>; competencies: Competency[];
    certifications: Certification[]; pathway: Pathway; error?: string;
}
export interface Competency { id: string; name: string; subject: string; requires: string[]; concepts: string[]; supports: string[] }
export interface DrillProblem { q: string; answer: number; tol: number; unit?: string; method: string }
export interface SkillStats {
    skill: string; level: number; attempts: number; recentCorrect: number; recentTotal: number; medianMs: number; lastAt: number;
    retentionCorrect: number; retentionTotal: number;
}

export interface Predict { question: string; options: string[]; answer: number; why: string }
export interface ReadLine { code: string; explain: string; predict?: Predict }
export interface Question { q: string; code?: string; options: string[]; answer: number; why: string }
export interface Check { kind: 'output' | 'probe' | 'pattern' | 'runs'; name: string }
export interface TypeStep { goal: string; why: string; hint: string; line: string; explain: string; checks: Check[] }

export type Step =
    | { type: 'teach'; title: string; body: string; code?: string }
    | { type: 'read'; title: string; intro?: string; lines: ReadLine[]; output?: string; stdin?: string }
    | { type: 'quiz'; questions: Question[] }
    | { type: 'drill'; title: string; intro?: string; problems: DrillProblem[] }
    | { type: 'type'; title: string; goal: string; file: string; start: string; uses: string[]; steps: TypeStep[] }
    | { type: 'assignment'; title: string; prompt: string; requirements: string[]; file: string; start: string; uses: string[]; checks: Check[]; hints: string[] };

export interface Lesson { id: string; course: string; module: string; title: string; minutes: number; lang: string; teaches: string[]; steps: Step[]; packages?: string[] }

export interface LessonProgress { lesson: string; pos: number; done: number[]; subs: string[]; assisted: number[]; seen: number; testedOut: boolean }

export interface RunRes {
    phase: 'tools' | 'compile' | 'run'; ok: boolean; stdout: string; stderr: string; exit: number | null;
    ms: number; timedOut: boolean; truncated: boolean; missing: string[];
}
export interface CheckRow { name: string; ok: boolean; say?: string }
export interface CheckRes { ok: boolean; rows: CheckRow[]; say?: string; output: string; error: string; missing: string[] }

export interface Toolchain { id: string; name: string; found: boolean; bin?: string; version?: string; install: string; note?: string }

export interface ExamSection { name: string; kind: 'drill' | 'quiz' | 'assignment'; courses: string[]; count: number; critical: boolean }
export interface Certification {
    id: string; title: string; subject: string; tier: 'foundation' | 'intermediate' | 'professional' | 'advanced' | 'mastery';
    description: string; courses: string[]; sections: ExamSection[]; pass: number; criticalMin: number; minutes: number;
    retentionDays: number; requiresDefense: boolean;
}
export interface CertAttempt { cert: string; at: number; score: number; passed: boolean; details: string }
export interface SectionScore { name: string; critical: boolean; correct: number; total: number }
export interface ExamResult { passed: boolean; score: number; sections: SectionScore[]; wrong: string[]; reasons: string[] }
export type ExamItem =
    | { kind: 'drill'; id: string; section: string; q: string; unit?: string; tol: number }
    | { kind: 'quiz'; id: string; section: string; q: string; code?: string; options: string[] }
    | { kind: 'assignment'; id: string; section: string; lesson: string; lang: string; title: string; prompt: string; requirements: string[]; start: string };
export interface DiagResult { course: string; module: string; correct: number; total: number; at: number }
export type ReviewItem =
    | { kind: 'card'; item: string; lesson: string; lessonTitle: string; course: string; front: string; back: string; reps: number; interval: number }
    | { kind: 'drill'; item: string; lesson: string; lessonTitle: string; course: string; q: string; answer: number; tol: number; unit?: string; method: string; reps: number; interval: number };
export interface ReviewSummary {
    due: ReviewItem[]; dueCount: number; total: number; dueTomorrow: number; recentOk: number; recentTotal: number;
    retentionOk: number; retentionTotal: number; overdueLessons: string[];
}
export interface PathwayPhase { id: number; months: [number, number]; title: string; courses: string[]; planned: string[] }
export interface Pathway { title: string; note: string; phases: PathwayPhase[]; day: { block: string; minutes: number; kind: string }[] }

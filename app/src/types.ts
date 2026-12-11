// Mirrors app/src-tauri/src/content.rs, store.rs, checks.rs, runner.rs, tools.rs.

export interface Module { id: string; title: string; summary: string; lessons: string[] }
export interface Course {
    id: string; code: string; title: string; short: string; track: string; major: string; lang?: string; hours: number; summary: string;
    requires: string[]; modules: Module[]; capstone?: string; projects: string[]; labs: string[]; note?: string;
}
export interface LessonMeta { id: string; course: string; module: string; title: string; minutes: number; steps: number }
export interface Catalog {
    version: string; courses: Course[]; lessons: LessonMeta[];
    concepts: Record<string, Record<string, string>>; error?: string;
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
    | { type: 'type'; title: string; goal: string; file: string; start: string; uses: string[]; steps: TypeStep[] }
    | { type: 'assignment'; title: string; prompt: string; requirements: string[]; file: string; start: string; uses: string[]; checks: Check[]; hints: string[] };

export interface Lesson { id: string; course: string; module: string; title: string; minutes: number; lang: string; teaches: string[]; steps: Step[]; packages?: string[] }

export interface LessonProgress { lesson: string; pos: number; done: number[]; subs: string[]; assisted: number[]; seen: number }

export interface RunRes {
    phase: 'tools' | 'compile' | 'run'; ok: boolean; stdout: string; stderr: string; exit: number | null;
    ms: number; timedOut: boolean; truncated: boolean; missing: string[];
}
export interface CheckRow { name: string; ok: boolean; say?: string }
export interface CheckRes { ok: boolean; rows: CheckRow[]; say?: string; output: string; error: string; missing: string[] }

export interface Toolchain { id: string; name: string; found: boolean; bin?: string; version?: string; install: string; note?: string }

import { invoke } from '@tauri-apps/api/core';
import type { Catalog, CertAttempt, CheckRes, DiagResult, ExamItem, ExamResult, Lesson, LessonProgress, ReviewSummary, RunRes, SkillStats, Toolchain } from './types';

export const api = {
    catalog: () => invoke<Catalog>('catalog'),
    lesson: (id: string) => invoke<Lesson>('lesson', { id }),
    progress: () => invoke<LessonProgress[]>('progress'),
    setPos: (lesson: string, step: number) => invoke<void>('set_pos', { lesson, step }),
    complete: (lesson: string, step: number, sub: number | null, tries: number, assisted: boolean) =>
        invoke<void>('complete', { lesson, step, sub, tries, assisted }),
    loadCode: (lesson: string, step: number) => invoke<string | null>('load_code', { lesson, step }),
    saveCode: (lesson: string, step: number, code: string) => invoke<string>('save_code', { lesson, step, code }),
    run: (lesson: string, step: number, code: string, stdin?: string) => invoke<RunRes>('run_code', { lesson, step, code, stdin: stdin ?? null }),
    check: (lesson: string, step: number, sub: number | null, code: string) => invoke<CheckRes>('check', { lesson, step, sub, code }),
    toolchains: (refresh = false) => invoke<Toolchain[]>('toolchains', { refresh }),
    paths: () => invoke<{ work: string; data: string }>('paths'),
    challenge: (course: string, module: string, answers: [string, string][]) =>
        invoke<{ passed: boolean; results: [string, CheckRes][] }>('challenge', { course, module, answers }),
    logAttempt: (skill: string, level: number, ok: boolean, ms: number) => invoke<void>('log_attempt', { skill, level, ok, ms }),
    skillStats: () => invoke<SkillStats[]>('skill_stats'),
    saveDiagnostic: (course: string, results: [string, number, number][]) => invoke<void>('save_diagnostic', { course, results }),
    diagnostics: () => invoke<DiagResult[]>('diagnostics'),
    review: (limit?: number) => invoke<ReviewSummary>('review', { limit: limit ?? null }),
    reviewGrade: (item: string, grade: number) => invoke<void>('review_grade', { item, grade }),
    certAttempts: () => invoke<CertAttempt[]>('cert_attempts'),
    examStart: (cert: string) => invoke<ExamItem[]>('exam_start', { cert }),
    examSubmit: (cert: string, answers: Record<string, string>) => invoke<ExamResult>('exam_submit', { cert, answers }),
    pref: (key: string, value?: string) => invoke<string | null>('pref', { key, value: value ?? null }),
};

/** Lesson is complete when every top-level step is done, or it was passed through a module challenge. */
export function isComplete(steps: number, p?: LessonProgress): boolean {
    if (p?.testedOut) { return true; }
    return !!p && p.done.length >= steps && Array.from({ length: steps }, (_, i) => i).every(i => p.done.includes(i));
}

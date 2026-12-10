import { invoke } from '@tauri-apps/api/core';
import type { Catalog, CheckRes, Lesson, LessonProgress, RunRes, Toolchain } from './types';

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
    pref: (key: string, value?: string) => invoke<string | null>('pref', { key, value: value ?? null }),
};

/** Lesson is complete when every top-level step is done. */
export function isComplete(steps: number, p?: LessonProgress): boolean {
    return !!p && p.done.length >= steps && Array.from({ length: steps }, (_, i) => i).every(i => p.done.includes(i));
}

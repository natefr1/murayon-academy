// Competency classification for a module, computed only from recorded evidence.
// Every result carries `basis`: the sentence the learner sees when they ask "why this level?".

import type { Ctx } from './App';
import { isComplete } from './api';
import type { Certification, CertAttempt, Course } from './types';

export type Level = 'not-assessed' | 'unfamiliar' | 'developing' | 'understood' | 'competent' | 'advanced' | 'mastered' | 'review';
export type Instruction = 'full' | 'condensed' | 'review-only';

export const LEVEL_LABEL: Record<Level, string> = {
    'not-assessed': 'Not assessed', unfamiliar: 'Unfamiliar', developing: 'Developing', understood: 'Understood',
    competent: 'Practically competent', advanced: 'Advanced', mastered: 'Mastered', review: 'Retention review required',
};
export const INSTRUCTION_LABEL: Record<Instruction, string> = {
    full: 'Full instruction', condensed: 'Condensed instruction', 'review-only': 'Review and practice',
};

/** A certification counts as held when its latest-passing attempt exists, ignoring retention and defense. */
export function certPassed(c: Certification, attempts: CertAttempt[]) {
    return attempts.some(a => a.cert === c.id && a.passed);
}

export function moduleStatus(ctx: Ctx, course: Course, moduleId: string): { level: Level; instruction: Instruction; basis: string; challengeSuggested: boolean } {
    const m = course.modules.find(x => x.id === moduleId)!;
    const metas = m.lessons.map(id => ctx.cat.lessons.find(l => l.id === id)).filter(l => !!l);
    const done = metas.filter(l => isComplete(l!.steps, ctx.prog[l!.id]));
    const diag = ctx.diag.find(d => d.course === course.id && d.module === moduleId);
    const pct = diag && diag.total ? Math.round((diag.correct * 100) / diag.total) : undefined;
    const diagText = diag ? ` Diagnostic: ${diag.correct} of ${diag.total}.` : '';

    if (metas.length && done.length === metas.length) {
        const overdue = metas.filter(l => ctx.review.overdueLessons.includes(l!.id));
        if (overdue.length) {
            return { level: 'review', instruction: 'review-only', challengeSuggested: false, basis: `All ${metas.length} lessons are done, but review items from ${overdue.length} of them are more than 3 days overdue.` };
        }
        const masteredBy = ctx.cat.certifications.find(c => ['professional', 'advanced', 'mastery'].includes(c.tier) && c.courses.includes(course.id) && certPassed(c, ctx.certs));
        if (masteredBy) {
            return { level: 'mastered', instruction: 'review-only', challengeSuggested: false, basis: `All lessons done and the "${masteredBy.title}" certification exam passed.` };
        }
        const tested = metas.every(l => ctx.prog[l!.id]?.testedOut);
        const independent = done.every(l => !(ctx.prog[l!.id]?.assisted.length));
        if (tested || independent) {
            return { level: 'advanced', instruction: 'review-only', challengeSuggested: false, basis: tested ? 'Passed the module challenge: every assignment solved without help.' : `All ${metas.length} lessons done without hints, "Show me" or revealed answers.` };
        }
        return { level: 'competent', instruction: 'review-only', challengeSuggested: false, basis: `All ${metas.length} lessons done; some steps used help.` };
    }
    if (pct !== undefined) {
        if (pct < 34) { return { level: 'unfamiliar', instruction: 'full', challengeSuggested: false, basis: `${diagText.trim()} (${pct}%).` }; }
        if (pct < 67) { return { level: 'developing', instruction: 'full', challengeSuggested: false, basis: `${diagText.trim()} (${pct}%).` }; }
        return { level: 'understood', instruction: 'condensed', challengeSuggested: pct === 100, basis: `${diagText.trim()} (${pct}%). Explanations can be skimmed; practice still counts.` };
    }
    if (done.length) { return { level: 'developing', instruction: 'full', challengeSuggested: false, basis: `${done.length} of ${metas.length} lessons done.` }; }
    return { level: 'not-assessed', instruction: 'full', challengeSuggested: false, basis: 'No diagnostic taken and no lessons done yet.' };
}

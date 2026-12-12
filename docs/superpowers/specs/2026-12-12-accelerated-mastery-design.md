# Accelerated Intelligence and Engineering Mastery: build plan

Source: Nathan's "Accelerated Intelligence and Engineering Mastery Update" specification (Dec 12 2026).
Progress is tracked in `docs/CURRICULUM_MANIFEST.md`, which is generated from the content files.

## Audit (what exists and is reused)

- **Content pipeline**: lessons are JSON produced by Python generators in `authoring/`, verified by
  `content-check` (it runs every read-along, every walkthrough step before and after its line, and every
  assignment solution and starter). This is the "AI-generated content must pass validation" gate.
- **Lesson format**: (teach, read)+ → quiz → type-along → assignment, with the concept rule
  (assignments use only what was practised or taught earlier). Kept unchanged for programming.
- **Progress**: SQLite (`~/.murayon-academy/academy.db`), additive tables only, rows never deleted.
- **Runtimes**: Python, C, C++, Java, Rust, JS/TS, Swift, Lua, Bash, SQL/HTML/CSS (Node runners), SVL.
- **Majors**: `course.major` already existed (software, math, physics, ...).

## Increment 1 (shipped in 0.14.0)

| Spec part | What was built |
|---|---|
| VI, XI | **Applied Reasoning trainer**: 16 generated skills (arithmetic, estimation, computing, engineering, code tracing). Answers are computed. Adaptive level per skill (up after 9/10, down after 4 misses in the last 10). Every figure (accuracy, median time, retention after ≥7 days) is computed from logged attempts. Not presented as IQ. |
| V | **Drill step**: no-calculator practice with tolerance and an efficient-method explanation; two misses reveal the answer and mark the step assisted. Allowed between the reads and the quiz. |
| V | **MATH100 Arithmetic Reconstruction**: 8 modules, 24 lessons, 24 drills, Python labs; every drill answer computed by Python, every lab verified. |
| III | **Module challenge**: test out by solving every assignment in a module with no hints; the backend grades all of them and only a full pass records `tested_out`. Not multiple choice. |
| III, XVI | **Universal competency graph** (`academy-content/competencies.json`, 29 competencies) with prerequisite edges, validated for unknown concepts and cycles; **Knowledge map** screen shows each status with the exact lessons that count as evidence. |
| XVIII | **Curriculum manifest** generated from the files. |

## Rulings made without asking

- Math courses reuse the programming lesson format with Python as the lab language, plus the new drill
  step. Cost if wrong: a math-specific player later; the content would migrate mechanically.
- Testing out requires passing coding assignments, not a quiz, per "never grant mastery through
  superficial multiple-choice questions alone".
- Trainer levels are recomputed from history rather than stored, so they can always be explained.
- No fictional or themed content in new material (spec Part I); existing car/garage examples in
  programming courses are kept because they are realistic engineering contexts.

## Next increments (in order)

1. MATH110 Mental Mathematics (course built on the trainer skills, with method lessons), MATH120, MATH130.
2. Adaptive diagnostic per course: short mixed drill + code tasks per module, classifying each
   competency (unfamiliar → mastered) and recommending full / condensed / challenge.
3. Spaced review queue across all lessons (cards already exist on every lesson).
4. MATH140–MATH200, then PHY100 with Python simulations.
5. Math workspace v1: LaTeX rendering, function plotting, matrix calculator, units.
6. Certification tiers and examinations; twelve-month pathway with weekly hours and forecasts.
7. Technology-selection and cross-language challenges; dashboard reports.
8. AI tutor (needs a model provider decision from Nathan: local model or API key).

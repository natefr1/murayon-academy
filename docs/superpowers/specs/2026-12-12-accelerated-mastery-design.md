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

## Increment 2 (0.15.0)

| Spec part | What was built |
|---|---|
| V | **MATH110 Mental Mathematics** (18 lessons), **MATH120 Pre-Algebra** (15), **MATH130 Algebra I** (21). Equation drills carry their original equation; generation fails if the answer doesn't satisfy it. |
| III | **Course diagnostics**: about three items per module (a calculation, an output prediction, a concept question) drawn from the lessons; "I don't know" instead of guessing; adaptive stop after two empty modules. Raw counts are stored; levels derive from them. |
| III, XVI | **Module levels** with evidence: not assessed, unfamiliar, developing, understood (diagnostic ≥ 67%), practically competent (all lessons done), advanced (done without help, or challenge passed), mastered (a professional+ certification covering the course passed), retention review required (review items > 3 days overdue). Understood modules get **condensed instruction**: a "Skip to practice" option on explanation steps. |
| III | **Spaced review**: recall cards and practice problems from finished lessons; SM-2 style intervals; interleaved across courses; tested-out lessons are reviewed at once. Current recall (last 30) and long-term retention (reviews after a 7+ day gap) are separate numbers. |
| XII | **Certifications**: 19 definitions (maths foundation, intermediate and mastery; programming foundation; one professional certification per language; CS advanced; interview professional). The backend draws the exam and grades it; answers never reach the interface. Pass marks rise with tier; critical sections have their own minimum; mastery needs 95/90, a retention re-test after 30 days and a capstone defense that the app can't assess yet, so it stays provisional. |
| XIII, XIV | **Plan**: six phases from the spec mapped to available courses, weekly-hours setting, forecasts against month targets, hours needed when behind, readiness by category with its basis, and today's plan from the spec's six-hour template (scaled; Saturday project day, Sunday recovery day; Friday exam day when an exam is ready). |
| VIII | **Workspace**: calculator (variables, degrees/radians, LaTeX rendering via KaTeX), function grapher (three curves, parameter sliders, roots and intersections), exact matrix calculator (solve, determinant, inverse, rank, transpose, products, 2×2 eigenvalues) with every elimination step. |

Rulings: diagnostics only recommend; they never mark lessons complete (spec: no mastery from multiple choice). Exams may be attempted any time, since the spec allows challenging a prerequisite; course coverage is shown as a recommendation. Exam programs may be run but their checks are hidden.

## Next increments (in order)

1. MATH140–MATH200, then PHY100 with Python simulations.
2. Technology-selection and cross-language challenges; weekly/monthly reports.
3. Workspace v2: units and dimensional analysis, 3D graphs, symbolic rearrangement.
4. AI tutor (needs a model provider decision from Nathan: local model or API key).

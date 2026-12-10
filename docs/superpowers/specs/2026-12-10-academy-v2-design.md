# MURAYON Academy v2 — Design

Status: draft for Nathan's approval · 2026-12-10
Replaces the app shell and lesson format of v1 (`2026-12-10-murayon-academy-design.md`). Course syllabi, projects, progress rules and GitHub publishing ideas carry over.

## 1. Why v2

Using v1, Nathan found:
- **The learning curve is too steep and too fast.** Lessons pack several ideas, then assignments ask for more than was taught.
- **It looks like Studio.** The Academy hub sits inside the IDE and takes half the screen.
- **It should feel fast, like a Rust app.**

## 2. Goals

- A standalone desktop app with its own look. The only Studio-like piece is the code editor, shown only on coding screens.
- Fast: Rust core, light UI, instant start and navigation.
- **Slow, deliberate teaching.** One small idea per lesson.
- A fixed order in every lesson: **teach → read-along → teach → read-along → quiz → type-along → assignment.**
- **The assignment asks for exactly what was taught.** Nothing more, nothing new, no extra edge cases. Enforced by the content checker (§5.3).
- Walkthroughs that make the learner think and write, not copy.

## 3. Non-goals

- A full IDE in the app (no language servers or step debugger in lessons). Studio remains the IDE for real work.
- Writing every course at once. Content is rewritten course by course after the pace is approved (§8).

## 4. Anti-goals (failure even if it works)

- An assignment that needs anything the lessons didn't show.
- "Type exactly this" walkthroughs that skip the why.
- Walls of text. A teach step stays short (≤ 120 words), one idea.
- Any screen that looks or behaves like Studio, except the editor.

## 5. Lesson format v2

### 5.1 Steps

A lesson is an ordered list of steps; the learner moves with Next and can always go Back.

| Step | What the learner sees and does |
|---|---|
| `teach` | One idea in ≤ 120 words, with a tiny example and, where it helps, a diagram. |
| `read` (read-along) | A program builds up **one line at a time**. Each line gets a plain explanation of *what* it does and *why it is there*. Some lines first ask "what do you think this prints?" before revealing (predict). |
| `quiz` | 2–4 questions on exactly the lesson's ideas. Wrong answers explain the misunderstanding; you can retry. |
| `type` (type-along) | The same kind of program as the assignment, built together. Each step states the **goal and the reason**, reminds you which idea applies, and asks *you* to write that line. The app checks the step. A wrong attempt gets a specific explanation of what's off. After two tries, "Show me" reveals the line with an explanation. |
| `assignment` | Same shape as the type-along with different names and values. Requirements spelled out in full; hidden tests check only those requirements. |

Order is fixed and validated: one or more `teach`+`read` pairs, then `quiz`, then `type`, then `assignment`.

### 5.2 Type-along step checks

Each type-along step declares what the line must do and how to check it. In order of preference:
1. **Output check:** run the code so far, compare output.
2. **Pattern check:** a forgiving pattern (whitespace, quote style and naming ignored where irrelevant).
3. **Value check:** a variable or function must exist with the given value or behaviour.

Each check carries tailored feedback for the common mistakes (e.g. forgot quotes, used `=` vs `==`).

### 5.3 "Exactly what was taught" rule

- Every lesson declares `teaches: [...]`, concept ids such as `py.print`, `py.string-literal`, `py.variable-assign`.
- The type-along and assignment declare `uses: [...]`.
- The content checker fails if `uses` contains anything not in this lesson's or an earlier lesson's `teaches`.
- Assignment tests may only check listed requirements. Each test names the requirement it checks.
- A human review (Nathan or Claude) confirms the assignment mirrors the type-along.

### 5.4 Sample lesson (Python, lesson 2: "Variables")

1. **teach:** A variable is a name that points at a value. `name = "Ava"` makes `name` point at the text "Ava". The `=` means *store*, not *equals*.
2. **read:**
   - Line 1: `name = "Ava"` — stores the text "Ava" under the name `name`. Quotes mean "this is text".
   - Line 2: `print(name)` — *predict: what prints, `name` or `Ava`?* → `Ava`. No quotes, so Python looks up the variable.
3. **teach:** You can change what a variable points at: `name = "Matthew"` replaces the old value.
4. **read:** A three-line program storing, printing, changing, printing again, with a prediction before each print.
5. **quiz:** (a) What does `print("name")` show versus `print(name)`? (b) After `x = 3` then `x = 7`, what is `x`?
6. **type:** Goal: a program that stores your favourite car and prints it.
   - Step 1: "Store the text *RX-7* in a variable called `car`. Which symbol stores a value? Text needs what around it?" The learner writes the line; the check is that `car` equals "RX-7".
   - Step 2: "Show what `car` holds. Should `car` be in quotes here? Why not?" The check is output `RX-7`.
7. **assignment:** Store the text *Houston* in a variable called `city` and print it. (Only `=`, a string and `print`. Tests: `city == "Houston"`, output is `Houston`.)

Lesson 3 then teaches changing a variable with its own read-along, quiz, type-along and assignment. Nothing jumps ahead.

## 6. App architecture (decided)

**Tauri 2 desktop app**, the same stack as Japanese Mastery and SpinTech.

- **Rust core:**
  - content loading
  - code runner (temp dir, time limit, output cap, process-tree kill; same harness contract as v1)
  - toolchain scan
  - progress in SQLite (`rusqlite`, bundled)
  - FSRS review (`fsrs` crate)
  - GitHub device-flow publishing
  - AI tutor calls
  - content updates
- **UI:** React + TypeScript (Vite). Its own MURAYON Academy look: the pencil emblem, Graphite/Porcelain colours, Inter / JetBrains Mono, calm layouts with generous spacing.
- **Editor:** Monaco (the editor Studio is built on), loaded only on `type` and `assignment` screens. A Run / Check panel sits under it. Files are saved in `Documents/MURAYON Academy/`.
- **Updates:** Tauri updater with the same launch popup (Update now / Skip this version / Later), fed from `natefr1/murayon-academy-releases`. Updates are signed: one new repo secret, `TAURI_SIGNING_PRIVATE_KEY`, which Nathan pastes once.

### Screens

1. **Home:** continue card (current lesson, next step), courses list with progress. Nothing else competes for space.
2. **Course:** modules and lessons with progress rings (the Codecademy-style syllabus).
3. **Lesson player:** full window, one step at a time, Back / Next, progress dots for the steps.
4. **Coding screen** (type-along and assignment): instructions on the left (narrow), Monaco on the right, Run / Check output below.
5. **Review:** spaced-repetition cards.
6. **Projects, Debugging Lab, Interview:** carried over, each using the same step-by-step pattern.
7. **Settings:** toolchains, AI tutor, GitHub, updates.

## 7. What carries over from v1

- Course syllabi (all 18 courses and their modules).
- Engineering project briefs.
- Mastery, assisted-vs-independent and FSRS rules.
- The runner harness contract (`@@PASS` / `@@FAIL`, io, sql).
- Content CI (validator + run every solution, starter must fail) and the content bundle / update flow.
- GitHub publishing rules.

The Theia app, `@murayon/base` and the v1 lesson JSON are retired once v2 ships.

## 8. Delivery order

1. **Pace check first:** the v2 app shell plus **Python Module 1 rewritten in v2 format** (about 8 small lessons). Nathan uses it and confirms the pace before anything else is rewritten.
2. Foundations, then the rest of Python.
3. Remaining courses, one at a time, each verified by content CI.

## 9. Left to the builder

Exact Monaco configuration, visual details of each screen, SQLite schema, the pattern-check syntax, and animation timing for read-along steps.

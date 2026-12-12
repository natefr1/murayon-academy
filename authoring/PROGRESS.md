# Lesson writing progress (v2 format)

Generator: `python3 authoring/v2_python.py` (Python; each module is `v2_py_mNN.py`, exec'd in order).
Verify: `npm run content:check -- academy-content --course python`. Ship: `npm run bump -- X.Y.Z`, commit, push (release is automatic).

Rules: (teach, read)+ → quiz → type-along → assignment. Teach ≤120 words. Assignment uses only concepts the type-along used.

## Python
- [x] M01 essentials (8)  - [x] M02 control flow (8)  - [x] M03 collections (11)
- [x] M04 functions (8)  - [x] M05 OOP (9)  - [x] M06 errors (7)  - [x] M07 files/data (8)  - [x] M08 intermediate (9)
- [x] M09 typing (7)  - [x] M10 packaging (7)  - [x] M11 testing (7)  - [x] M12 concurrency (7)  - [x] M13 networking (6)
- [x] M14 backend (7)  - [x] M15 data (7)  - [x] M16 AI (7)  - [x] M17 performance (6)  - [x] M18 production (6)

## Other courses
Generic helpers: `authoring/v2lib.py`. Each course has `authoring/v2_<course>.py` (sets COURSE, COMMON mistakes, probe format)
and module files in `authoring/<short>/mNN.py`, included in name order. Verify: `npm run content:check -- academy-content --course <id>`.

- JavaScript (`v2_javascript.py`, `js/`): [x] M01 essentials (8)  [x] COMPLETE: M01-M18 (100 lessons)
- TypeScript (`v2_typescript.py`, `ts/`): [x] COMPLETE: M01-M14 (64 lessons)
- C++ (`v2_cpp.py`, `cpp/`): [x] COMPLETE: M01-M22 (76 lessons). Helpers cread/MAIN/prog/head live in v2_cpp.py.
- Java (`v2_java.py`, `java/`): [x] COMPLETE: M01-M18 (54 lessons). Helpers jread/M/JMAIN/jstart/jprog.
- Rust (`v2_rust.py`, `rust/`): [x] COMPLETE: M01-M21 (64 lessons). Module ids rs-mNN. Helpers rread/RMAIN/rstart/rprog.
- C (`v2_c.py`, `c/`): [x] COMPLETE: M01-M20 (60 lessons). Helpers cread/MAIN/head/prog.
- Bash (`v2_bash.py`, `sh/`): [x] COMPLETE: M01-M13 (39 lessons). Module ids sh-mNN.
- Lua (`v2_lua.py`, `lua/`): [x] COMPLETE: M01-M12 (36 lessons).
- Foundations (`v2_foundations.py`, `fnd/`): [x] COMPLETE: M01-M12 (36 lessons).
- Debugging (`v2_debugging.py`, `dbg/`): [x] COMPLETE: M01-M11 (33 lessons).
- Interview Prep (`v2_interview.py`, `intv/`): [x] COMPLETE: M01-M17 (51 lessons).
- Not started: SQL, HTML, CSS, Swift, SVL, Computer Science
- Priority order (Nathan's MK1 list first): JavaScript, TypeScript, C++, Java, Rust, C, Bash, Lua, Swift, SVL, SQL, HTML, CSS, then CS, Debugging, Interviews, Foundations

## Majors (after coding MK1)
Math (needs numeric-answer + mental-math drill steps), Physics, Chemistry, Chemical eng., Mechanical eng.

## Shipping
Batch releases (several modules per version bump) to save Actions minutes. To commit content without releasing,
regenerate + check, then commit and push without running `scripts/bump.mjs`.

//! Course content (lesson format v2) and its validator.
//!
//! Folder layout (academy-content/):
//!   bundle.json                     { "version": "YYYY.MM.DD-n" }
//!   <course>/course.json            syllabus (modules list lesson ids in order)
//!   <course>/concepts.json          concept id -> short name ("py.print": "print()")
//!   <course>/lessons/<id>.json      Lesson
//!   projects/<id>.json              engineering project briefs

use std::collections::{BTreeMap, HashSet};
use std::fs;
use std::path::Path;

use serde::{Deserialize, Serialize};
use serde_json::Value;

#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct Module {
    pub id: String,
    pub title: String,
    pub summary: String,
    pub lessons: Vec<String>,
}

fn software() -> String {
    "software".into()
}

#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct Course {
    pub id: String,
    pub code: String,
    pub title: String,
    pub short: String,
    pub track: String,
    /// The "major" this course belongs to (software, math, physics, ...).
    #[serde(default = "software")]
    pub major: String,
    #[serde(default)]
    pub lang: Option<String>,
    pub hours: u32,
    pub summary: String,
    #[serde(default)]
    pub requires: Vec<String>,
    pub modules: Vec<Module>,
    #[serde(default)]
    pub capstone: Option<String>,
    #[serde(default)]
    pub projects: Vec<String>,
    #[serde(default)]
    pub labs: Vec<String>,
    #[serde(default)]
    pub note: Option<String>,
    #[serde(default)]
    pub version: u32,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct Predict {
    pub question: String,
    pub options: Vec<String>,
    pub answer: usize,
    pub why: String,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct ReadLine {
    pub code: String,
    pub explain: String,
    #[serde(default)]
    pub predict: Option<Predict>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct Question {
    pub q: String,
    #[serde(default)]
    pub code: Option<String>,
    pub options: Vec<String>,
    pub answer: usize,
    pub why: String,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(tag = "kind", rename_all = "camelCase")]
pub enum Check {
    /// Run the program; its output must equal `expect`.
    Output { name: String, #[serde(default)] stdin: Option<String>, expect: String },
    /// Run the program with `probe` appended; lines it prints starting with "@@" must equal `expect`.
    Probe { name: String, probe: String, expect: String, #[serde(default)] stdin: Option<String>, #[serde(default)] say: Option<String> },
    /// The code must match a regular expression.
    Pattern { name: String, regex: String, #[serde(default)] say: Option<String> },
    /// The program must run without an error.
    Runs { name: String },
}

impl Check {
    pub fn name(&self) -> &str {
        match self {
            Check::Output { name, .. } | Check::Probe { name, .. } | Check::Pattern { name, .. } | Check::Runs { name } => name,
        }
    }
}

#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct Mistake {
    pub regex: String,
    pub say: String,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct TypeStep {
    /// What this line should achieve.
    pub goal: String,
    /// Why we need it.
    pub why: String,
    /// A nudge toward the idea, never the line itself.
    pub hint: String,
    /// The model line(s), revealed only by "Show me" after two tries.
    pub line: String,
    /// Explanation shown with the revealed line.
    pub explain: String,
    pub checks: Vec<Check>,
    #[serde(default)]
    pub mistakes: Vec<Mistake>,
}

/// One no-calculator problem. Answered by typing a number; `tol` is the accepted absolute error
/// (0 = exact). `method` explains the efficient mental method and is shown after answering.
#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct DrillProblem {
    pub q: String,
    pub answer: f64,
    #[serde(default)]
    pub tol: f64,
    #[serde(default)]
    pub unit: Option<String>,
    pub method: String,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(tag = "type", rename_all = "camelCase")]
pub enum Step {
    Teach { title: String, body: String, #[serde(default)] code: Option<String> },
    Read { title: String, #[serde(default)] intro: Option<String>, lines: Vec<ReadLine>, #[serde(default)] output: Option<String>, #[serde(default)] stdin: Option<String> },
    Quiz { questions: Vec<Question> },
    /// Mental / written calculation practice, no calculator and no code.
    Drill { title: String, #[serde(default)] intro: Option<String>, problems: Vec<DrillProblem> },
    Type { title: String, goal: String, file: String, #[serde(default)] start: String, uses: Vec<String>, steps: Vec<TypeStep> },
    Assignment {
        title: String,
        prompt: String,
        requirements: Vec<String>,
        file: String,
        #[serde(default)]
        start: String,
        solution: String,
        uses: Vec<String>,
        checks: Vec<Check>,
        #[serde(default)]
        hints: Vec<String>,
    },
}

impl Step {
    pub fn kind(&self) -> &'static str {
        match self {
            Step::Teach { .. } => "teach",
            Step::Read { .. } => "read",
            Step::Quiz { .. } => "quiz",
            Step::Drill { .. } => "drill",
            Step::Type { .. } => "type",
            Step::Assignment { .. } => "assignment",
        }
    }
}

#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct Card {
    pub front: String,
    pub back: String,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct Lesson {
    pub id: String,
    pub course: String,
    pub module: String,
    pub title: String,
    pub minutes: u32,
    pub lang: String,
    pub teaches: Vec<String>,
    pub steps: Vec<Step>,
    #[serde(default)]
    pub cards: Vec<Card>,
    /// Third-party packages the lesson's code needs (e.g. fastapi). Shown with an install command.
    #[serde(default)]
    pub packages: Vec<String>,
}

/// A universal competency: one idea that many courses rely on (algebraic manipulation,
/// iteration, vectors...). It is demonstrated by the course concepts it maps to.
#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct Competency {
    pub id: String,
    pub name: String,
    /// programming, math, cs, physics, engineering, reasoning
    pub subject: String,
    #[serde(default)]
    pub requires: Vec<String>,
    /// Course concept ids ("py.loops", "m100.fractions") whose lessons demonstrate this competency.
    #[serde(default)]
    pub concepts: Vec<String>,
    /// What this competency supports, in words (shown on the knowledge map).
    #[serde(default)]
    pub supports: Vec<String>,
}

/// One section of a certification exam: `count` items of one kind drawn from the given courses.
#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct ExamSection {
    pub name: String,
    /// "drill" (no-calculator numeric), "quiz" (concept questions) or "assignment" (code graded by the checker)
    pub kind: String,
    pub courses: Vec<String>,
    pub count: usize,
    #[serde(default)]
    pub critical: bool,
}

/// An academy-issued certification. Not an accredited qualification.
#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct Certification {
    pub id: String,
    pub title: String,
    /// math, programming, cs, ...
    pub subject: String,
    /// foundation, intermediate, professional, advanced, mastery
    pub tier: String,
    pub description: String,
    /// Courses the exam covers; finishing them is recommended before attempting.
    pub courses: Vec<String>,
    pub sections: Vec<ExamSection>,
    /// Minimum overall percentage.
    pub pass: f64,
    /// Minimum percentage in every critical section.
    pub critical_min: f64,
    pub minutes: u32,
    /// A passing attempt is provisional until another pass at least this many days later.
    #[serde(default)]
    pub retention_days: u32,
    /// Requires a capstone defense that the app cannot assess yet.
    #[serde(default)]
    pub requires_defense: bool,
}

/// Lightweight listing for Home/Course screens.
#[derive(Debug, Clone, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct LessonMeta {
    pub id: String,
    pub course: String,
    pub module: String,
    pub title: String,
    pub minutes: u32,
    pub steps: usize,
    pub teaches: Vec<String>,
}

#[derive(Debug, Clone, Default, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct Bundle {
    pub version: String,
    pub courses: Vec<Course>,
    pub lessons: BTreeMap<String, Lesson>,
    /// course id -> concept id -> name
    pub concepts: BTreeMap<String, BTreeMap<String, String>>,
    pub projects: Vec<Value>,
    pub competencies: Vec<Competency>,
    pub certifications: Vec<Certification>,
    /// The twelve-month pathway definition (read by the UI).
    pub pathway: Value,
    /// Files that could not be read. They are skipped; everything else still loads.
    pub errors: Vec<String>,
}

impl Bundle {
    pub fn load(root: &Path) -> Result<Bundle, String> {
        let read = |p: &Path| fs::read_to_string(p).map_err(|e| format!("{}: {e}", p.display()));
        let meta: Value = serde_json::from_str(&read(&root.join("bundle.json"))?).map_err(|e| e.to_string())?;
        let mut b = Bundle { version: meta["version"].as_str().unwrap_or("0").to_string(), ..Default::default() };
        let certs = root.join("certifications.json");
        if certs.exists() {
            match read(&certs).and_then(|s| serde_json::from_str(&s).map_err(|e| format!("certifications.json: {e}"))) {
                Ok(v) => b.certifications = v,
                Err(e) => b.errors.push(e),
            }
        }
        let path = root.join("pathway.json");
        if path.exists() {
            match read(&path).and_then(|s| serde_json::from_str(&s).map_err(|e| format!("pathway.json: {e}"))) {
                Ok(v) => b.pathway = v,
                Err(e) => b.errors.push(e),
            }
        }
        let cpath = root.join("competencies.json");
        if cpath.exists() {
            match read(&cpath).and_then(|s| serde_json::from_str(&s).map_err(|e| format!("competencies.json: {e}"))) {
                Ok(v) => b.competencies = v,
                Err(e) => b.errors.push(e),
            }
        }
        let mut dirs: Vec<_> = fs::read_dir(root).map_err(|e| e.to_string())?.flatten().map(|e| e.path()).filter(|p| p.is_dir()).collect();
        dirs.sort();
        for d in dirs {
            let cf = d.join("course.json");
            if cf.exists() {
                let c: Course = match read(&cf).and_then(|s| serde_json::from_str(&s).map_err(|e| format!("{}: {e}", cf.display()))) {
                    Ok(c) => c,
                    Err(e) => { b.errors.push(e); continue; }
                };
                if let Ok(s) = read(&d.join("concepts.json")) {
                    match serde_json::from_str(&s) {
                        Ok(v) => { b.concepts.insert(c.id.clone(), v); }
                        Err(e) => b.errors.push(format!("{}/concepts.json: {e}", c.id)),
                    }
                }
                let ld = d.join("lessons");
                if ld.is_dir() {
                    let mut files: Vec<_> = fs::read_dir(&ld).map_err(|e| e.to_string())?.flatten().map(|e| e.path()).collect();
                    files.sort();
                    for f in files.into_iter().filter(|f| f.extension().is_some_and(|x| x == "json")) {
                        match read(&f).and_then(|s| serde_json::from_str::<Lesson>(&s).map_err(|e| format!("{}: {e}", f.display()))) {
                            Ok(l) => { b.lessons.insert(l.id.clone(), l); }
                            Err(e) => b.errors.push(e),
                        }
                    }
                }
                b.courses.push(c);
            }
            if d.file_name().is_some_and(|n| n == "projects") {
                let mut files: Vec<_> = fs::read_dir(&d).map_err(|e| e.to_string())?.flatten().map(|e| e.path()).collect();
                files.sort();
                for f in files {
                    match read(&f).and_then(|s| serde_json::from_str(&s).map_err(|e| format!("{}: {e}", f.display()))) {
                        Ok(v) => b.projects.push(v),
                        Err(e) => b.errors.push(e),
                    }
                }
            }
        }
        const ORDER: &[&str] = &["math100", "math110", "math120", "math130", "math140", "math150", "math160", "math200", "math210", "math220", "math230", "math240", "math250", "math260", "math270", "math300", "math310", "math320", "math330", "math340", "math350", "phy100", "phy200", "phy210", "phy220", "phy230", "foundations", "python", "bash", "sql", "html", "css", "javascript", "typescript", "cpp", "c", "rust", "java", "swift", "lua", "svl", "cs", "debugging", "interview"];
        b.courses.sort_by_key(|c| ORDER.iter().position(|x| *x == c.id).unwrap_or(99));
        Ok(b)
    }

    pub fn metas(&self) -> Vec<LessonMeta> {
        self.lessons.values().map(|l| LessonMeta { id: l.id.clone(), course: l.course.clone(), module: l.module.clone(), title: l.title.clone(), minutes: l.minutes, steps: l.steps.len(), teaches: l.teaches.clone() }).collect()
    }

    /// Lessons of a course in syllabus order (authored ones only).
    pub fn ordered(&self, course: &Course) -> Vec<&Lesson> {
        course.modules.iter().flat_map(|m| m.lessons.iter()).filter_map(|id| self.lessons.get(id)).collect()
    }
}

#[derive(Debug, Clone, Serialize)]
pub struct Issue {
    pub at: String,
    pub msg: String,
}

pub const TEACH_MAX_WORDS: usize = 120;

pub fn words(md: &str) -> usize {
    let mut s = String::new();
    let mut in_code = false;
    for line in md.lines() {
        if line.trim_start().starts_with("```") {
            in_code = !in_code;
            continue;
        }
        if !in_code {
            s.push_str(line);
            s.push(' ');
        }
    }
    s.split_whitespace().count()
}

/// Competency graph rules: unique ids, known prerequisites and concepts, no cycles.
pub fn validate_competencies(b: &Bundle) -> Vec<Issue> {
    let mut out = vec![];
    let ids: HashSet<&str> = b.competencies.iter().map(|c| c.id.as_str()).collect();
    if ids.len() != b.competencies.len() {
        out.push(Issue { at: "competencies.json".into(), msg: "duplicate competency id".into() });
    }
    let all_concepts: HashSet<&str> = b.concepts.values().flat_map(|m| m.keys().map(|k| k.as_str())).collect();
    for c in &b.competencies {
        for r in c.requires.iter().filter(|r| !ids.contains(r.as_str())) {
            out.push(Issue { at: c.id.clone(), msg: format!("requires unknown competency '{r}'") });
        }
        for k in c.concepts.iter().filter(|k| !all_concepts.contains(k.as_str())) {
            out.push(Issue { at: c.id.clone(), msg: format!("maps unknown concept '{k}'") });
        }
    }
    // Cycle check by depth-first search.
    let by: BTreeMap<&str, &Competency> = b.competencies.iter().map(|c| (c.id.as_str(), c)).collect();
    fn visit<'a>(id: &'a str, by: &BTreeMap<&'a str, &'a Competency>, state: &mut BTreeMap<&'a str, u8>) -> bool {
        match state.get(id) {
            Some(1) => return false,
            Some(2) => return true,
            _ => {}
        }
        state.insert(id, 1);
        if let Some(c) = by.get(id) {
            for r in &c.requires {
                if by.contains_key(r.as_str()) && !visit(r.as_str(), by, state) {
                    return false;
                }
            }
        }
        state.insert(id, 2);
        true
    }
    let mut state = BTreeMap::new();
    for c in &b.competencies {
        if !visit(c.id.as_str(), &by, &mut state) {
            out.push(Issue { at: c.id.clone(), msg: "prerequisite cycle".into() });
            break;
        }
    }
    out
}

/// Counts the exam items each section could draw from.
pub fn exam_pool(b: &Bundle, sec: &ExamSection) -> usize {
    b.lessons.values().filter(|l| sec.courses.contains(&l.course)).map(|l| {
        l.steps.iter().map(|st| match (sec.kind.as_str(), st) {
            ("drill", Step::Drill { problems, .. }) => problems.len(),
            ("quiz", Step::Quiz { questions }) => questions.len(),
            ("assignment", Step::Assignment { .. }) => 1,
            _ => 0,
        }).sum::<usize>()
    }).sum()
}

/// Certification rules: known courses, sensible thresholds, enough items to draw each section from.
pub fn validate_certs(b: &Bundle) -> Vec<Issue> {
    let mut out = vec![];
    let course_ids: HashSet<&str> = b.courses.iter().map(|c| c.id.as_str()).collect();
    let mut seen = HashSet::new();
    for c in &b.certifications {
        let at = format!("certifications.json {}", c.id);
        if !seen.insert(c.id.clone()) {
            out.push(Issue { at: at.clone(), msg: "duplicate certification id".into() });
        }
        if !["foundation", "intermediate", "professional", "advanced", "mastery"].contains(&c.tier.as_str()) {
            out.push(Issue { at: at.clone(), msg: format!("unknown tier '{}'", c.tier) });
        }
        if !(0.0..=100.0).contains(&c.pass) || !(0.0..=100.0).contains(&c.critical_min) || c.sections.is_empty() {
            out.push(Issue { at: at.clone(), msg: "needs sections and thresholds between 0 and 100".into() });
        }
        for k in c.courses.iter().chain(c.sections.iter().flat_map(|s| s.courses.iter())) {
            if !course_ids.contains(k.as_str()) {
                out.push(Issue { at: at.clone(), msg: format!("unknown course '{k}'") });
            }
        }
        for sec in &c.sections {
            if !["drill", "quiz", "assignment"].contains(&sec.kind.as_str()) {
                out.push(Issue { at: at.clone(), msg: format!("unknown section kind '{}'", sec.kind) });
            }
            let pool = exam_pool(b, sec);
            if pool < sec.count * 2 {
                out.push(Issue { at: at.clone(), msg: format!("section '{}' needs {} items but only {pool} exist (want at least twice as many)", sec.name, sec.count) });
            }
        }
    }
    out
}

/// Structural rules: step order, short teach steps, and "only what was taught".
pub fn validate(b: &Bundle) -> Vec<Issue> {
    let mut out = validate_competencies(b);
    out.extend(validate_certs(b));
    let mut bad = |at: &str, msg: String| out.push(Issue { at: at.to_string(), msg });
    for c in &b.courses {
        let concepts = b.concepts.get(&c.id);
        let mut taught: HashSet<String> = HashSet::new();
        for m in &c.modules {
            // Concepts from earlier modules are fair game; this module's new ones must be walked through first.
            let earlier: HashSet<String> = taught.clone();
            for id in &m.lessons {
                let Some(l) = b.lessons.get(id) else {
                    bad(&m.id, format!("lists lesson '{id}' which does not exist"));
                    continue;
                };
                if l.module != m.id || l.course != c.id {
                    bad(id, format!("lesson says module '{}' / course '{}'", l.module, l.course));
                }
                for t in &l.teaches {
                    if concepts.is_some_and(|cs| !cs.contains_key(t)) {
                        bad(id, format!("teaches unknown concept '{t}' (add it to concepts.json)"));
                    }
                    taught.insert(t.clone());
                }
                // teach,read (repeated), optional drills, then quiz, type, assignment
                let all: Vec<&str> = l.steps.iter().map(|s| s.kind()).collect();
                let first_drill = all.iter().position(|k| *k == "drill").unwrap_or(all.len());
                let drills_ok = all[first_drill..].iter().take_while(|k| **k == "drill").count() == all[first_drill..].iter().filter(|k| **k == "drill").count();
                let kinds: Vec<&str> = all.iter().copied().filter(|k| *k != "drill").collect();
                let n = kinds.len();
                let pairs_ok = n >= 5 && (n - 3) % 2 == 0 && kinds[..n - 3].chunks(2).all(|p| p == ["teach", "read"]);
                let drills_placed = first_drill == all.len() || first_drill == n.saturating_sub(3);
                if !pairs_ok || !drills_ok || !drills_placed || kinds[n.saturating_sub(3)..] != ["quiz", "type", "assignment"] {
                    bad(id, format!("steps must be (teach, read)+, optional drills, then quiz, type, assignment; found {}", all.join(", ")));
                }
                for (i, s) in l.steps.iter().enumerate() {
                    let at = format!("{id} step {}", i + 1);
                    match s {
                        Step::Teach { body, .. } => {
                            let w = words(body);
                            if w > TEACH_MAX_WORDS {
                                bad(&at, format!("teach text is {w} words (max {TEACH_MAX_WORDS})"));
                            }
                        }
                        Step::Read { lines, .. } => {
                            for ln in lines {
                                if let Some(p) = &ln.predict {
                                    if p.answer >= p.options.len() {
                                        bad(&at, "predict answer out of range".into());
                                    }
                                }
                            }
                        }
                        Step::Drill { problems, .. } => {
                            if problems.is_empty() {
                                bad(&at, "drill has no problems".into());
                            }
                            for p in problems {
                                if !p.answer.is_finite() || !(p.tol >= 0.0) || p.method.trim().is_empty() {
                                    bad(&at, format!("drill problem needs a finite answer, tol >= 0 and a method: {}", p.q));
                                }
                            }
                        }
                        Step::Quiz { questions } => {
                            if questions.is_empty() {
                                bad(&at, "quiz has no questions".into());
                            }
                            for q in questions {
                                if q.answer >= q.options.len() {
                                    bad(&at, format!("quiz answer out of range: {}", q.q));
                                }
                            }
                        }
                        Step::Type { uses, steps, .. } => {
                            for u in uses.iter().filter(|u| !taught.contains(*u)) {
                                bad(&at, format!("type-along uses '{u}', which has not been taught yet"));
                            }
                            for (j, ts) in steps.iter().enumerate() {
                                let sat = format!("{at}.{}", j + 1);
                                if ts.checks.is_empty() {
                                    bad(&sat, "type-along step has no checks".into());
                                }
                                for re in ts.mistakes.iter().map(|m| &m.regex).chain(ts.checks.iter().filter_map(|c| if let Check::Pattern { regex, .. } = c { Some(regex) } else { None })) {
                                    if let Err(err) = regex::Regex::new(re) {
                                        bad(&sat, format!("bad regex {re:?}: {err}"));
                                    }
                                }
                            }
                        }
                        Step::Assignment { uses, checks, requirements, .. } => {
                            for u in uses.iter().filter(|u| !taught.contains(*u)) {
                                bad(&at, format!("assignment uses '{u}', which has not been taught yet"));
                            }
                            if checks.is_empty() || requirements.is_empty() {
                                bad(&at, "assignment needs requirements and checks".into());
                            }
                            for ch in checks {
                                if let Check::Pattern { regex, .. } = ch {
                                    if let Err(err) = regex::Regex::new(regex) {
                                        bad(&at, format!("bad regex {regex:?}: {err}"));
                                    }
                                }
                                if !requirements.iter().any(|r| r == ch.name()) {
                                    bad(&at, format!("check '{}' does not match a listed requirement", ch.name()));
                                }
                            }
                        }
                    }
                }
                // The assignment may only use what the type-along walked through.
                let ty_uses: HashSet<&String> = l.steps.iter().filter_map(|s| if let Step::Type { uses, .. } = s { Some(uses) } else { None }).flatten().collect();
                if let Some(Step::Assignment { uses, .. }) = l.steps.last() {
                    for u in uses.iter().filter(|u| !ty_uses.contains(u) && !earlier.contains(*u)) {
                        bad(id, format!("assignment uses '{u}' but the type-along never practised it"));
                    }
                }
            }
        }
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    fn lesson(steps: Value, teaches: &[&str]) -> Lesson {
        serde_json::from_value(serde_json::json!({
            "id": "py-m01-l01", "course": "python", "module": "py-m01", "title": "t", "minutes": 10, "lang": "python",
            "teaches": teaches, "steps": steps
        })).unwrap()
    }

    fn bundle(l: Lesson) -> Bundle {
        let c: Course = serde_json::from_value(serde_json::json!({
            "id": "python", "code": "PY", "title": "Python", "short": "Python", "track": "language", "hours": 1, "summary": "",
            "modules": [{ "id": "py-m01", "title": "m", "summary": "", "lessons": ["py-m01-l01"] }]
        })).unwrap();
        let mut b = Bundle { version: "1".into(), courses: vec![c], ..Default::default() };
        b.lessons.insert(l.id.clone(), l);
        b
    }

    fn good_steps(uses: &[&str]) -> Value {
        serde_json::json!([
            { "type": "teach", "title": "a", "body": "Short." },
            { "type": "read", "title": "b", "lines": [{ "code": "print('hi')", "explain": "x" }] },
            { "type": "quiz", "questions": [{ "q": "?", "options": ["a", "b"], "answer": 0, "why": "w" }] },
            { "type": "type", "title": "t", "goal": "g", "file": "main.py", "uses": uses, "steps": [{ "goal": "g", "why": "w", "hint": "h", "line": "print('hi')", "explain": "e", "checks": [{ "kind": "runs", "name": "runs" }] }] },
            { "type": "assignment", "title": "a", "prompt": "p", "requirements": ["prints hi"], "file": "main.py", "solution": "print('hi')", "uses": uses, "checks": [{ "kind": "output", "name": "prints hi", "expect": "hi" }] }
        ])
    }

    #[test]
    fn accepts_a_well_formed_lesson() {
        let issues = validate(&bundle(lesson(good_steps(&["py.print"]), &["py.print"])));
        assert!(issues.is_empty(), "{issues:?}");
    }

    #[test]
    fn rejects_untaught_concepts() {
        let issues = validate(&bundle(lesson(good_steps(&["py.print", "py.input"]), &["py.print"])));
        assert!(issues.iter().any(|i| i.msg.contains("assignment uses 'py.input', which has not been taught")), "{issues:?}");
    }

    #[test]
    fn rejects_wrong_step_order() {
        let mut s = good_steps(&["py.print"]);
        s.as_array_mut().unwrap().swap(2, 3);
        let issues = validate(&bundle(lesson(s, &["py.print"])));
        assert!(issues.iter().any(|i| i.msg.starts_with("steps must be")), "{issues:?}");
    }

    #[test]
    fn accepts_drills_before_the_quiz_only() {
        let drill = serde_json::json!({ "type": "drill", "title": "d", "problems": [{ "q": "17% of 240", "answer": 40.8, "method": "10% + 7%" }] });
        let mut s = good_steps(&["py.print"]);
        s.as_array_mut().unwrap().insert(2, drill.clone());
        assert!(validate(&bundle(lesson(s, &["py.print"]))).is_empty());
        let mut s = good_steps(&["py.print"]);
        s.as_array_mut().unwrap().insert(1, drill);
        let issues = validate(&bundle(lesson(s, &["py.print"])));
        assert!(issues.iter().any(|i| i.msg.starts_with("steps must be")), "{issues:?}");
    }

    #[test]
    fn rejects_long_teach_text() {
        let mut s = good_steps(&["py.print"]);
        s[0]["body"] = Value::String(vec!["word"; 121].join(" "));
        let issues = validate(&bundle(lesson(s, &["py.print"])));
        assert!(issues.iter().any(|i| i.msg.contains("121 words")), "{issues:?}");
    }
}

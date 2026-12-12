pub mod checks;
pub mod content;
pub mod mastery;
pub mod runner;
pub mod store;
pub mod tools;

use std::path::PathBuf;
use std::sync::Mutex;

use serde::Serialize;
use tauri::{Manager, State};

use checks::{grade, CheckRes};
use content::{Bundle, Certification, Competency, Course, Lesson, LessonMeta, Step};
use mastery::{ExamItem, ExamResult, ReviewSummary};
use runner::{run_files, RunRes, DEFAULT_TIMEOUT};
use store::{CertAttempt, DiagResult, LessonProgress, SkillStats, Store};
use tools::{Toolchain, Tools};

pub struct App {
    bundle: Bundle,
    load_error: Option<String>,
    tools: Tools,
    db: Mutex<Store>,
    /// Exams in progress: certification id -> the items drawn for it.
    exams: Mutex<std::collections::HashMap<String, Vec<ExamItem>>>,
    work: PathBuf,
    data: PathBuf,
}

#[derive(Serialize)]
#[serde(rename_all = "camelCase")]
struct Catalog {
    version: String,
    courses: Vec<Course>,
    lessons: Vec<LessonMeta>,
    concepts: std::collections::BTreeMap<String, std::collections::BTreeMap<String, String>>,
    competencies: Vec<Competency>,
    certifications: Vec<Certification>,
    pathway: serde_json::Value,
    error: Option<String>,
}

type Res<T> = Result<T, String>;

fn e<E: std::fmt::Display>(x: E) -> String {
    x.to_string()
}

#[tauri::command]
fn catalog(app: State<App>) -> Catalog {
    let b = &app.bundle;
    Catalog { version: b.version.clone(), courses: b.courses.clone(), lessons: b.metas(), concepts: b.concepts.clone(), competencies: b.competencies.clone(), certifications: b.certifications.clone(), pathway: b.pathway.clone(), error: app.load_error.clone() }
}

#[tauri::command]
fn lesson(app: State<App>, id: String) -> Res<Lesson> {
    app.bundle.lessons.get(&id).cloned().ok_or_else(|| format!("Lesson '{id}' not found"))
}

#[tauri::command]
fn progress(app: State<App>) -> Res<Vec<LessonProgress>> {
    app.db.lock().unwrap().progress().map_err(e)
}

#[tauri::command]
fn set_pos(app: State<App>, lesson: String, step: usize) -> Res<()> {
    app.db.lock().unwrap().set_pos(&lesson, step).map_err(e)
}

#[tauri::command]
fn complete(app: State<App>, lesson: String, step: usize, sub: Option<usize>, tries: u32, assisted: bool) -> Res<()> {
    app.db.lock().unwrap().complete(&lesson, step, sub, tries, assisted).map_err(e)
}

/// Where a coding step's file lives: Documents/MURAYON Academy/<course>/<lesson>/<walkthrough|assignment>/<file>.
fn code_path(app: &App, l: &Lesson, step: usize) -> Res<PathBuf> {
    let (kind, file) = match l.steps.get(step) {
        Some(Step::Type { file, .. }) => ("walkthrough", file),
        Some(Step::Assignment { file, .. }) => ("assignment", file),
        _ => return Err("Not a coding step".into()),
    };
    Ok(app.work.join(&l.course).join(&l.id).join(kind).join(file))
}

#[tauri::command]
fn load_code(app: State<App>, lesson: String, step: usize) -> Res<Option<String>> {
    let l = app.bundle.lessons.get(&lesson).ok_or("Lesson not found")?;
    let p = code_path(&app, l, step)?;
    Ok(std::fs::read_to_string(p).ok())
}

#[tauri::command]
fn save_code(app: State<App>, lesson: String, step: usize, code: String) -> Res<String> {
    let l = app.bundle.lessons.get(&lesson).ok_or("Lesson not found")?;
    let p = code_path(&app, l, step)?;
    std::fs::create_dir_all(p.parent().unwrap()).map_err(e)?;
    std::fs::write(&p, code).map_err(e)?;
    Ok(p.to_string_lossy().into_owned())
}

/// Runs the learner's file as-is (the Run button).
#[tauri::command]
async fn run_code(app: State<'_, App>, lesson: String, step: usize, code: String, stdin: Option<String>) -> Res<RunRes> {
    let l = app.bundle.lessons.get(&lesson).ok_or("Lesson not found")?;
    let file = match l.steps.get(step) {
        Some(Step::Type { file, .. }) | Some(Step::Assignment { file, .. }) => file.clone(),
        _ => return Err("Not a coding step".into()),
    };
    Ok(run_files(&app.tools, &[(file.clone(), code)], &file, stdin.as_deref(), DEFAULT_TIMEOUT))
}

/// Grades a type-along sub-step (`sub`) or the assignment against the whole file.
#[tauri::command]
async fn check(app: State<'_, App>, lesson: String, step: usize, sub: Option<usize>, code: String) -> Res<CheckRes> {
    let l = app.bundle.lessons.get(&lesson).ok_or("Lesson not found")?;
    match (l.steps.get(step), sub) {
        (Some(Step::Type { file, steps, .. }), Some(i)) => {
            let ts = steps.get(i).ok_or("No such walkthrough step")?;
            Ok(grade(&app.tools, &l.lang, file, &code, &ts.checks, &ts.mistakes))
        }
        (Some(Step::Assignment { file, checks, .. }), _) => Ok(grade(&app.tools, &l.lang, file, &code, checks, &[])),
        _ => Err("Not a gradable step".into()),
    }
}

/// Module challenge: the learner submits code for every assignment in the module. The backend grades
/// each one itself; only if all pass are the module's lessons recorded as tested out.
#[derive(Serialize)]
#[serde(rename_all = "camelCase")]
struct ChallengeRes {
    passed: bool,
    results: Vec<(String, CheckRes)>,
}

#[tauri::command]
async fn challenge(app: State<'_, App>, course: String, module: String, answers: Vec<(String, String)>) -> Res<ChallengeRes> {
    let c = app.bundle.courses.iter().find(|c| c.id == course).ok_or("Course not found")?;
    let m = c.modules.iter().find(|m| m.id == module).ok_or("Module not found")?;
    let mut results = vec![];
    for id in &m.lessons {
        let l = app.bundle.lessons.get(id).ok_or("Lesson not found")?;
        let Some(Step::Assignment { file, checks, .. }) = l.steps.last() else { continue };
        let code = answers.iter().find(|a| &a.0 == id).map(|a| a.1.clone()).unwrap_or_default();
        results.push((id.clone(), grade(&app.tools, &l.lang, file, &code, checks, &[])));
    }
    let passed = !results.is_empty() && results.iter().all(|r| r.1.ok);
    if passed {
        app.db.lock().unwrap().test_out(&module, &m.lessons).map_err(e)?;
    }
    Ok(ChallengeRes { passed, results })
}

#[tauri::command]
fn log_attempt(app: State<App>, skill: String, level: i64, ok: bool, ms: i64) -> Res<()> {
    app.db.lock().unwrap().log_attempt(&skill, level, ok, ms).map_err(e)
}

#[tauri::command]
fn skill_stats(app: State<App>) -> Res<Vec<SkillStats>> {
    app.db.lock().unwrap().skill_stats().map_err(e)
}

#[tauri::command]
fn save_diagnostic(app: State<App>, course: String, results: Vec<(String, i64, i64)>) -> Res<()> {
    app.db.lock().unwrap().save_diagnostic(&course, &results).map_err(e)
}

#[tauri::command]
fn diagnostics(app: State<App>) -> Res<Vec<DiagResult>> {
    app.db.lock().unwrap().diagnostics().map_err(e)
}

#[tauri::command]
fn review(app: State<App>, limit: Option<usize>) -> Res<ReviewSummary> {
    let db = app.db.lock().unwrap();
    let p = db.progress().map_err(e)?;
    mastery::review_sync(&app.bundle, &db, &p).map_err(e)?;
    mastery::review_summary(&app.bundle, &db, limit.unwrap_or(30)).map_err(e)
}

#[tauri::command]
fn review_grade(app: State<App>, item: String, grade: i64) -> Res<()> {
    app.db.lock().unwrap().review_grade(&item, grade.clamp(0, 3)).map(|_| ()).map_err(e)
}

#[tauri::command]
fn cert_attempts(app: State<App>) -> Res<Vec<CertAttempt>> {
    app.db.lock().unwrap().cert_attempts().map_err(e)
}

/// Draws a fresh exam. Answers are never sent to the interface; grading happens in exam_submit.
#[tauri::command]
fn exam_start(app: State<App>, cert: String) -> Res<Vec<ExamItem>> {
    let c = app.bundle.certifications.iter().find(|c| c.id == cert).ok_or("Certification not found")?;
    let items = mastery::exam_draw(&app.bundle, c, mastery::seed());
    app.exams.lock().unwrap().insert(cert, items.clone());
    Ok(items)
}

#[tauri::command]
async fn exam_submit(app: State<'_, App>, cert: String, answers: std::collections::HashMap<String, String>) -> Res<ExamResult> {
    let c = app.bundle.certifications.iter().find(|c| c.id == cert).ok_or("Certification not found")?;
    let items = app.exams.lock().unwrap().remove(&cert).ok_or("This exam was not started, or was already submitted. Start a new attempt.")?;
    let r = mastery::exam_grade(&app.bundle, &app.tools, c, &items, &answers);
    let details = serde_json::to_string(&r).map_err(e)?;
    app.db.lock().unwrap().cert_record(&cert, r.score, r.passed, &details).map_err(e)?;
    Ok(r)
}

#[tauri::command]
async fn toolchains(app: State<'_, App>, refresh: bool) -> Res<Vec<Toolchain>> {
    Ok(app.tools.scan(refresh))
}

#[derive(Serialize)]
#[serde(rename_all = "camelCase")]
struct Paths {
    work: String,
    data: String,
}

#[tauri::command]
fn paths(app: State<App>) -> Paths {
    Paths { work: app.work.to_string_lossy().into_owned(), data: app.data.to_string_lossy().into_owned() }
}

#[tauri::command]
fn pref(app: State<App>, key: String, value: Option<String>) -> Res<Option<String>> {
    let db = app.db.lock().unwrap();
    if let Some(v) = value {
        db.set(&key, &v).map_err(e)?;
    }
    Ok(db.get(&key))
}

/// Finds academy-content: bundled resource in an install, the repo folder in development.
fn content_dir(handle: &tauri::AppHandle) -> PathBuf {
    let repo = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("..").join("..").join("academy-content");
    if cfg!(debug_assertions) && repo.join("bundle.json").exists() {
        return repo;
    }
    if let Ok(r) = handle.path().resource_dir() {
        let p = r.join("academy-content");
        if p.join("bundle.json").exists() {
            return p;
        }
    }
    repo
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    tauri::Builder::default()
        .plugin(tauri_plugin_opener::init())
        .plugin(tauri_plugin_updater::Builder::new().build())
        .plugin(tauri_plugin_process::init())
        .setup(|a| {
            let home = dirs::home_dir().unwrap_or_else(std::env::temp_dir);
            let data = home.join(".murayon-academy");
            let work = dirs::document_dir().unwrap_or(home.clone()).join("MURAYON Academy");
            let (bundle, load_error) = match Bundle::load(&content_dir(a.handle())) {
                Ok(b) => {
                    let err = (!b.errors.is_empty()).then(|| format!("Skipped {} file(s): {}", b.errors.len(), b.errors.join("; ")));
                    (b, err)
                }
                Err(err) => (Bundle::default(), Some(err)),
            };
            let db = Store::open(&data.join("academy.db")).map_err(|x| x.to_string())?;
            let svl = db.get("svl.path");
            a.manage(App { bundle, load_error, tools: Tools::with_svl(svl), db: Mutex::new(db), exams: Mutex::new(Default::default()), work, data });
            Ok(())
        })
        .invoke_handler(tauri::generate_handler![catalog, lesson, progress, set_pos, complete, load_code, save_code, run_code, check, challenge, log_attempt, skill_stats, save_diagnostic, diagnostics, review, review_grade, cert_attempts, exam_start, exam_submit, toolchains, paths, pref])
        .run(tauri::generate_context!())
        .expect("error while running MURAYON Academy");
}

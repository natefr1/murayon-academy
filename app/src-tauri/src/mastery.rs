//! Spaced review and certification exams, built on the content bundle and the progress store.
//! Every score here is computed from recorded answers; nothing is estimated.

use std::collections::{BTreeMap, HashMap, HashSet};

use serde::{Deserialize, Serialize};

use crate::checks::grade;
use crate::content::{Bundle, Certification, Step};
use crate::store::{LessonProgress, ReviewState, Store, DAY_MS};
use crate::tools::Tools;

fn now() -> i64 {
    std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).map(|d| d.as_millis() as i64).unwrap_or(0)
}

/// Lessons finished step by step, or passed through a module challenge.
pub fn completed(b: &Bundle, progress: &[LessonProgress]) -> HashMap<String, bool> {
    let mut out = HashMap::new();
    for p in progress {
        let Some(l) = b.lessons.get(&p.lesson) else { continue };
        let done: HashSet<usize> = p.done.iter().copied().collect();
        if p.tested_out || (0..l.steps.len()).all(|i| done.contains(&i)) {
            out.insert(p.lesson.clone(), p.tested_out);
        }
    }
    out
}

// ---------------------------------------------------------------- review

#[derive(Debug, Clone, Serialize)]
#[serde(rename_all = "camelCase", tag = "kind")]
pub enum ReviewItem {
    Card { item: String, lesson: String, lesson_title: String, course: String, front: String, back: String, reps: i64, interval: f64 },
    Drill { item: String, lesson: String, lesson_title: String, course: String, q: String, answer: f64, tol: f64, unit: Option<String>, method: String, reps: i64, interval: f64 },
}

#[derive(Debug, Clone, Serialize, Default)]
#[serde(rename_all = "camelCase")]
pub struct ReviewSummary {
    pub due: Vec<ReviewItem>,
    pub due_count: usize,
    pub total: usize,
    /// Items due tomorrow (for planning).
    pub due_tomorrow: usize,
    /// Last 30 reviews: correct (anything but "again") / total. Current performance.
    pub recent_ok: usize,
    pub recent_total: usize,
    /// Reviews made when the previous interval was 7+ days: correct / total. Long-term retention.
    pub retention_ok: usize,
    pub retention_total: usize,
    /// Lessons with an item overdue by more than 3 days ("retention review required").
    pub overdue_lessons: Vec<String>,
}

/// Adds review items for newly completed lessons (cards and drill problems). A worked-through
/// lesson's items are first due a day later; a tested-out lesson's items are due at once, since
/// the learner skipped the practice.
pub fn review_sync(b: &Bundle, db: &Store, progress: &[LessonProgress]) -> rusqlite::Result<()> {
    let t = now();
    let mut items = vec![];
    for (id, tested_out) in completed(b, progress) {
        let l = &b.lessons[&id];
        let due = if tested_out { t } else { t + DAY_MS };
        for i in 0..l.cards.len() {
            items.push((format!("{id}#card#{i}"), id.clone(), "card".to_string(), due));
        }
        for (si, st) in l.steps.iter().enumerate() {
            if let Step::Drill { problems, .. } = st {
                for k in 0..problems.len() {
                    items.push((format!("{id}#drill#{si}#{k}"), id.clone(), "drill".to_string(), due));
                }
            }
        }
    }
    db.review_seed(&items)
}

fn resolve(b: &Bundle, st: &ReviewState) -> Option<ReviewItem> {
    let l = b.lessons.get(&st.lesson)?;
    let parts: Vec<&str> = st.item.split('#').collect();
    match parts.as_slice() {
        [_, "card", i] => {
            let c = l.cards.get(i.parse::<usize>().ok()?)?;
            Some(ReviewItem::Card { item: st.item.clone(), lesson: l.id.clone(), lesson_title: l.title.clone(), course: l.course.clone(), front: c.front.clone(), back: c.back.clone(), reps: st.reps, interval: st.interval })
        }
        [_, "drill", si, k] => {
            let Step::Drill { problems, .. } = l.steps.get(si.parse::<usize>().ok()?)? else { return None };
            let p = problems.get(k.parse::<usize>().ok()?)?;
            Some(ReviewItem::Drill {
                item: st.item.clone(), lesson: l.id.clone(), lesson_title: l.title.clone(), course: l.course.clone(),
                q: p.q.clone(), answer: p.answer, tol: p.tol, unit: p.unit.clone(), method: p.method.clone(), reps: st.reps, interval: st.interval,
            })
        }
        _ => None,
    }
}

/// Due items are interleaved across courses (round-robin) so one subject never fills a session.
pub fn review_summary(b: &Bundle, db: &Store, limit: usize) -> rusqlite::Result<ReviewSummary> {
    let t = now();
    let all = db.review_items()?;
    let live: Vec<&ReviewState> = all.iter().filter(|s| b.lessons.contains_key(&s.lesson)).collect();
    let mut due: Vec<&ReviewState> = live.iter().copied().filter(|s| s.due <= t).collect();
    due.sort_by_key(|s| s.due);
    let mut by_course: BTreeMap<String, Vec<&ReviewState>> = BTreeMap::new();
    for s in &due {
        by_course.entry(b.lessons[&s.lesson].course.clone()).or_default().push(s);
    }
    let mut mixed = vec![];
    let mut queues: Vec<std::collections::VecDeque<&ReviewState>> = by_course.into_values().map(Into::into).collect();
    while mixed.len() < limit && queues.iter().any(|q| !q.is_empty()) {
        for q in queues.iter_mut() {
            if let Some(s) = q.pop_front() {
                if mixed.len() < limit {
                    mixed.push(s);
                }
            }
        }
    }
    let log = db.review_log()?;
    let recent: Vec<_> = log.iter().rev().take(30).collect();
    let late: Vec<_> = log.iter().filter(|x| x.1 >= 7.0).collect();
    let mut overdue: Vec<String> = live.iter().filter(|s| t - s.due > 3 * DAY_MS).map(|s| s.lesson.clone()).collect();
    overdue.sort();
    overdue.dedup();
    Ok(ReviewSummary {
        due: mixed.into_iter().filter_map(|s| resolve(b, s)).collect(),
        due_count: due.len(),
        total: live.len(),
        due_tomorrow: live.iter().filter(|s| s.due > t && s.due <= t + DAY_MS).count(),
        recent_ok: recent.iter().filter(|x| x.0 > 0).count(),
        recent_total: recent.len(),
        retention_ok: late.iter().filter(|x| x.0 > 0).count(),
        retention_total: late.len(),
        overdue_lessons: overdue,
    })
}

// ---------------------------------------------------------------- exams

#[derive(Debug, Clone, Serialize)]
#[serde(rename_all = "camelCase", tag = "kind")]
pub enum ExamItem {
    Drill { id: String, section: String, q: String, unit: Option<String>, tol: f64 },
    Quiz { id: String, section: String, q: String, code: Option<String>, options: Vec<String> },
    Assignment { id: String, section: String, lesson: String, lang: String, title: String, prompt: String, requirements: Vec<String>, start: String },
}

impl ExamItem {
    fn id(&self) -> &str {
        match self {
            ExamItem::Drill { id, .. } | ExamItem::Quiz { id, .. } | ExamItem::Assignment { id, .. } => id,
        }
    }
}

/// A small deterministic generator (xorshift), so sampling needs no extra crate.
struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        self.0
    }
    fn shuffle<T>(&mut self, v: &mut [T]) {
        for i in (1..v.len()).rev() {
            let j = (self.next() % (i as u64 + 1)) as usize;
            v.swap(i, j);
        }
    }
}

/// Draws the exam: for each section, a random sample from every eligible item in its courses.
pub fn exam_draw(b: &Bundle, cert: &Certification, seed: u64) -> Vec<ExamItem> {
    let mut rng = Rng(seed | 1);
    let mut out = vec![];
    for sec in &cert.sections {
        let mut pool = vec![];
        for l in b.lessons.values().filter(|l| sec.courses.contains(&l.course)) {
            for (si, st) in l.steps.iter().enumerate() {
                match (sec.kind.as_str(), st) {
                    ("drill", Step::Drill { problems, .. }) => {
                        for (k, p) in problems.iter().enumerate() {
                            pool.push(ExamItem::Drill { id: format!("{}#{si}#{k}", l.id), section: sec.name.clone(), q: p.q.clone(), unit: p.unit.clone(), tol: p.tol });
                        }
                    }
                    ("quiz", Step::Quiz { questions }) => {
                        for (k, q) in questions.iter().enumerate() {
                            pool.push(ExamItem::Quiz { id: format!("{}#{si}#{k}", l.id), section: sec.name.clone(), q: q.q.clone(), code: q.code.clone(), options: q.options.clone() });
                        }
                    }
                    ("assignment", Step::Assignment { title, prompt, requirements, start, .. }) => {
                        pool.push(ExamItem::Assignment {
                            id: format!("{}#{si}", l.id), section: sec.name.clone(), lesson: l.id.clone(), lang: l.lang.clone(),
                            title: title.clone(), prompt: prompt.clone(), requirements: requirements.clone(), start: start.clone(),
                        });
                    }
                    _ => {}
                }
            }
        }
        rng.shuffle(&mut pool);
        out.extend(pool.into_iter().take(sec.count));
    }
    out
}

#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct SectionScore {
    pub name: String,
    pub critical: bool,
    pub correct: usize,
    pub total: usize,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct ExamResult {
    pub passed: bool,
    pub score: f64,
    pub sections: Vec<SectionScore>,
    /// Item ids answered incorrectly, for the learner's review.
    pub wrong: Vec<String>,
    pub reasons: Vec<String>,
}

fn parse_num(s: &str) -> Option<f64> {
    let s = s.trim().replace([',', ' '], "");
    if let Some((a, d)) = s.split_once('/') {
        let (a, d) = (a.parse::<f64>().ok()?, d.parse::<f64>().ok()?);
        return (d != 0.0).then(|| a / d);
    }
    s.parse::<f64>().ok().filter(|x| x.is_finite())
}

/// Grades every drawn item against the content. Unanswered items count as wrong.
pub fn exam_grade(b: &Bundle, tools: &Tools, cert: &Certification, items: &[ExamItem], answers: &HashMap<String, String>) -> ExamResult {
    let mut wrong = vec![];
    let mut scores: Vec<SectionScore> = cert.sections.iter().map(|s| SectionScore { name: s.name.clone(), critical: s.critical, correct: 0, total: 0 }).collect();
    for it in items {
        let ans = answers.get(it.id()).map(String::as_str).unwrap_or("");
        let parts: Vec<&str> = it.id().split('#').collect();
        let lesson = b.lessons.get(parts[0]);
        let step = lesson.and_then(|l| parts.get(1).and_then(|s| s.parse::<usize>().ok()).and_then(|i| l.steps.get(i)));
        let ok = match (it, step) {
            (ExamItem::Drill { .. }, Some(Step::Drill { problems, .. })) => {
                let p = parts.get(2).and_then(|k| k.parse::<usize>().ok()).and_then(|k| problems.get(k));
                match (p, parse_num(ans)) {
                    (Some(p), Some(x)) => (x - p.answer).abs() <= p.tol + 1e-9 * p.answer.abs().max(1.0),
                    _ => false,
                }
            }
            (ExamItem::Quiz { .. }, Some(Step::Quiz { questions })) => {
                let q = parts.get(2).and_then(|k| k.parse::<usize>().ok()).and_then(|k| questions.get(k));
                matches!((q, ans.parse::<usize>()), (Some(q), Ok(a)) if q.answer == a)
            }
            (ExamItem::Assignment { .. }, Some(Step::Assignment { file, checks, .. })) => {
                !ans.trim().is_empty() && grade(tools, &lesson.unwrap().lang, file, ans, checks, &[]).ok
            }
            _ => false,
        };
        let sec = match it {
            ExamItem::Drill { section, .. } | ExamItem::Quiz { section, .. } | ExamItem::Assignment { section, .. } => section,
        };
        if let Some(s) = scores.iter_mut().find(|s| &s.name == sec) {
            s.total += 1;
            if ok {
                s.correct += 1;
            }
        }
        if !ok {
            wrong.push(it.id().to_string());
        }
    }
    let total: usize = scores.iter().map(|s| s.total).sum();
    let correct: usize = scores.iter().map(|s| s.correct).sum();
    let score = if total == 0 { 0.0 } else { (correct as f64) * 100.0 / total as f64 };
    let mut reasons = vec![];
    if score + 1e-9 < cert.pass {
        reasons.push(format!("Overall {score:.1}% is below the required {}%.", cert.pass));
    }
    for s in scores.iter().filter(|s| s.critical && s.total > 0) {
        let pct = s.correct as f64 * 100.0 / s.total as f64;
        if pct + 1e-9 < cert.critical_min {
            reasons.push(format!("{}: {pct:.1}% is below the required {}% for a critical section.", s.name, cert.critical_min));
        }
    }
    ExamResult { passed: reasons.is_empty(), score, sections: scores, wrong, reasons }
}

pub fn seed() -> u64 {
    std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).map(|d| d.as_nanos() as u64).unwrap_or(0x9E37_79B9_7F4A_7C15)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn parses_typed_numbers() {
        assert_eq!(parse_num("1,200"), Some(1200.0));
        assert_eq!(parse_num("-3/4"), Some(-0.75));
        assert_eq!(parse_num("2.5e3"), Some(2500.0));
        assert_eq!(parse_num("1/0"), None);
        assert_eq!(parse_num("abc"), None);
    }

    #[test]
    fn exam_on_real_content_grades_correct_answers_as_correct() {
        let root = std::path::PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../../academy-content");
        let b = Bundle::load(&root).unwrap();
        let cert = b.certifications.iter().find(|c| c.id == "math-foundation").unwrap();
        let items = exam_draw(&b, cert, 12345);
        assert_eq!(items.len(), cert.sections.iter().map(|s| s.count).sum::<usize>());
        // Answer every drill and quiz item correctly from the content; leave programs blank.
        let mut answers = HashMap::new();
        for it in &items {
            let parts: Vec<&str> = it.id().split('#').collect();
            let l = &b.lessons[parts[0]];
            match &l.steps[parts[1].parse::<usize>().unwrap()] {
                Step::Drill { problems, .. } => { answers.insert(it.id().to_string(), problems[parts[2].parse::<usize>().unwrap()].answer.to_string()); }
                Step::Quiz { questions } => { answers.insert(it.id().to_string(), questions[parts[2].parse::<usize>().unwrap()].answer.to_string()); }
                _ => {}
            }
        }
        let r = exam_grade(&b, &Tools::with_svl(None), cert, &items, &answers);
        let calc = r.sections.iter().find(|s| s.name.starts_with("No-calculator")).unwrap();
        assert_eq!((calc.correct, calc.total), (20, 20));
        let progs = r.sections.iter().find(|s| s.name == "Computational labs").unwrap();
        assert_eq!(progs.correct, 0, "blank programs never pass");
        assert!(!r.passed, "a critical section at 0% must fail the exam");
    }

    #[test]
    fn shuffle_is_a_permutation() {
        let mut v: Vec<u32> = (0..50).collect();
        Rng(42).shuffle(&mut v);
        let mut s = v.clone();
        s.sort();
        assert_eq!(s, (0..50).collect::<Vec<_>>());
        assert_ne!(v, s);
    }
}

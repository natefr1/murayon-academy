//! Progress in SQLite (~/.murayon-academy/academy.db). Rows for lessons that no
//! longer exist are kept, never deleted, so a content update can't erase progress.

use std::collections::BTreeMap;
use std::path::Path;

use rusqlite::{params, Connection};
use serde::Serialize;

pub struct Store {
    db: Connection,
}

#[derive(Debug, Clone, Serialize, Default)]
#[serde(rename_all = "camelCase")]
pub struct LessonProgress {
    pub lesson: String,
    /// Step the learner was last on.
    pub pos: usize,
    /// Top-level steps finished.
    pub done: Vec<usize>,
    /// Type-along sub-steps finished, as "step.sub".
    pub subs: Vec<String>,
    /// Steps where "Show me" or hints were used.
    pub assisted: Vec<usize>,
    pub seen: i64,
    /// Set when the lesson was passed through a module challenge instead of being worked through.
    pub tested_out: bool,
}

/// One answered trainer problem (mental maths, code tracing, estimation).
#[derive(Debug, Clone, Serialize, Default)]
#[serde(rename_all = "camelCase")]
pub struct SkillStats {
    pub skill: String,
    /// Current level (1-based) for adaptive difficulty.
    pub level: i64,
    pub attempts: i64,
    /// Accuracy over the last 20 attempts at any level (current performance).
    pub recent_correct: i64,
    pub recent_total: i64,
    /// Median milliseconds of the last 20 correct answers.
    pub median_ms: i64,
    pub last_at: i64,
    /// Accuracy on attempts made at least 7 days after the skill was first practised (retention).
    pub retention_correct: i64,
    pub retention_total: i64,
}

fn now() -> i64 {
    std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).map(|d| d.as_millis() as i64).unwrap_or(0)
}

impl Store {
    pub fn open(path: &Path) -> rusqlite::Result<Store> {
        if let Some(p) = path.parent() {
            let _ = std::fs::create_dir_all(p);
        }
        let db = Connection::open(path)?;
        db.execute_batch(
            "PRAGMA journal_mode=WAL;
             CREATE TABLE IF NOT EXISTS pos (lesson TEXT PRIMARY KEY, step INTEGER NOT NULL, at INTEGER NOT NULL);
             CREATE TABLE IF NOT EXISTS done (lesson TEXT NOT NULL, step INTEGER NOT NULL, sub INTEGER NOT NULL DEFAULT -1,
                 tries INTEGER NOT NULL DEFAULT 0, assisted INTEGER NOT NULL DEFAULT 0, at INTEGER NOT NULL,
                 PRIMARY KEY (lesson, step, sub));
             CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT NOT NULL);
             CREATE TABLE IF NOT EXISTS attempt (id INTEGER PRIMARY KEY, skill TEXT NOT NULL, level INTEGER NOT NULL,
                 ok INTEGER NOT NULL, ms INTEGER NOT NULL, at INTEGER NOT NULL);
             CREATE INDEX IF NOT EXISTS attempt_skill ON attempt (skill, at);
             CREATE TABLE IF NOT EXISTS tested_out (lesson TEXT PRIMARY KEY, module TEXT NOT NULL, at INTEGER NOT NULL);",
        )?;
        Ok(Store { db })
    }

    pub fn set_pos(&self, lesson: &str, step: usize) -> rusqlite::Result<()> {
        self.db.execute("INSERT INTO pos (lesson, step, at) VALUES (?1, ?2, ?3) ON CONFLICT(lesson) DO UPDATE SET step = excluded.step, at = excluded.at", params![lesson, step as i64, now()])?;
        Ok(())
    }

    /// Marks a step (or a type-along sub-step) finished. Never un-finishes; assisted sticks once set.
    pub fn complete(&self, lesson: &str, step: usize, sub: Option<usize>, tries: u32, assisted: bool) -> rusqlite::Result<()> {
        self.db.execute(
            "INSERT INTO done (lesson, step, sub, tries, assisted, at) VALUES (?1, ?2, ?3, ?4, ?5, ?6)
             ON CONFLICT(lesson, step, sub) DO UPDATE SET tries = done.tries + excluded.tries, assisted = MAX(done.assisted, excluded.assisted)",
            params![lesson, step as i64, sub.map(|s| s as i64).unwrap_or(-1), tries, assisted as i64, now()],
        )?;
        Ok(())
    }

    pub fn progress(&self) -> rusqlite::Result<Vec<LessonProgress>> {
        let mut map: BTreeMap<String, LessonProgress> = BTreeMap::new();
        let mut q = self.db.prepare("SELECT lesson, step, at FROM pos")?;
        for r in q.query_map([], |r| Ok((r.get::<_, String>(0)?, r.get::<_, i64>(1)?, r.get::<_, i64>(2)?)))? {
            let (l, s, at) = r?;
            let e = map.entry(l.clone()).or_insert_with(|| LessonProgress { lesson: l, ..Default::default() });
            e.pos = s as usize;
            e.seen = at;
        }
        let mut q = self.db.prepare("SELECT lesson, step, sub, assisted FROM done ORDER BY step, sub")?;
        for r in q.query_map([], |r| Ok((r.get::<_, String>(0)?, r.get::<_, i64>(1)?, r.get::<_, i64>(2)?, r.get::<_, i64>(3)?)))? {
            let (l, s, sub, a) = r?;
            let e = map.entry(l.clone()).or_insert_with(|| LessonProgress { lesson: l, ..Default::default() });
            if sub < 0 {
                e.done.push(s as usize);
                if a != 0 {
                    e.assisted.push(s as usize);
                }
            } else {
                e.subs.push(format!("{s}.{sub}"));
            }
        }
        let mut q = self.db.prepare("SELECT lesson, at FROM tested_out")?;
        for r in q.query_map([], |r| Ok((r.get::<_, String>(0)?, r.get::<_, i64>(1)?)))? {
            let (l, at) = r?;
            let e = map.entry(l.clone()).or_insert_with(|| LessonProgress { lesson: l, seen: at, ..Default::default() });
            e.tested_out = true;
        }
        Ok(map.into_values().collect())
    }

    pub fn get(&self, k: &str) -> Option<String> {
        self.db.query_row("SELECT v FROM kv WHERE k = ?1", params![k], |r| r.get(0)).ok()
    }

    pub fn set(&self, k: &str, v: &str) -> rusqlite::Result<()> {
        self.db.execute("INSERT INTO kv (k, v) VALUES (?1, ?2) ON CONFLICT(k) DO UPDATE SET v = excluded.v", params![k, v])?;
        Ok(())
    }

    /// Records that every lesson in `lessons` was passed by challenging `module`.
    pub fn test_out(&self, module: &str, lessons: &[String]) -> rusqlite::Result<()> {
        let t = now();
        for l in lessons {
            self.db.execute("INSERT INTO tested_out (lesson, module, at) VALUES (?1, ?2, ?3) ON CONFLICT(lesson) DO NOTHING", params![l, module, t])?;
        }
        Ok(())
    }

    pub fn log_attempt(&self, skill: &str, level: i64, ok: bool, ms: i64) -> rusqlite::Result<()> {
        self.db.execute("INSERT INTO attempt (skill, level, ok, ms, at) VALUES (?1, ?2, ?3, ?4, ?5)", params![skill, level, ok as i64, ms, now()])?;
        Ok(())
    }

    /// Per-skill statistics, all computed from logged attempts so every number is traceable.
    /// Level rule: start at 1; go up after 9 of the last 10 at the current level are correct;
    /// go down after 4 of the last 10 at the current level are wrong.
    pub fn skill_stats(&self) -> rusqlite::Result<Vec<SkillStats>> {
        let mut by: BTreeMap<String, Vec<(i64, bool, i64, i64)>> = BTreeMap::new();
        let mut q = self.db.prepare("SELECT skill, level, ok, ms, at FROM attempt ORDER BY at, id")?;
        for r in q.query_map([], |r| Ok((r.get::<_, String>(0)?, r.get::<_, i64>(1)?, r.get::<_, i64>(2)? != 0, r.get::<_, i64>(3)?, r.get::<_, i64>(4)?)))? {
            let (s, lv, ok, ms, at) = r?;
            by.entry(s).or_default().push((lv, ok, ms, at));
        }
        Ok(by.into_iter().map(|(skill, a)| stats_for(skill, &a)).collect())
    }
}

const WEEK_MS: i64 = 7 * 24 * 3600 * 1000;

fn stats_for(skill: String, a: &[(i64, bool, i64, i64)]) -> SkillStats {
    let recent: Vec<_> = a.iter().rev().take(20).collect();
    let mut fast: Vec<i64> = recent.iter().filter(|x| x.1).map(|x| x.2).collect();
    fast.sort_unstable();
    let first = a.first().map(|x| x.3).unwrap_or(0);
    let late: Vec<_> = a.iter().filter(|x| x.3 - first >= WEEK_MS).collect();
    // Replay the level rule over the whole history.
    let mut level = 1i64;
    let mut window: Vec<bool> = vec![];
    for x in a {
        if x.0 != level {
            continue;
        }
        window.push(x.1);
        if window.len() > 10 {
            window.remove(0);
        }
        let right = window.iter().filter(|b| **b).count();
        if window.len() == 10 && right >= 9 {
            level += 1;
            window.clear();
        } else if window.len() - right >= 4 && level > 1 {
            level -= 1;
            window.clear();
        }
    }
    SkillStats {
        skill,
        level,
        attempts: a.len() as i64,
        recent_correct: recent.iter().filter(|x| x.1).count() as i64,
        recent_total: recent.len() as i64,
        median_ms: if fast.is_empty() { 0 } else { fast[fast.len() / 2] },
        last_at: a.last().map(|x| x.3).unwrap_or(0),
        retention_correct: late.iter().filter(|x| x.1).count() as i64,
        retention_total: late.len() as i64,
    }
}

#[cfg(test)]
mod skill_tests {
    use super::*;

    #[test]
    fn levels_up_after_nine_of_ten_and_down_after_four_misses() {
        let mut a: Vec<(i64, bool, i64, i64)> = (0..10).map(|i| (1, i != 3, 2000, i)).collect();
        assert_eq!(stats_for("add".into(), &a).level, 2);
        a.extend((0..4).map(|i| (2, false, 3000, 20 + i)));
        let s = stats_for("add".into(), &a);
        assert_eq!(s.level, 1);
        assert_eq!(s.recent_total, 14);
        assert_eq!(s.recent_correct, 9);
        assert_eq!(s.median_ms, 2000);
    }

    #[test]
    fn tested_out_lessons_show_in_progress() {
        let dir = tempfile::tempdir().unwrap();
        let s = Store::open(&dir.path().join("b.db")).unwrap();
        s.test_out("py-m01", &["py-m01-l01".into(), "py-m01-l02".into()]).unwrap();
        s.log_attempt("mul", 1, true, 1500).unwrap();
        let p = s.progress().unwrap();
        assert_eq!(p.len(), 2);
        assert!(p.iter().all(|x| x.tested_out));
        assert_eq!(s.skill_stats().unwrap()[0].attempts, 1);
    }
}


#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn keeps_progress_and_never_unfinishes() {
        let dir = tempfile::tempdir().unwrap();
        let s = Store::open(&dir.path().join("a.db")).unwrap();
        s.set_pos("gone-lesson", 3).unwrap();
        s.complete("gone-lesson", 0, None, 1, false).unwrap();
        s.complete("gone-lesson", 0, None, 2, true).unwrap();
        s.complete("gone-lesson", 5, Some(1), 1, false).unwrap();
        let s2 = Store::open(&dir.path().join("a.db")).unwrap();
        let p = s2.progress().unwrap();
        assert_eq!(p.len(), 1);
        assert_eq!(p[0].pos, 3);
        assert_eq!(p[0].done, vec![0]);
        assert_eq!(p[0].assisted, vec![0]);
        assert_eq!(p[0].subs, vec!["5.1".to_string()]);
    }
}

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
             CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT NOT NULL);",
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
        Ok(map.into_values().collect())
    }

    pub fn get(&self, k: &str) -> Option<String> {
        self.db.query_row("SELECT v FROM kv WHERE k = ?1", params![k], |r| r.get(0)).ok()
    }

    pub fn set(&self, k: &str, v: &str) -> rusqlite::Result<()> {
        self.db.execute("INSERT INTO kv (k, v) VALUES (?1, ?2) ON CONFLICT(k) DO UPDATE SET v = excluded.v", params![k, v])?;
        Ok(())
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

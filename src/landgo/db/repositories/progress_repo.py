from datetime import datetime


class ProgressRepository:
    def __init__(self, db):
        self.db = db

    def record_answer(self, word_id: int, correct: bool) -> None:
        conn = self.db.connect()
        now = datetime.utcnow().isoformat()
        conn.execute(
            """INSERT INTO user_progress
                   (word_id, correct_count, error_count, last_reviewed, status)
               VALUES (?, ?, ?, ?, 'new')
               ON CONFLICT(word_id) DO UPDATE SET
                   correct_count = correct_count + ?,
                   error_count   = error_count   + ?,
                   last_reviewed = ?""",
            (word_id,
             1 if correct else 0, 0 if correct else 1, now,
             1 if correct else 0, 0 if correct else 1, now)
        )
        self._update_status(conn, word_id)
        conn.commit()

    def _update_status(self, conn, word_id: int) -> None:
        row = conn.execute(
            "SELECT correct_count, error_count FROM user_progress WHERE word_id = ?",
            (word_id,)
        ).fetchone()
        if row is None:
            return
        if row["correct_count"] >= 3 and row["error_count"] == 0:
            status = "mastered"
        elif row["correct_count"] > 0:
            status = "learning"
        else:
            status = "new"
        conn.execute(
            "UPDATE user_progress SET status = ? WHERE word_id = ?",
            (status, word_id)
        )

    def save_test_result(self, topic_id: int, duration: int,
                         total: int, correct: int) -> None:
        self.db.connect().execute(
            """INSERT INTO test_result
                   (topic_id, date, duration_sec, total_questions, correct_answers)
               VALUES (?, ?, ?, ?, ?)""",
            (topic_id, datetime.utcnow().isoformat(), duration, total, correct)
        )
        self.db.connect().commit()

    def get_stats(self) -> dict:
        conn = self.db.connect()
        total = conn.execute("SELECT COUNT(*) FROM dictionary").fetchone()[0]
        mastered = conn.execute(
            "SELECT COUNT(*) FROM user_progress WHERE status = 'mastered'"
        ).fetchone()[0]
        learning = conn.execute(
            "SELECT COUNT(*) FROM user_progress WHERE status = 'learning'"
        ).fetchone()[0]
        tests = conn.execute(
            "SELECT COUNT(*), AVG(correct_answers * 100.0 / total_questions) FROM test_result"
        ).fetchone()
        return {
            "total": total,
            "mastered": mastered,
            "learning": learning,
            "new": total - mastered - learning,
            "tests_count": tests[0] or 0,
            "avg_score": round(tests[1] or 0, 1),
        }

class DictionaryRepository:
    def __init__(self, db):
        self.db = db

    def get_topics(self) -> list:
        return self.db.connect().execute(
            "SELECT * FROM topic ORDER BY name"
        ).fetchall()

    def get_by_topic(self, topic_id: int) -> list:
        return self.db.connect().execute(
            """SELECT d.*, t.name AS topic_name
               FROM dictionary d JOIN topic t ON t.id = d.topic_id
               WHERE d.topic_id = ? ORDER BY d.word""",
            (topic_id,)
        ).fetchall()

    def search(self, query: str) -> list:
        p = f"%{query}%"
        return self.db.connect().execute(
            """SELECT d.*, t.name AS topic_name
               FROM dictionary d JOIN topic t ON t.id = d.topic_id
               WHERE d.word LIKE ? OR d.translation LIKE ?
               ORDER BY d.word""",
            (p, p)
        ).fetchall()

    def get_for_test(self, topic_id: int, limit: int = 8) -> list:
        return self.db.connect().execute(
            """SELECT d.* FROM dictionary d
               LEFT JOIN user_progress p ON p.word_id = d.id
               WHERE d.topic_id = ?
               ORDER BY COALESCE(p.correct_count, 0) ASC, RANDOM()
               LIMIT ?""",
            (topic_id, limit)
        ).fetchall()

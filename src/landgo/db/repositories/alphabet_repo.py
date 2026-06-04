class AlphabetRepository:
    def __init__(self, db):
        self.db = db

    def get_all(self) -> list:
        return self.db.connect().execute(
            "SELECT * FROM alphabet ORDER BY id"
        ).fetchall()

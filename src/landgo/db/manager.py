import sqlite3
from pathlib import Path


class DatabaseManager:
    _instance = None

    def __init__(self, db_path: str = None):
        # Автоматическое вычисление безопасного пути
        base_dir = Path(__file__).parent.parent
        
        # Если путь не передан или он относительный — привязываем его к директории ресурсов приложения
        if not db_path:
            self.db_path = base_dir / "resources" / "landgo.db"
        else:
            p = Path(db_path)
            if not p.is_absolute():
                self.db_path = base_dir / "resources" / p.name
            else:
                self.db_path = p

        # Гарантируем физическое существование целевой папки на устройстве
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = None

    @classmethod
    def get_instance(cls, db_path: str = None) -> "DatabaseManager":
        if cls._instance is None:
            cls._instance = cls(db_path)
        return cls._instance

    def connect(self) -> sqlite3.Connection:
        if self._conn is None:
            # Преобразуем Path в строку для совместимости со старыми версиями sqlite3
            self._conn = sqlite3.connect(str(self.db_path))
            self._conn.row_factory = sqlite3.Row
            self._conn.execute("PRAGMA foreign_keys = ON")
            self._init_schema()
        return self._conn

    def _init_schema(self) -> None:
        base = Path(__file__).parent
        with open(base / "schema.sql", encoding="utf-8") as f:
            self._conn.executescript(f.read())
            
        # Корректная проверка заполнения базы через безопасное обращение к Row
        cur = self._conn.execute("SELECT COUNT(*) FROM topic")
        row = cur.fetchone()
        
        if row and row[0] == 0:
            with open(base / "seed.sql", encoding="utf-8") as f:
                self._conn.executescript(f.read())
        self._conn.commit()

    def close(self) -> None:
        if self._conn:
            self._conn.close()
            self._conn = None
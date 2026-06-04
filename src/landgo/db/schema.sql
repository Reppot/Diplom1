CREATE TABLE IF NOT EXISTS alphabet (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    symbol          TEXT    NOT NULL,
    transliteration TEXT    NOT NULL,
    description     TEXT,
    audio_path      TEXT
);

CREATE TABLE IF NOT EXISTS topic (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT    NOT NULL UNIQUE,
    icon      TEXT
);

CREATE TABLE IF NOT EXISTS dictionary (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    word            TEXT    NOT NULL,
    translation     TEXT    NOT NULL,
    transliteration TEXT    NOT NULL,
    grammar         TEXT,
    topic_id        INTEGER NOT NULL,
    FOREIGN KEY (topic_id) REFERENCES topic(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS user_progress (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    word_id       INTEGER NOT NULL UNIQUE,
    correct_count INTEGER NOT NULL DEFAULT 0,
    error_count   INTEGER NOT NULL DEFAULT 0,
    last_reviewed TEXT,
    status        TEXT    NOT NULL DEFAULT 'new',
    FOREIGN KEY (word_id) REFERENCES dictionary(id) ON DELETE CASCADE,
    -- Исправленный синтаксис ограничения CHECK (добавлены внешние скобки)
    CHECK (status IN ('new', 'learning', 'mastered'))
);

CREATE TABLE IF NOT EXISTS test_result (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    topic_id         INTEGER NOT NULL,
    date             TEXT    NOT NULL,
    duration_sec     INTEGER NOT NULL,
    total_questions  INTEGER NOT NULL,
    correct_answers  INTEGER NOT NULL,
    FOREIGN KEY (topic_id) REFERENCES topic(id)
);

CREATE INDEX IF NOT EXISTS idx_dict_topic      ON dictionary(topic_id);
CREATE INDEX IF NOT EXISTS idx_progress_word   ON user_progress(word_id);
CREATE INDEX IF NOT EXISTS idx_progress_status ON user_progress(status);
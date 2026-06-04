INSERT OR IGNORE INTO topic (name, icon) VALUES ('Природа',     '🌿');
INSERT OR IGNORE INTO topic (name, icon) VALUES ('Семья',       '👨‍👩‍👧');
INSERT OR IGNORE INTO topic (name, icon) VALUES ('Числа',       '🔢');
INSERT OR IGNORE INTO topic (name, icon) VALUES ('Животные',    '🐾');
INSERT OR IGNORE INTO topic (name, icon) VALUES ('Тело',        '🫀');
INSERT OR IGNORE INTO topic (name, icon) VALUES ('Приветствия', '👋');

INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('А а', 'a',   'как русское А, открытый передний гласный');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('В в', 'v',   'губно-зубной звонкий');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('Г г', 'g',   'звонкий заднеязычный');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('Й й', 'j',   'как английское Y');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('К к', 'k',   'глухой заднеязычный');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('Л л', 'l',   'боковой сонорный');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('М м', 'm',   'губной сонорный');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('Н н', 'n',   'переднеязычный сонорный');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('О о', 'o',   'как русское О');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('П п', 'p',   'глухой губной');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('Р р', 'r',   'дрожащий переднеязычный');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('С с', 's',   'глухой свистящий');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('Т т', 't',   'глухой переднеязычный');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('У у', 'u',   'как русское У');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('Х х', 'x',   'фрикативный заднеязычный');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('Ы ы', 'y',   'задний гласный, нет аналога в русском');
INSERT OR IGNORE INTO alphabet (symbol, transliteration, description) VALUES ('Э э', 'e',   'передний средний гласный');

-- Природа
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('нымылан',  'река',     'nymylan',    'сущ.', (SELECT id FROM topic WHERE name='Природа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('вапам',    'море',     'vapam',      'сущ.', (SELECT id FROM topic WHERE name='Природа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ынпыначг', 'тайга',    'ynpynachg',  'сущ.', (SELECT id FROM topic WHERE name='Природа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('кылвы',    'солнце',   'kylvy',      'сущ.', (SELECT id FROM topic WHERE name='Природа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ытлен',    'ветер',    'ytlen',      'сущ.', (SELECT id FROM topic WHERE name='Природа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('вэем',     'гора',     'veem',       'сущ.', (SELECT id FROM topic WHERE name='Природа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('нывым',    'снег',     'nyvym',      'сущ.', (SELECT id FROM topic WHERE name='Природа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ынпыл',    'лес',      'ynpyl',      'сущ.', (SELECT id FROM topic WHERE name='Природа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ляёл',     'небо',     'lyayol',     'сущ.', (SELECT id FROM topic WHERE name='Природа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('нутэнут',  'земля',    'nutenut',    'сущ.', (SELECT id FROM topic WHERE name='Природа'));

-- Семья
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ана',      'мать',     'ana',        'сущ.', (SELECT id FROM topic WHERE name='Семья'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ама',      'отец',     'ama',        'сущ.', (SELECT id FROM topic WHERE name='Семья'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('нымытык',  'ребёнок',  'nymytyk',    'сущ.', (SELECT id FROM topic WHERE name='Семья'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('мэмыл',    'бабушка',  'memyl',      'сущ.', (SELECT id FROM topic WHERE name='Семья'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('гымгым',   'дедушка',  'gymgym',     'сущ.', (SELECT id FROM topic WHERE name='Семья'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('вэтгав',   'брат',     'vetgav',     'сущ.', (SELECT id FROM topic WHERE name='Семья'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('нымэй',    'сестра',   'nymey',      'сущ.', (SELECT id FROM topic WHERE name='Семья'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ытлыгын',  'сын',      'ytlygyn',    'сущ.', (SELECT id FROM topic WHERE name='Семья'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('гытгын',   'дочь',     'gytgyn',     'сущ.', (SELECT id FROM topic WHERE name='Семья'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('тымлыт',   'муж',      'tymlyt',     'сущ.', (SELECT id FROM topic WHERE name='Семья'));

-- Числа
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('инэн',          'один',   'inen',             'числ.', (SELECT id FROM topic WHERE name='Числа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('мытлыган',      'два',    'mytlygan',         'числ.', (SELECT id FROM topic WHERE name='Числа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('нырак',         'три',    'nyrak',            'числ.', (SELECT id FROM topic WHERE name='Числа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('нырак инэн',    'четыре', 'nyrak inen',       'числ.', (SELECT id FROM topic WHERE name='Числа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('мылыган',       'пять',   'mylygan',          'числ.', (SELECT id FROM topic WHERE name='Числа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ынпын инэн',    'шесть',  'ynpyn inen',       'числ.', (SELECT id FROM topic WHERE name='Числа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ынпын мытлыган','семь',   'ynpyn mytlygan',   'числ.', (SELECT id FROM topic WHERE name='Числа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ынпын нырак',   'восемь', 'ynpyn nyrak',      'числ.', (SELECT id FROM topic WHERE name='Числа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('мынгыткэн',     'десять', 'myngytkyen',       'числ.', (SELECT id FROM topic WHERE name='Числа'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('гынан',         'двадцать','gynan',           'числ.', (SELECT id FROM topic WHERE name='Числа'));

-- Животные
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('кочко',    'медведь',  'kochko',     'сущ.', (SELECT id FROM topic WHERE name='Животные'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('кытан',    'олень',    'kytan',      'сущ.', (SELECT id FROM topic WHERE name='Животные'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('инэлвыл',  'волк',     'inelvyl',    'сущ.', (SELECT id FROM topic WHERE name='Животные'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('нымылак',  'рыба',     'nymylak',    'сущ.', (SELECT id FROM topic WHERE name='Животные'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ымык',     'птица',    'ymyk',       'сущ.', (SELECT id FROM topic WHERE name='Животные'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('чавча',    'собака',   'chavcha',    'сущ.', (SELECT id FROM topic WHERE name='Животные'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('кэлэ',     'лиса',     'kele',       'сущ.', (SELECT id FROM topic WHERE name='Животные'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('тилтил',   'заяц',     'tiltil',     'сущ.', (SELECT id FROM topic WHERE name='Животные'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('налал',    'орёл',     'nalal',      'сущ.', (SELECT id FROM topic WHERE name='Животные'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('нывычг',   'нерпа',    'nyvychg',    'сущ.', (SELECT id FROM topic WHERE name='Животные'));

-- Тело
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('лымлы',    'голова',   'lymly',      'сущ.', (SELECT id FROM topic WHERE name='Тело'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('сынат',    'глаз',     'synat',      'сущ.', (SELECT id FROM topic WHERE name='Тело'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('мытылы',   'ухо',      'mytyli',     'сущ.', (SELECT id FROM topic WHERE name='Тело'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('нылхыл',   'нос',      'nylkhyl',    'сущ.', (SELECT id FROM topic WHERE name='Тело'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('кэмнэ',    'рот',      'kemne',      'сущ.', (SELECT id FROM topic WHERE name='Тело'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ытлым',    'рука',     'ytlym',      'сущ.', (SELECT id FROM topic WHERE name='Тело'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('гынгын',   'нога',     'gyngyn',     'сущ.', (SELECT id FROM topic WHERE name='Тело'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ымым',     'сердце',   'ymym',       'сущ.', (SELECT id FROM topic WHERE name='Тело'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('вэлвэл',   'зуб',      'velvil',     'сущ.', (SELECT id FROM topic WHERE name='Тело'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ытхытх',   'спина',    'ytkhytk',    'сущ.', (SELECT id FROM topic WHERE name='Тело'));

-- Приветствия
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('етто',       'привет',         'etto',        'межд.',   (SELECT id FROM topic WHERE name='Приветствия'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ымынэт',     'спасибо',        'mynet',       'межд.',   (SELECT id FROM topic WHERE name='Приветствия'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('мынэмык',    'до свидания',    'mynemyk',     'межд.',   (SELECT id FROM topic WHERE name='Приветствия'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('гымнин',     'я',              'gymnin',      'мест.',   (SELECT id FROM topic WHERE name='Приветствия'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('гыт',        'ты',             'gyt',         'мест.',   (SELECT id FROM topic WHERE name='Приветствия'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ымынэ',      'да',             'ymyne',       'частица', (SELECT id FROM topic WHERE name='Приветствия'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('ылын',       'нет',            'ylyn',        'частица', (SELECT id FROM topic WHERE name='Приветствия'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('мылёт',      'хорошо',         'mylyot',      'нареч.',  (SELECT id FROM topic WHERE name='Приветствия'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('пыкирэтык',  'пожалуйста',     'pykireytk',   'межд.',   (SELECT id FROM topic WHERE name='Приветствия'));
INSERT OR IGNORE INTO dictionary (word, translation, transliteration, grammar, topic_id) VALUES ('нымылан ынпыл','домой в лес',  'nymylan ynpyl','фраза',  (SELECT id FROM topic WHERE name='Приветствия'));

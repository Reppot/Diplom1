import toga
from toga.style.pack import COLUMN, ROW, Pack
from landgo.screens.theme import (C, lbl, box, btn, divider,
                                   spacer, topic_bg, topic_light, TOPIC_STYLE)
from landgo.db.repositories.dictionary_repo import DictionaryRepository
from landgo.screens.alphabet_screen import _header


class DictionaryScreen:
    def __init__(self, app):
        self.app = app
        self.repo = DictionaryRepository(app.db)
        self._all = []
        self._list_box = None
        self._count_lbl = None

    def build(self) -> toga.Box:
        root = box(COLUMN, bg=C.GRAY_100, flex=1)
        root.add(_header(self.app, "📚  Словарь"))

        # Поиск
        search_wrap = box(ROW, bg=C.WHITE, pad=(10, 16))
        self._search = toga.TextInput(
            placeholder="Поиск по-русски или по-корякски...",
            on_change=self._on_search,
            style=Pack(flex=1, font_size=14,
                       background_color=C.WHITE)
        )
        search_wrap.add(self._search)
        root.add(search_wrap)
        root.add(divider(C.GRAY_300))

        # Фильтр тем
        topics = self.repo.get_topics()
        chip_row = box(ROW, bg=C.GRAY_100, pad=(8, 12))
        chip_row.add(btn("Все",
                          lambda w: self._load_all(),
                          bg=C.INDIGO_700, color=C.WHITE,
                          size=12, pad=(6, 10)))
        chip_row.add(spacer(4, C.GRAY_100))

        for t in topics:
            color = topic_bg(t["name"])
            chip_row.add(btn(
                f"{t['icon'] or ''}  {t['name']}",
                lambda w, tid=t["id"]: self._load_topic(tid),
                bg=color, color=C.WHITE, size=12, pad=(6, 10)
            ))
            chip_row.add(spacer(4, C.GRAY_100))

        chip_scroll = toga.ScrollContainer(
            content=chip_row,
            horizontal=True, vertical=False,
            style=Pack(height=46, background_color=C.GRAY_100)
        )
        root.add(chip_scroll)

        # Счётчик
        meta_row = box(ROW, bg=C.GRAY_100, pad=(4, 16, 2, 16))
        self._count_lbl = lbl("", 11, color=C.GRAY_500, bg=C.GRAY_100)
        meta_row.add(self._count_lbl)
        root.add(meta_row)
        root.add(divider(C.GRAY_300))

        # Список слов
        self._list_box = box(COLUMN, bg=C.GRAY_100)
        scroll = toga.ScrollContainer(
            content=self._list_box,
            style=Pack(flex=1)
        )
        root.add(scroll)
        self._load_all()
        return root

    def _load_all(self):
        words = []
        for t in self.repo.get_topics():
            words.extend(self.repo.get_by_topic(t["id"]))
        self._all = words
        self._render(words)

    def _load_topic(self, tid):
        words = self.repo.get_by_topic(tid)
        self._all = words
        self._render(words)

    def _on_search(self, widget):
        q = widget.value.strip()
        self._render(self.repo.search(q) if len(q) >= 2 else self._all)

    def _render(self, words):
        for c in list(self._list_box.children):
            self._list_box.remove(c)

        self._count_lbl.text = f"Найдено: {len(words)} слов"

        if not words:
            empty = box(COLUMN, bg=C.GRAY_100, pad=(40, 20))
            empty.add(lbl("Ничего не найдено", 16,
                          color=C.GRAY_500, bg=C.GRAY_100,
                          align="center"))
            self._list_box.add(empty)
            return

        for i, row in enumerate(words):
            # КРИТИЧЕСКИ ВАЖНО: Превращаем строку Row в обычный словарь.
            # Теперь методы .get() работают без ошибок, а если какого-то поля 
            # (например, topic_name) нет в запросе, приложение не упадет, а вернет пустую строку!
            w = dict(row)
            
            bg = C.WHITE if i % 2 == 0 else C.GRAY_50
            
            # Безопасно получаем имя темы из словаря
            topic_name = w.get("topic_name", "")
            t_bg  = topic_bg(topic_name)
            t_light = topic_light(topic_name)

            card = box(ROW, bg=bg, pad=(0, 0, 0, 0))

            # Цветная полоска слева (тема)
            accent = box(COLUMN, bg=t_bg, width=5)
            card.add(accent)

            # Тело карточки
            body = box(ROW, bg=bg, pad=(12, 14), flex=1)

            # Левая часть: слово + транслит
            left = box(COLUMN, bg=bg, flex=1)
            left.add(lbl(w["word"], 17, bold=True,
                         color=C.GRAY_950, bg=bg))
            left.add(lbl(
                f"[{w['transliteration']}]" +
                (f"  {w['grammar']}" if w.get("grammar") else ""),
                11, color=C.GRAY_500, bg=bg
            ))
            body.add(left)

            # Правая часть: перевод + тема
            right = box(COLUMN, bg=bg, width=140)
            right.add(lbl(w["translation"], 15, bold=True,
                          color=t_bg, bg=bg))
            right.add(lbl(topic_name, 11, color=C.GRAY_500, bg=bg))
            body.add(right)

            card.add(body)
            self._list_box.add(card)
            self._list_box.add(divider(C.GRAY_300))

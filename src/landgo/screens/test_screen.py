import toga
import random
import time
from toga.style.pack import COLUMN, ROW, Pack
from landgo.screens.theme import C, lbl, box, btn, divider, spacer, topic_bg
from landgo.db.repositories.dictionary_repo import DictionaryRepository
from landgo.db.repositories.progress_repo import ProgressRepository
from landgo.screens.alphabet_screen import _header


class TestMenuScreen:
    def __init__(self, app):
        self.app = app
        self.repo = DictionaryRepository(app.db)

    def build(self) -> toga.Box:
        root = box(COLUMN, bg=C.GRAY_100, flex=1)
        root.add(_header(self.app, "✏️  Выберите тему для теста"))

        tip = box(COLUMN, bg=C.AMBER_100, pad=(10, 16))
        tip.add(lbl("8 вопросов · 4 варианта ответа · результат в конце",
                     12, color=C.AMBER_600, bg=C.AMBER_100))
        root.add(tip)
        root.add(spacer(12, C.GRAY_100))

        lbl_sec = box(COLUMN, bg=C.GRAY_100, pad=(0, 20, 6, 20))
        lbl_sec.add(lbl("ТЕМЫ", 11, bold=True, color=C.GRAY_500,
                         bg=C.GRAY_100))
        root.add(lbl_sec)

        topics = self.repo.get_topics()
        cards = box(COLUMN, bg=C.GRAY_100, pad=(0, 16))
        for t in topics:
            count  = len(self.repo.get_by_topic(t["id"]))
            color  = topic_bg(t["name"])
            card   = box(COLUMN, bg=C.GRAY_100, pad=(0, 0, 10, 0))
            b = toga.Button(
                f"{t['icon'] or ''}  {t['name']}  ·  {count} слов",
                on_press=lambda w, tid=t["id"], tn=t["name"]:
                    self.app.show_test(tid, tn),
                style=Pack(flex=1, font_size=16, font_weight="bold",
                           padding=16,
                           background_color=color,
                           color=C.WHITE)
            )
            card.add(b)
            cards.add(card)
        root.add(cards)
        return root


class TestScreen:
    def __init__(self, app, topic_id, topic_name):
        self.app        = app
        self.topic_id   = topic_id
        self.topic_name = topic_name
        self.d_repo     = DictionaryRepository(app.db)
        self.p_repo     = ProgressRepository(app.db)
        self._words     = []
        self._idx       = 0
        self._correct   = 0
        self._t0        = 0
        self._answered  = False
        self._color     = topic_bg(topic_name)

    def build(self) -> toga.Box:
        words = self.d_repo.get_for_test(self.topic_id, limit=8)
        if len(words) < 2:
            root = box(COLUMN, bg=C.GRAY_100, pad=24)
            root.add(lbl("Недостаточно слов в теме (нужно хотя бы 2).",
                          15, color=C.GRAY_700, bg=C.GRAY_100))
            root.add(spacer(16, C.GRAY_100))
            root.add(btn("← Назад", lambda w: self.app.show_test_menu(),
                          bg=C.INDIGO_700, color=C.WHITE, size=14, pad=(12, 0)))
            return root

        self._words   = list(words)
        self._idx     = 0
        self._correct = 0
        self._t0      = time.time()
        self._outer   = box(COLUMN, bg=C.GRAY_100, flex=1)
        self._render()
        return self._outer

    def _render(self):
        for c in list(self._outer.children):
            self._outer.remove(c)
        self._answered = False

        w     = self._words[self._idx]
        total = len(self._words)
        color = self._color

        # Шапка с прогрессом
        header = box(COLUMN, bg=C.INDIGO_900, pad=(0, 0, 0, 0))
        stripe = box(ROW, bg=color, height=4)
        header.add(stripe)

        h_inner = box(ROW, bg=C.INDIGO_900, pad=(12, 16))
        h_inner.add(btn("← Выйти",
                         lambda w: self.app.show_test_menu(),
                         bg=C.INDIGO_700, color=C.WHITE,
                         size=12, pad=(6, 10)))
        h_inner.add(spacer(8, C.INDIGO_900))
        h_inner.add(lbl(self.topic_name, 15, bold=True,
                         color=C.WHITE, bg=C.INDIGO_900, flex=1))
        h_inner.add(lbl(f"{self._idx + 1} / {total}",
                         13, color="#A5B4FC", bg=C.INDIGO_900))
        header.add(h_inner)

        # Прогресс-полоска
        bar_row = box(ROW, bg=C.INDIGO_900, pad=(0, 16, 10, 16))
        done_w  = round((self._idx / total) * 100)
        done_box = toga.Box(style=Pack(
            height=6, flex=done_w if done_w > 0 else 0,
            background_color=color
        ))
        rest_box = toga.Box(style=Pack(
            height=6, flex=(100 - done_w) if done_w < 100 else 0,
            background_color="#2D2D6B"
        ))
        bar_row.add(done_box, rest_box)
        header.add(bar_row)
        self._outer.add(header)

        # Карточка с вопросом
        q_card = box(COLUMN, bg=C.WHITE, pad=(32, 24))
        q_card.add(lbl("ПЕРЕВЕДИТЕ СЛОВО", 10, bold=True,
                         color=C.GRAY_500, bg=C.WHITE,
                         align="center", pad=(0, 0, 12, 0)))
        q_card.add(lbl(w["word"], 36, bold=True,
                         color=color, bg=C.WHITE,
                         align="center"))
        q_card.add(spacer(6, C.WHITE))
        q_card.add(lbl(f"[{w['transliteration']}]",
                         15, color=C.GRAY_500, bg=C.WHITE,
                         align="center"))
        self._outer.add(q_card)
        self._outer.add(divider(C.GRAY_300))

        # Варианты ответа
        other = [x for x in self._words if x["id"] != w["id"]]
        opts  = [w] + random.sample(other, min(3, len(other)))
        random.shuffle(opts)

        opts_box = box(COLUMN, bg=C.GRAY_100, pad=(12, 16))
        for opt in opts:
            is_ok = (opt["id"] == w["id"])
            b = toga.Button(
                opt["translation"],
                on_press=lambda wg, ok=is_ok, wid=w["id"]:
                    self._answer(ok, wid),
                style=Pack(
                    font_size=17, font_weight="bold",
                    padding=14, padding_bottom=0,
                    background_color=C.WHITE,
                    color=C.GRAY_700
                )
            )
            opts_box.add(b)
            opts_box.add(spacer(10, C.GRAY_100))

        self._outer.add(opts_box)

        # Фидбэк
        self._fb = lbl("", 15, bold=True, color=C.SUCCESS,
                         bg=C.GRAY_100, align="center",
                         pad=(4, 16))
        self._outer.add(self._fb)

        # Кнопка «Далее»
        self._next_btn = toga.Button(
            "Следующий  →",
            on_press=lambda wg: self._next(),
            style=Pack(font_size=15, font_weight="bold",
                       padding=14,
                       background_color=C.GRAY_300,
                       color=C.WHITE)
        )
        self._next_btn.enabled = False
        n_wrap = box(COLUMN, bg=C.GRAY_100, pad=(0, 16, 16, 16))
        n_wrap.add(self._next_btn)
        self._outer.add(n_wrap)

    def _answer(self, correct, word_id):
        if self._answered:
            return
        self._answered = True
        self.p_repo.record_answer(word_id, correct)
        if correct:
            self._correct += 1
            self._fb.text  = "✓  Верно!"
            self._fb.style.color = C.SUCCESS
        else:
            right = self._words[self._idx]
            self._fb.text  = f"✗  Правильно: {right['translation']}"
            self._fb.style.color = C.DANGER
        self._next_btn.enabled = True
        self._next_btn.style.background_color = self._color

    def _next(self):
        self._idx += 1
        if self._idx >= len(self._words):
            self._results()
        else:
            self._render()

    def _results(self):
        dur   = int(time.time() - self._t0)
        total = len(self._words)
        self.p_repo.save_test_result(
            self.topic_id, dur, total, self._correct)

        for c in list(self._outer.children):
            self._outer.remove(c)

        pct = round(self._correct * 100 / total)
        if pct >= 80:   emoji, msg, color = "🏆", "Отлично!",             C.SUCCESS
        elif pct >= 60: emoji, msg, color = "👍", "Хороший результат!",   C.AMBER_600
        elif pct >= 40: emoji, msg, color = "📖", "Продолжайте учиться!", C.INDIGO_500
        else:           emoji, msg, color = "💪", "Не сдавайтесь!",       C.DANGER

        # Hero результата
        hero = box(COLUMN, bg=color, pad=(36, 24))
        hero.add(lbl(emoji, 52, color=color, bg=color, align="center"))
        hero.add(spacer(4, color))
        hero.add(lbl(msg, 22, bold=True, color=C.WHITE,
                      bg=color, align="center"))
        self._outer.add(hero)

        # Детали
        det = box(COLUMN, bg=C.WHITE, pad=(24, 24))
        det.add(lbl(f"{pct}%", 52, bold=True,
                     color=color, bg=C.WHITE, align="center"))
        det.add(lbl(f"{self._correct} из {total} правильных",
                     16, color=C.GRAY_700, bg=C.WHITE, align="center",
                     pad=(0, 0, 4, 0)))
        det.add(divider(C.GRAY_300))
        det.add(spacer(8, C.WHITE))
        det.add(lbl(f"Время: {dur // 60}:{dur % 60:02d}",
                     14, color=C.GRAY_500, bg=C.WHITE, align="center"))
        self._outer.add(det)

        # Кнопки
        btns = box(COLUMN, bg=C.GRAY_100, pad=(16, 16))
        btns.add(toga.Button(
            "🔄  Пройти ещё раз",
            on_press=lambda w: self.app.show_test(
                self.topic_id, self.topic_name),
            style=Pack(font_size=16, font_weight="bold",
                       padding=14,
                       background_color=color, color=C.WHITE)
        ))
        btns.add(spacer(10, C.GRAY_100))
        btns.add(toga.Button(
            "← Выбор темы",
            on_press=lambda w: self.app.show_test_menu(),
            style=Pack(font_size=14, padding=12,
                       background_color=C.INDIGO_700, color=C.WHITE)
        ))
        self._outer.add(btns)

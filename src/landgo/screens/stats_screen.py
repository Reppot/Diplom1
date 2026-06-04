import toga
from toga.style.pack import COLUMN, ROW, Pack
from landgo.screens.theme import C, lbl, box, btn, divider, spacer
from landgo.db.repositories.progress_repo import ProgressRepository
from landgo.screens.alphabet_screen import _header


class StatsScreen:
    def __init__(self, app):
        self.app  = app
        self.repo = ProgressRepository(app.db)

    def build(self) -> toga.Box:
        root = box(COLUMN, bg=C.GRAY_100, flex=1)
        root.add(_header(self.app, "📊  Прогресс обучения"))

        s     = self.repo.get_stats()
        total = s["total"] or 1
        pct   = round(s["mastered"] * 100 / total)

        # ── Hero: большой процент ──────────────────────────────────
        hero = box(COLUMN, bg=C.INDIGO_900, pad=(28, 24))
        hero.add(lbl(f"{pct}%", 58, bold=True,
                      color=C.AMBER_400, bg=C.INDIGO_900,
                      align="center"))
        hero.add(lbl("слов освоено из словаря",
                      13, color="#A5B4FC",
                      bg=C.INDIGO_900, align="center"))
        hero.add(spacer(14, C.INDIGO_900))

        # Горизонтальная полоска прогресса
        bar_row = box(ROW, bg=C.INDIGO_900)
        bar_fill = round(pct * 100 / 100)
        done = toga.Box(style=Pack(
            height=10, flex=pct if pct > 0 else 0,
            background_color=C.SUCCESS
        ))
        rest = toga.Box(style=Pack(
            height=10, flex=(100 - pct) if pct < 100 else 0,
            background_color="#2D2D6B"
        ))
        bar_row.add(done, rest)
        hero.add(bar_row)
        root.add(hero)

        # ── Три метрики ───────────────────────────────────────────
        metrics = box(ROW, bg=C.WHITE, pad=(0, 0, 0, 0))
        for label, value, color in [
            ("Освоено",    str(s["mastered"]),  C.SUCCESS),
            ("Учится",     str(s["learning"]),  C.WARNING),
            ("Новых",      str(s["new"]),        C.INFO),
        ]:
            col = box(COLUMN, bg=C.WHITE, flex=1, pad=(16, 0))
            col.add(lbl(value, 28, bold=True,
                         color=color, bg=C.WHITE, align="center"))
            col.add(lbl(label, 11, color=C.GRAY_500,
                         bg=C.WHITE, align="center"))
            metrics.add(col)
            if label != "Новых":
                metrics.add(box(COLUMN, bg=C.GRAY_300, width=1))
        root.add(metrics)
        root.add(divider(C.GRAY_300))
        root.add(spacer(12, C.GRAY_100))

        # ── Детальные строки статусов ──────────────────────────────
        sec = box(COLUMN, bg=C.GRAY_100, pad=(0, 20, 6, 20))
        sec.add(lbl("ДЕТАЛИ", 11, bold=True,
                     color=C.GRAY_500, bg=C.GRAY_100))
        root.add(sec)

        status_rows = [
            ("🏆", "Освоено",    s["mastered"], C.SUCCESS,  C.SUCCESS_BG),
            ("📖", "В изучении", s["learning"], C.WARNING,  C.WARNING_BG),
            ("🆕", "Новые",      s["new"],       C.INFO,     C.INFO_BG),
        ]
        cards = box(COLUMN, bg=C.GRAY_100, pad=(0, 16))
        for emoji, label, count, color, bg in status_rows:
            row_pct = round(count * 100 / total)
            row_bar_fill = round(row_pct * 20 / 100)

            card = box(COLUMN, bg=C.WHITE, pad=(14, 16))

            top = box(ROW, bg=C.WHITE)
            top.add(lbl(f"{emoji}  {label}", 14, bold=True,
                         color=color, bg=C.WHITE, flex=1))
            top.add(lbl(f"{count} слов", 14, bold=True,
                         color=C.GRAY_700, bg=C.WHITE))
            card.add(top)

            card.add(spacer(6, C.WHITE))

            # Мини прогресс-бар
            mini = box(ROW, bg=C.WHITE)
            mini_done = toga.Box(style=Pack(
                height=5, flex=row_pct if row_pct > 0 else 0,
                background_color=color
            ))
            mini_rest = toga.Box(style=Pack(
                height=5, flex=(100 - row_pct) if row_pct < 100 else 0,
                background_color=C.GRAY_300
            ))
            mini.add(mini_done, mini_rest)
            card.add(mini)
            card.add(spacer(4, C.WHITE))
            card.add(lbl(f"{row_pct}% от всего словаря",
                          11, color=C.GRAY_500, bg=C.WHITE))

            cards.add(card)
            cards.add(spacer(8, C.GRAY_100))

        root.add(cards)

        # ── Статистика тестов ──────────────────────────────────────
        sec2 = box(COLUMN, bg=C.GRAY_100, pad=(4, 20, 6, 20))
        sec2.add(lbl("ТЕСТИРОВАНИЕ", 11, bold=True,
                      color=C.GRAY_500, bg=C.GRAY_100))
        root.add(sec2)

        test_card = box(COLUMN, bg=C.WHITE,
                         pad=(16, 16))
        test_row = box(ROW, bg=C.WHITE)
        for label, value, color in [
            ("Тестов пройдено", str(s["tests_count"]), C.INDIGO_500),
            ("Средний балл",    f"{s['avg_score']}%",  C.SUCCESS),
        ]:
            col = box(COLUMN, bg=C.WHITE, flex=1)
            col.add(lbl(value, 24, bold=True,
                         color=color, bg=C.WHITE, align="center"))
            col.add(lbl(label, 11, color=C.GRAY_500,
                         bg=C.WHITE, align="center"))
            test_row.add(col)
        test_card.add(test_row)
        wrap = box(COLUMN, bg=C.GRAY_100, pad=(0, 16, 0, 16))
        wrap.add(test_card)
        root.add(wrap)

        # ── Кнопка сброса ─────────────────────────────────────────
        danger_wrap = box(COLUMN, bg=C.GRAY_100,
                           pad=(4, 16, 20, 16))
        danger_wrap.add(toga.Button(
            "🔄  Сбросить весь прогресс",
            on_press=self._reset,
            style=Pack(font_size=13, padding=12,
                       background_color=C.DANGER,
                       color=C.WHITE)
        ))
        root.add(danger_wrap)

        scroll = toga.ScrollContainer(
            content=root, style=Pack(flex=1)
        )
        outer = box(COLUMN, bg=C.GRAY_100, flex=1)
        outer.add(scroll)
        return outer

    def _reset(self, widget):
        conn = self.app.db.connect()
        conn.execute("DELETE FROM user_progress")
        conn.execute("DELETE FROM test_result")
        conn.commit()
        self.app.show_stats()

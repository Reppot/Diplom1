import toga
from toga.style.pack import COLUMN, ROW, Pack
from landgo.screens.theme import C, lbl, box, btn, divider, spacer, topic_bg
from landgo.db.repositories.progress_repo import ProgressRepository


class HomeScreen:
    def __init__(self, app):
        self.app = app

    def build(self) -> toga.Box:
        root = box(COLUMN, bg=C.GRAY_100, flex=1)

        # ── Hero-шапка ────────────────────────────────────────────
        hero = box(COLUMN, bg=C.INDIGO_900,
                   pad=(0, 0, 0, 0))

        # Декоративная полоска сверху
        stripe = box(ROW, bg=C.AMBER_400, height=4)
        hero.add(stripe)

        hero_inner = box(COLUMN, bg=C.INDIGO_900, pad=(28, 24, 20, 24))
        hero_inner.add(lbl("LandGo", 38, bold=True,
                           color=C.WHITE, bg=C.INDIGO_900,
                           align="center"))
        hero_inner.add(spacer(4, C.INDIGO_900))
        hero_inner.add(lbl("Языки малых народов России",
                           14, color="#A5B4FC",
                           bg=C.INDIGO_900, align="center"))
        hero_inner.add(spacer(16, C.INDIGO_900))

        # Строка прогресса
        try:
            s = ProgressRepository(self.app.db).get_stats()
            mastered = s["mastered"]
            total    = s["total"]
            pct      = round(mastered * 100 / total) if total else 0
            bar_fill = round(pct * 20 / 100)
            bar = "━" * bar_fill + "╌" * (20 - bar_fill)
            prog_text = f"Прогресс: {mastered}/{total} слов  {pct}%"
        except Exception:
            bar = "╌" * 20
            prog_text = "Начните изучение прямо сейчас"

        prog_row = box(COLUMN, bg="#111133", pad=(10, 16))
        prog_row.add(lbl(prog_text, 12, color="#A5B4FC",
                         bg="#111133", pad=(0, 0, 4, 0)))
        prog_row.add(lbl(bar, 11, color=C.AMBER_400, bg="#111133"))

        hero.add(hero_inner)
        hero.add(prog_row)
        root.add(hero)

        # ── Секция меню ───────────────────────────────────────────
        root.add(spacer(12, C.GRAY_100))

        section_lbl = box(COLUMN, bg=C.GRAY_100, pad=(0, 20, 6, 20))
        section_lbl.add(lbl("РАЗДЕЛЫ", 11, bold=True,
                             color=C.GRAY_500, bg=C.GRAY_100))
        root.add(section_lbl)

        menu_items = [
            ("📖", "Алфавит",
             "Символы и произношение", C.NATURE,
             "20 символов", self.app.show_alphabet),
            ("📚", "Словарь",
             "Все слова с переводом",  C.INDIGO_700,
             "60 слов · 6 тем", self.app.show_dictionary),
            ("✏️", "Тест",
             "Проверка знаний",        C.FAMILY,
             "8 вопросов · 4 варианта", self.app.show_test_menu),
            ("📊", "Прогресс",
             "Статистика обучения",    C.NUMBERS,
             "Статусы · Тесты", self.app.show_stats),
        ]

        cards_box = box(COLUMN, bg=C.GRAY_100, pad=(0, 16))
        for icon, title, subtitle, color, meta, handler in menu_items:
            card = self._menu_card(icon, title, subtitle,
                                   color, meta, handler)
            cards_box.add(card)
            cards_box.add(spacer(8, C.GRAY_100))

        root.add(cards_box)

        # ── Подвал ────────────────────────────────────────────────
        root.add(spacer(4, C.GRAY_100))
        foot = box(COLUMN, bg=C.GRAY_100, pad=(0, 20, 16, 20))
        foot.add(lbl("Корякский язык  ·  Камчатка  ·  ДГТУ 2025",
                     11, color=C.GRAY_500, bg=C.GRAY_100,
                     align="center"))
        root.add(foot)
        return root

    def _menu_card(self, icon, title, subtitle, color, meta, handler):
        card = toga.Button(
            f"{icon}  {title}  —  {subtitle}",
            on_press=lambda w, h=handler: h(),
            style=Pack(
                flex=1, font_size=16, font_weight="bold",
                padding=18,
                background_color=color,
                color=C.WHITE
            )
        )
        return card

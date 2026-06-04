import toga
from toga.style.pack import COLUMN, ROW, Pack
from landgo.screens.theme import C, lbl, box, btn, divider, spacer
from landgo.db.repositories.alphabet_repo import AlphabetRepository


def _header(app, title):
    h = box(COLUMN, bg=C.INDIGO_900, pad=(0, 0, 0, 0))
    stripe = box(ROW, bg=C.AMBER_400, height=4)
    h.add(stripe)
    inner = box(ROW, bg=C.INDIGO_900, pad=(14, 16))
    inner.add(btn("← Назад",
                  lambda w: app.show_home(),
                  bg=C.INDIGO_700, color=C.WHITE,
                  size=13, pad=(8, 12)))
    inner.add(spacer(8, C.INDIGO_900))
    inner.add(lbl(title, 18, bold=True,
                  color=C.WHITE, bg=C.INDIGO_900, flex=1))
    h.add(inner)
    return h


class AlphabetScreen:
    def __init__(self, app):
        self.app = app
        self.repo = AlphabetRepository(app.db)

    def build(self) -> toga.Box:
        root = box(COLUMN, bg=C.GRAY_100, flex=1)
        root.add(_header(self.app, "📖  Алфавит корякского языка"))

        # Подсказка
        tip = box(COLUMN, bg=C.INDIGO_100, pad=(10, 16))
        tip.add(lbl("Корякский алфавит — 20 символов на кириллической основе "
                    "с уникальными звуками языка Камчатки.",
                    12, color=C.INDIGO_500, bg=C.INDIGO_100))
        root.add(tip)
        root.add(spacer(8, C.GRAY_100))

        # Шапка таблицы
        col_hdr = box(ROW, bg=C.INDIGO_700, pad=(8, 16))
        col_hdr.add(lbl("Символ", 12, bold=True,
                         color=C.WHITE, bg=C.INDIGO_700, width=80))
        col_hdr.add(lbl("[Транслит.]", 12, bold=True,
                         color=C.WHITE, bg=C.INDIGO_700, width=90))
        col_hdr.add(lbl("Описание произношения", 12, bold=True,
                         color=C.WHITE, bg=C.INDIGO_700, flex=1))
        root.add(col_hdr)

        # Список
        records = self.repo.get_all()
        list_box = box(COLUMN, bg=C.GRAY_100)

        for i, rec in enumerate(records):
            bg  = C.WHITE if i % 2 == 0 else C.GRAY_50
            row = box(ROW, bg=bg, pad=(12, 16))

            # Символ с цветным акцентом
            sym_col = box(COLUMN, bg=bg, width=80)
            sym_col.add(lbl(rec["symbol"], 20, bold=True,
                             color=C.INDIGO_500, bg=bg))
            row.add(sym_col)

            # Транслитерация
            tr_col = box(COLUMN, bg=bg, width=90)
            tr_col.add(lbl(f"[{rec['transliteration']}]",
                           13, color=C.AMBER_600, bg=bg, bold=True))
            row.add(tr_col)

            # Описание
            desc_col = box(COLUMN, bg=bg, flex=1)
            desc_col.add(lbl(rec["description"] or "—",
                              12, color=C.GRAY_500, bg=bg))
            row.add(desc_col)

            list_box.add(row)
            list_box.add(divider(C.GRAY_300))

        scroll = toga.ScrollContainer(content=list_box,
                                       style=Pack(flex=1))
        root.add(scroll)
        return root

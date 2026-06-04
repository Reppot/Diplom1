# ── Дизайн-система LandGo v3 ─────────────────────────────────────────────────
# Стиль: современный нативный, вдохновлён традиционными узорами коренных народов
# Цвета: глубокий индиго + тёплый янтарь + нейтральные серые

class C:
    # ── Основная палитра ──────────────────────────────────────────────────────
    INDIGO_900 = "#1A1A3E"   # фон шапок, глубокий синий
    INDIGO_700 = "#2D2D6B"   # кнопки навигации
    INDIGO_500 = "#4A4AAF"   # акцент
    INDIGO_100 = "#E8E8F8"   # светлый фон акцент

    AMBER_600  = "#D97706"   # тёплый основной акцент
    AMBER_400  = "#FBBF24"   # светлый акцент, иконки
    AMBER_100  = "#FEF3C7"   # подложки предупреждений

    # ── Нейтральные ───────────────────────────────────────────────────────────
    GRAY_950   = "#0F0F1A"   # самый тёмный текст
    GRAY_700   = "#374151"   # основной текст
    GRAY_500   = "#6B7280"   # вторичный текст
    GRAY_300   = "#D1D5DB"   # разделители
    GRAY_100   = "#F3F4F6"   # фон страницы
    GRAY_50    = "#F9FAFB"   # карточки на сером фоне

    WHITE      = "#FFFFFF"
    BLACK      = "#000000"

    # ── Семантические ─────────────────────────────────────────────────────────
    SUCCESS    = "#059669"   # освоено
    SUCCESS_BG = "#D1FAE5"
    WARNING    = "#D97706"   # в изучении
    WARNING_BG = "#FEF3C7"
    INFO       = "#2563EB"   # новые
    INFO_BG    = "#DBEAFE"
    DANGER     = "#DC2626"   # ошибка
    DANGER_BG  = "#FEE2E2"

    # ── Темы словаря ──────────────────────────────────────────────────────────
    NATURE    = "#065F46"   # природа — лесной зелёный
    FAMILY    = "#7C2D12"   # семья — тёмный терракот
    NUMBERS   = "#1E3A8A"   # числа — тёмно-синий
    ANIMALS   = "#4C1D95"   # животные — тёмный фиолет
    BODY      = "#881337"   # тело — бордо
    GREETINGS = "#78350F"   # приветствия — шоколадный


# Цвета карточек тем (фон, текст)
TOPIC_STYLE = {
    "Природа":     (C.NATURE,    C.WHITE, "#D1FAE5"),
    "Семья":       (C.FAMILY,    C.WHITE, "#FEE2E2"),
    "Числа":       (C.NUMBERS,   C.WHITE, "#DBEAFE"),
    "Животные":    (C.ANIMALS,   C.WHITE, "#EDE9FE"),
    "Тело":        (C.BODY,      C.WHITE, "#FFE4E6"),
    "Приветствия": (C.GREETINGS, C.WHITE, "#FEF3C7"),
}

def topic_bg(name: str) -> str:
    return TOPIC_STYLE.get(name, (C.INDIGO_500, C.WHITE, C.INDIGO_100))[0]

def topic_light(name: str) -> str:
    return TOPIC_STYLE.get(name, (C.INDIGO_500, C.WHITE, C.INDIGO_100))[2]


# ── Общие хелперы стилей ──────────────────────────────────────────────────────
from toga.style.pack import COLUMN, ROW, Pack
import toga

def lbl(text, size=14, bold=False, color=None, bg=None,
        align=None, pad=None, flex=None, width=None):
    """Shorthand для Label."""
    kw = dict(font_size=size)
    if bold:   kw["font_weight"] = "bold"
    if color:  kw["color"] = color
    if bg:     kw["background_color"] = bg
    if align:  kw["text_align"] = align
    if pad is not None:
        if isinstance(pad, int):
            kw["padding"] = pad
        elif isinstance(pad, tuple):
            kw["padding"] = pad
    if flex is not None:  kw["flex"] = flex
    if width is not None: kw["width"] = width
    return toga.Label(text, style=Pack(**kw))

def box(direction=COLUMN, bg=None, pad=None, flex=None,
        width=None, height=None, align=None):
    kw = dict(direction=direction)
    if bg:    kw["background_color"] = bg
    if flex is not None: kw["flex"] = flex
    if width: kw["width"] = width
    if height: kw["height"] = height
    if align: kw["alignment"] = align
    if pad is not None:
        if isinstance(pad, int):
            kw["padding"] = pad
        elif isinstance(pad, tuple):
            kw["padding"] = pad
    return toga.Box(style=Pack(**kw))

def btn(text, handler, bg=C.INDIGO_700, color=C.WHITE,
        size=14, bold=False, pad=None, flex=None, width=None):
    kw = dict(font_size=size, background_color=bg, color=color)
    if bold: kw["font_weight"] = "bold"
    if flex is not None: kw["flex"] = flex
    if width: kw["width"] = width
    if pad is not None:
        if isinstance(pad, int):
            kw["padding"] = pad
        elif isinstance(pad, tuple):
            kw["padding"] = pad
    return toga.Button(text, on_press=handler, style=Pack(**kw))

def divider(bg=C.GRAY_300):
    return toga.Box(style=Pack(height=1, background_color=bg))

def spacer(h=8, bg=C.GRAY_100):
    return toga.Box(style=Pack(height=h, background_color=bg))

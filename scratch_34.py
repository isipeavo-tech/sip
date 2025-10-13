import pyglet
from pyglet import shapes
import os
from pyglet import image

LEVELS = [

    [
        {
            "text": "В каком из перечисленных устройств использованы автоколебания?",
            "options": ["Механические часы", "Рессоры автомобиля", "Колебательный контур радиоприемника",
                        "Груз на пружине"],
            "answer_index": 0,
        },
        {
            "text": "Явление электромагнитной индукции послужило основой для создания…?",
            "options": ["Транзистора", "Генератора электрического тока", "Лазера", "Электромагнита"],
            "answer_index": 1,
        },
        {
            "text": "Самолет делает мертвую петлю. В нижней точке траектории сила,прижимающая летчика к сиденью в 5 раз больше силы тяжести. В верхней точке траектории летчик испытывает состояние невесомости. Во сколько раз скорость самолета в нижней точке больше, чем в верхней?",
            "options": ["3", "2", "5", "4"],
            "answer_index": 1,
        },
        {
            "text": "ЭДС электромагнитной индукции определяется:",
            "options": ["Величиной магнитного поля", "Скоростью изменения величины магнитного потока",
                        "величиной магнитного потока", "Ни одной из перечисленных величин"],
            "answer_index": 1,
        },
        {
            "text": "Как изменится период обращения заряженной частица в однородном магнитном поле при уменьшении ее скорости в 2 раза? Релятивистскими эффектами пренебрегайте.",
            "options": ["Увеличится в 2 раза", "Уменьшится в 2 раза", "Не измениться", "Увеличиться в 4 раза"],
            "answer_index": 2,
        },
    ],

    [
        {
            "text": "Со слова какой части речи формулируется цель работы?",
            "options": ["Наречие", "Глагол", "Существительное", "Прилагательное"],
            "answer_index": 1,
        },
        {
            "text": "Выберите лишнее. Типы проектов по продолжительности",
            "options": ["Годичные", "Краткосрочные", "Смешанные", "Мини-проекты"],
            "answer_index": 2,
        },
        {
            "text": "Выберите лишнее. Виды проектов по доминирующей роли обучающихся",
            "options": ["Ролевой", "Поисковый", "Информационный", "Творческий"],
            "answer_index": 1,
        },
        {
            "text": "Выберите лишнее. Типы проектов по содержанию?",
            "options": ["Индивидуальный", "Монопредметный", "Деятельности", "Метапредметный"],
            "answer_index": 0,
        },
        {
            "text": "Выберите лишнее. Типы проектов по продолжительности",
            "options": ["Краткосрочный", "Смешанный", "Годичный", "Мини-проекты"],
            "answer_index": 1,
        },
    ],

    [
        {
            "text": "В каком слове пишется приставка при...?",
            "options": ["Пр...обрести", "Пр...одолеть", "Пр...вать", "Пр...следовать"],
            "answer_index": 0,
        },
        {
            "text": "В каком слове пишется нн?",
            "options": ["Деревян...ый", "Ветрян...ый", "Серебрян...ый", "Стеклян...ый"],
            "answer_index": 2,
        },
        {
            "text": "В каком слове пишется приставка пре...?",
            "options": ["Пр...бывать", "Пр...увеличивать", "Пр...клеить", "Пр...открыть"],
            "answer_index": 1,
        },
        {
            "text": "В каком слове пишется слитно приставка не?",
            "options": ["не(?)громкая", "не(?)взлюбил", "Не(?)смотрит", "Не(?)друг"],
            "answer_index": 1,
        },
        {
            "text": "В каком слове пишется а?",
            "options": ["Р...стительность", "Пол...жить", "Изл...гать", "Предл...ать"],
            "answer_index": 3,
        },
    ],

    [
        {
            "text": "Когда был основан РЭУ имени Г.В. Плеханова?",
            "options": ["1228", "1892", "2001", "1337"],
            "answer_index": 1,
        },
        {
            "text": "Кто основал РЭУ имени Г.В. Плеханова?",
            "options": ["А.С.Вишняков", "А.Г.Лукашенко", "Г.В.Плеханов", "М.С.Большаков"],
            "answer_index": 0,
        },
        {
            "text": "Когда был основан МПТ имени Г.В. Плеханова?",
            "options": ["1940", "2001", "1852", "2010"],
            "answer_index": 0,
        },
        {
            "text": "Кто из известных личностей учился в МПТ?",
            "options": ["Ю.Гагарин", "Х.Нурмагомедов", "А.Овечкин", "П.Прилучный"],
            "answer_index": 1,
        },
        {
            "text": "Самый популярный факультет в РЭУ имени Г.В. Плеханова?",
            "options": ["Экономика и управление", "Программирование", "Юриспруденция", "Грифиндор"],
            "answer_index": 0,
        },
    ],
]

LEVEL_TITLES = [
    "Физика",
    "ОПД",
    "Русский",
    "Комиссия",
]

WINDOW_WIDTH = 1920
WINDOW_HEIGHT = 1080
PADDING = 24
OPTION_HEIGHT = 60
OPTION_SPACING = 16

# Typography and color configuration
FONT_FAMILY_TITLE = 'Arial Black'
FONT_FAMILY_TEXT = 'Arial Black'
FONT_FAMILY_BUTTON = 'Arial Black'

COLOR_TITLE = (0, 0, 0, 255)
COLOR_TEXT = (0, 0, 0, 255)
COLOR_BUTTON_TEXT = (255, 255, 255, 255)

BUTTON_COLOR_DEFAULT = (50, 80, 140)
BUTTON_COLOR_HOVER = (70, 110, 180)
BUTTON_COLOR_CORRECT = (40, 150, 80)
BUTTON_COLOR_WRONG = (170, 60, 60)


BACKGROUND_IMAGES = [
    "inpg.png",
    "run.png",
    "rin.png",
    "tun.png",
]

# Backgrounds for special screens
GAME_OVER_BACKGROUND = "loose.PNG"
VICTORY_BACKGROUND = "win.PNG"



window = pyglet.window.Window(width=WINDOW_WIDTH, height=WINDOW_HEIGHT, caption="Практическая работа по питону")
batch = pyglet.graphics.Batch()



animation = image.load_animation('vid3.gif')
anim_sprite = pyglet.sprite.Sprite(animation)

scale_x = WINDOW_WIDTH / anim_sprite.width
scale_y = WINDOW_HEIGHT / anim_sprite.height
scale = max(scale_x, scale_y)
anim_sprite.scale = scale

anim_sprite.x = (WINDOW_WIDTH - anim_sprite.width) // 2
anim_sprite.y = (WINDOW_HEIGHT - anim_sprite.height) // 2
gif_loaded = True
show_intro_gif = True

def wrap_text_to_lines(text: str, max_chars_per_line: int = 60) -> list[str]: #ж
    words = text.split()
    lines: list[str] = []
    current: list[str] = []
    for w in words:
        if sum(len(x) for x in current) + len(current) + len(w) <= max_chars_per_line:
            current.append(w)
        else:
            lines.append(" ".join(current) if current else w)
            current = [w]
    if current:
        lines.append(" ".join(current))
    return lines


class BackgroundManager:
    def __init__(self, batch=None):
        self.batch = batch
        self.current_background = None
        self.background_sprite = None
        self.backgrounds = []
        self.load_backgrounds()

    def load_backgrounds(self):
        self.backgrounds = []
        for i, bg_path in enumerate(BACKGROUND_IMAGES):
            try:
                img = pyglet.image.load(bg_path)
                scaled_image = self.scale_image_to_fit(img, WINDOW_WIDTH, WINDOW_HEIGHT)
                self.backgrounds.append(scaled_image)
            except Exception:
                fallback_image = self.create_colored_background(i)
                self.backgrounds.append(fallback_image)

    def create_colored_background(self, level_index):
        colors = [
            (30, 60, 120),
            (60, 120, 60),
            (120, 60, 120),
            (120, 80, 40),
        ]

        color = colors[level_index % len(colors)]
        image = pyglet.image.create(WINDOW_WIDTH, WINDOW_HEIGHT)
        pixels = []
        for _ in range(WINDOW_WIDTH * WINDOW_HEIGHT):
            pixels.extend([color[0], color[1], color[2], 255])  # RGBA
        image_data = image.get_image_data()
        image_data.set_data('RGBA', WINDOW_WIDTH * 4, bytes(pixels))
        return image

    def scale_image_to_fit(self, image, target_width, target_height):
        scale_x = target_width / image.width
        scale_y = target_height / image.height
        scale = max(scale_x, scale_y)
        scaled_width = int(image.width * scale)
        scaled_height = int(image.height * scale)
        scaled_image = image.get_texture().get_region(0, 0, image.width, image.height)
        scaled_image.width = scaled_width
        scaled_image.height = scaled_height

        return scaled_image #ж


    def set_background(self, level_index):
        if 0 <= level_index < len(self.backgrounds):
            self.current_background = level_index
            img = self.backgrounds[level_index]
            if self.background_sprite is None:
                self.background_sprite = pyglet.sprite.Sprite(
                    img,
                    batch=self.batch
                )
                self.background_sprite.group = pyglet.graphics.Group(0)
            else:
                self.background_sprite.image = img
            self.background_sprite.x = (WINDOW_WIDTH - self.background_sprite.width) // 2
            self.background_sprite.y = (WINDOW_HEIGHT - self.background_sprite.height) // 2

    def set_custom_background(self, image_path): #ж
        try:
            img = pyglet.image.load(image_path)
            scaled_image = self.scale_image_to_fit(img, WINDOW_WIDTH, WINDOW_HEIGHT)
        except Exception:
            scaled_image = self.create_colored_background(0)

        if self.background_sprite is None:
            self.background_sprite = pyglet.sprite.Sprite(
                scaled_image,
                batch=self.batch
            )
            self.background_sprite.group = pyglet.graphics.Group(0)
        else:
            self.background_sprite.image = scaled_image
        self.background_sprite.x = (WINDOW_WIDTH - self.background_sprite.width) // 2
        self.background_sprite.y = (WINDOW_HEIGHT - self.background_sprite.height) // 2 #ж

    def get_current_background(self):
        return self.background_sprite


class Button:
    def __init__(self, x: float, y: float, width: float, height: float, text: str, batch=None, group=None):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.is_hovered = False
        self.rect = shapes.Rectangle(x, y, width, height, color=BUTTON_COLOR_DEFAULT, batch=batch, group=group)
        self.label = pyglet.text.Label(
            text,
            font_size=16,
            font_name=FONT_FAMILY_BUTTON,
            x=x + width / 2,
            y=y + height / 2,
            anchor_x="center",
            anchor_y="center",
            color=COLOR_BUTTON_TEXT,
            batch=batch,
            group=group,
        )
    def set_text(self, text: str) -> None:
        self.text = text
        self.label.text = text
    def set_color(self, rgb: tuple[int, int, int]) -> None:
        self.rect.color = rgb
    def contains(self, px: float, py: float) -> bool:
        return self.x <= px <= self.x + self.width and self.y <= py <= self.y + self.height
class HealthBar:
    def __init__(self, x: float, y: float, width: float, height: float, max_health: int = 5,
                 batch=None, group=None):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.max_health = max_health
        self.current_health = max_health
        self.background = shapes.Rectangle(
            x, y, width, height,
            color=(100, 100, 100), batch=batch, group=group
        )
        self.health_bar = shapes.Rectangle(
            x, y, width, height,
            color=(0, 200, 0), batch=batch, group=group
        )
        self.border = shapes.BorderedRectangle(
            x, y, width, height,
            border=3,
            color=(255, 255, 255, 128),
            batch=batch, group=group
        )
        self.border.opacity = 128
    def decrease_health(self):
        if self.current_health > 0:
            self.current_health -= 1
            health_width = (self.current_health / self.max_health) * self.width
            self.health_bar.width = health_width

    def is_alive(self):
        return self.current_health > 0
class GameApp:
    def __init__(self) -> None:
        self.level_index = 0
        self.question_index = 0
        self.correct_count = 0
        self.state = "level_title"
        self.health_bar = None
        self.question_panel = None
        self.header_panel = None
        self.background_manager = BackgroundManager(batch=batch)
        self.background_group = pyglet.graphics.Group(0)  # Фон
        self.ui_group = pyglet.graphics.Group(1)  # Интерфейс
        self.text_group = pyglet.graphics.Group(2)  # Текст
        self.title_label = pyglet.text.Label(
            "",
            font_size=28,
            font_name=FONT_FAMILY_TITLE,
            x=PADDING,
            y=WINDOW_HEIGHT - PADDING - 30,
            anchor_x="left",
            anchor_y="top",
            color=COLOR_TITLE,
            batch=batch,
            group=self.text_group,
        )
        self.info_label = pyglet.text.Label(
            "",
            font_size=20,
            font_name=FONT_FAMILY_TEXT,
            x=PADDING,
            y=WINDOW_HEIGHT - PADDING,
            anchor_x="left",
            anchor_y="top",
            color=COLOR_TEXT,
            batch=batch,
            group=self.text_group,
        )
        self.question_labels: list[pyglet.text.Label] = []
        self.option_buttons: list[Button] = []
        self.continue_button = Button(
            x=WINDOW_WIDTH / 2 - 150,
            y=120,
            width=300,
            height=56,
            text="Продолжить",
            batch=batch,
            group=self.ui_group
        )
        self.restart_button = Button(
            x=WINDOW_WIDTH / 2 - 150,
            y=120,
            width=300,
            height=56,
            text="Играть снова",
            batch=batch,
            group=self.ui_group
        )
        self.build_level_title()

    def update_header_panel(self) -> None:
        if self.header_panel is not None:
            self.header_panel.delete()
            self.header_panel = None

        panel_padding = 10
        top_edge = max(self.info_label.y, self.title_label.y)
        bottom_edge = min(
            self.info_label.y - self.info_label.content_height,
            self.title_label.y - self.title_label.content_height,
        )
        text_width = max(self.info_label.content_width, self.title_label.content_width)

        panel_x = PADDING - panel_padding
        panel_y = bottom_edge - panel_padding
        panel_width = text_width + 2 * panel_padding
        panel_height = (top_edge - bottom_edge) + 2 * panel_padding

        self.header_panel = shapes.Rectangle(
            panel_x,
            panel_y,
            panel_width,
            panel_height,
            color=(255, 255, 255),
            batch=batch,
            group=self.ui_group,
        )

    def reset_question_ui(self) -> None:
        for lbl in self.question_labels:
            lbl.delete()
        self.question_labels.clear()
        self.option_buttons.clear()
        if self.question_panel is not None:
            self.question_panel.delete()
            self.question_panel = None
    def build_level_title(self) -> None:
        self.state = "level_title"
        self.reset_question_ui()
        level_name = LEVEL_TITLES[self.level_index] if self.level_index < len(
            LEVEL_TITLES) else f"Уровень {self.level_index + 1}"
        self.title_label.text = f"— {level_name} —"
        self.info_label.text = f"Уровень {self.level_index + 1} из {len(LEVELS)}. Нажмите 'Продолжить'."
        self.background_manager.set_background(self.level_index)
        self.continue_button.rect.opacity = 255
        self.continue_button.label.opacity = 255
        self.restart_button.rect.opacity = 0
        self.restart_button.label.opacity = 0
        self.update_header_panel()
        if self.level_index == 3:
            self.health_bar = HealthBar(
                x=WINDOW_WIDTH - 220,
                y=WINDOW_HEIGHT - 60,
                width=200,
                height=20,
                max_health=5,
                batch=batch,
                group=self.ui_group
            )

    def build_question(self) -> None:
        self.state = "question"
        self.reset_question_ui()
        current_level = LEVELS[self.level_index]
        q = current_level[self.question_index]
        self.continue_button.rect.opacity = 0
        self.continue_button.label.opacity = 0
        self.restart_button.rect.opacity = 0
        self.restart_button.label.opacity = 0
        self.title_label.text = f"Уровень {self.level_index + 1}: вопрос {self.question_index + 1}/5"
        self.info_label.text = f"Правильных ответов: {self.correct_count}"
        self.update_header_panel()
        lines = wrap_text_to_lines(q["text"], max_chars_per_line=70)

        num_options = len(q["options"]) if "options" in q else 4
        buttons_bottom_y = PADDING
        start_y = buttons_bottom_y + (num_options - 1) * (OPTION_HEIGHT + OPTION_SPACING)

        top_button_y = start_y
        text_bottom_y = top_button_y + OPTION_HEIGHT + 24
        top_y = text_bottom_y + (len(lines) - 1) * 26 if lines else text_bottom_y

        text_block_height = max(len(lines), 1) * 26
        panel_padding = 16
        panel_x = PADDING
        panel_width = WINDOW_WIDTH - 2 * PADDING
        panel_y = (top_y - text_block_height) - panel_padding
        panel_height = text_block_height + 2 * panel_padding
        self.question_panel = shapes.Rectangle(
            panel_x,
            panel_y,
            panel_width,
            panel_height,
            color=(255, 255, 255),
            batch=batch,
            group=self.ui_group
        )

        for i, line in enumerate(lines):
            lbl = pyglet.text.Label(
                line,
                font_name= FONT_FAMILY_TEXT,
                font_size= 22,
                color= COLOR_TEXT,
                x=PADDING,
                y=top_y - i * 26,
                anchor_x="left",
                anchor_y="center",
                batch=batch,
                group=self.text_group,
            )
            self.question_labels.append(lbl)
        self.option_buttons = []
        for i, opt in enumerate(q["options"]):
            btn = Button(
                x=PADDING,
                y=start_y - i * (OPTION_HEIGHT + OPTION_SPACING),
                width=WINDOW_WIDTH - 2 * PADDING,
                height=OPTION_HEIGHT,
                text=f"{i + 1}. {opt}",
                batch=batch,
                group=self.ui_group
            )
            self.option_buttons.append(btn)
    def on_select_option(self, idx: int) -> None: #ж
        if self.state != "question":
            return
        q = LEVELS[self.level_index][self.question_index]
        is_correct = (idx == q["answer_index"])
        if is_correct:
            self.correct_count += 1
        else:
            if self.level_index == 3 and self.health_bar:
                self.health_bar.decrease_health()
        for i, btn in enumerate(self.option_buttons):
            if i == q["answer_index"]:
                btn.set_color(BUTTON_COLOR_CORRECT)
            elif i == idx and not is_correct:
                btn.set_color(BUTTON_COLOR_WRONG)
            else:
                btn.set_color(BUTTON_COLOR_DEFAULT)
        pyglet.clock.schedule_once(self.advance_to_next, 0.5)
    def advance_to_next(self, dt: float) -> None:
        if (self.level_index == 3 and self.health_bar and
                not self.health_bar.is_alive() and self.state == "question"):
            self.state = "game_over"
            self.title_label.text = "Игра окончена"
            self.info_label.text = "Вы потеряли все здоровье!"
            self.background_manager.set_custom_background(GAME_OVER_BACKGROUND)
            self.update_header_panel()
            self.reset_question_ui()
            self.continue_button.rect.opacity = 0
            self.continue_button.label.opacity = 0
            self.restart_button.rect.opacity = 255
            self.restart_button.label.opacity = 255
            return #ж

        self.question_index += 1
        if self.question_index >= 5:
            if self.correct_count >= 3:
                self.level_index += 1
                if self.level_index >= len(LEVELS):
                    self.state = "victory"
                    self.title_label.text = "Поздравляем!"
                    self.info_label.text = "Вы прошли все уровни!"
                    self.background_manager.set_custom_background(VICTORY_BACKGROUND)
                    self.update_header_panel()
                    self.reset_question_ui()
                    self.continue_button.rect.opacity = 0
                    self.continue_button.label.opacity = 0
                    self.restart_button.rect.opacity = 255
                    self.restart_button.label.opacity = 255
                else:
                    self.question_index = 0
                    self.correct_count = 0
                    self.build_level_title()
            else:
                self.state = "game_over"
                self.title_label.text = "Игра окончена"
                self.info_label.text = "Вы ответили меньше чем на 3 вопроса верно."
                self.background_manager.set_custom_background(GAME_OVER_BACKGROUND)
                self.update_header_panel()
                self.reset_question_ui()
                self.continue_button.rect.opacity = 0
                self.continue_button.label.opacity = 0
                self.restart_button.rect.opacity = 255
                self.restart_button.label.opacity = 255
        else:
            self.build_question()
    def click_continue(self) -> None:
        if self.state == "level_title":
            self.build_question()
        elif self.state in {"game_over", "victory"}:
            self.level_index = 0
            self.question_index = 0
            self.correct_count = 0
            self.health_bar = None
            self.build_level_title()
            self.update_header_panel()

    def draw(self) -> None:
        window.clear()
        batch.draw()
app = GameApp()
@window.event
def on_draw():
    global show_intro_gif

    if show_intro_gif and gif_loaded:
        anim_sprite.draw()
    else:
        app.draw()


@window.event
def on_mouse_motion(x, y, dx, dy):
    global show_intro_gif
    if show_intro_gif:
        return

    if app.state == "question":
        for btn in app.option_buttons:
            is_locked = (btn.rect.color == BUTTON_COLOR_CORRECT or btn.rect.color == BUTTON_COLOR_WRONG)
            if not is_locked:
                hovered = btn.contains(x, y)
                if hovered != btn.is_hovered:
                    btn.is_hovered = hovered
                    btn.set_color(BUTTON_COLOR_HOVER if hovered else BUTTON_COLOR_DEFAULT)
    elif app.state in {"level_title", "game_over", "victory"}:
        if app.state == "level_title":
            target = app.continue_button
        else:
            target = app.restart_button
        hovered = target.contains(x, y)
        if hovered != target.is_hovered:
            target.is_hovered = hovered
            target.set_color(BUTTON_COLOR_HOVER if hovered else BUTTON_COLOR_DEFAULT)


@window.event
def on_mouse_press(x, y, button, modifiers):
    global show_intro_gif

    if show_intro_gif:
        show_intro_gif = False
        return

    if app.state == "question":
        for i, btn in enumerate(app.option_buttons):
            if (btn.contains(x, y) and
                    btn.rect.color != (40, 150, 80) and
                    btn.rect.color != (170, 60, 60)):
                app.on_select_option(i)
                break
    elif app.state == "level_title":
        if app.continue_button.contains(x, y):
            app.click_continue()
    elif app.state in {"game_over", "victory"}:
        if app.restart_button.contains(x, y):
            app.click_continue()


@window.event
def on_key_press(symbol, modifiers):
    global show_intro_gif

    if show_intro_gif:
        show_intro_gif = False
        return

    if app.state == "question":
        any_answer_selected = any(
            btn.rect.color == BUTTON_COLOR_CORRECT or btn.rect.color == BUTTON_COLOR_WRONG
            for btn in app.option_buttons
        )
        if not any_answer_selected:
            if symbol in (pyglet.window.key._1, pyglet.window.key.NUM_1):
                app.on_select_option(0)
            elif symbol in (pyglet.window.key._2, pyglet.window.key.NUM_2):
                app.on_select_option(1)
            elif symbol in (pyglet.window.key._3, pyglet.window.key.NUM_3):
                app.on_select_option(2)
            elif symbol in (pyglet.window.key._4, pyglet.window.key.NUM_4):
                app.on_select_option(3)
    elif app.state in {"level_title", "game_over", "victory"}:
        if symbol in (pyglet.window.key.SPACE, pyglet.window.key.ENTER, pyglet.window.key.RETURN):
            app.click_continue()


if __name__ == "__main__":
    pyglet.app.run()
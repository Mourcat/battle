"""Игровой экран для Battle Tanks.

Содержит класс GameScreen с логикой игры: управление танком,
выстрелы, физика снарядов и управление фоном.
"""

from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
from kivy.clock import Clock
from kivy.properties import NumericProperty, ObjectProperty
from kivy.uix.screenmanager import Screen
import math
from random import randrange, seed

from player.player import Player
from player.projectile import Projectile
from .parallax_background import ParallaxBackground, get_random_bg_folder


class GameScreen(Screen):
    """Игровой экран с танком и элементами управления.
    
    Основной экран игры, где игрок управляет танком, стреляет
    по целям и маневрирует на складистой местности.
    
    Атрибуты:
        player (ObjectProperty): Виджет игрока-танка.
        score (NumericProperty): Текущий счет игрока.
        wind (NumericProperty): Сила ветра, влияет на траекторию снарядов.
        parallax (ObjectProperty): Фоновой слой с параллакс-эффектом.
        ground_y (NumericProperty): Y-координата линии горизона.
        curve_amplitude (NumericProperty): Амплитуда колебаний местности.
        curve_base_height (NumericProperty): Базовая высота местности.
        projectiles (list): Список активных снарядов на экране.
        _projectile_event: Ссылка на запланированное событие обновления снарядов.
    """
    
    player = ObjectProperty(None)
    score = NumericProperty(0)
    wind = NumericProperty()
    parallax = ObjectProperty(None)
    ground_y = NumericProperty(200)
    curve_amplitude = NumericProperty(50)
    curve_base_height = NumericProperty(200)
    projectiles = []
    _projectile_event = None

    def __init__(self, *args, **kwargs):
        """Инициализирует игровой экран.
        
        Подготавливает структуру данных для управления снарядами
        и клавиатурой.
        """
        super(GameScreen, self).__init__(*args, **kwargs)
        self.parallax = None
        self.projectiles = []
        self._projectile_event = None
        self._keyboard = None

    def _keyboard_closed(self):
        """Обработчик закрытия клавиатурного ввода.
        
        Сбрасывает ссылку на клавиатуру при её освобождении.
        Вызывается автоматически при потере фокуса окна.
        """
        self._keyboard = None

    def _setup_keyboard(self):
        """Настраивает перехват клавиатурных нажатий.
        
        Запрашивает у окна объект клавиатуры и привязывает
        к нему обработчик нажатий. Вызывается при входе на экран.
        """
        if not self._keyboard:
            self._keyboard = Window.request_keyboard(self._keyboard_closed, self)
            if self._keyboard:
                self._keyboard.bind(on_key_down=self._on_keyboard_down)

    def _on_keyboard_down(self, keyboard, keycode, text, modifiers):
        """Обрабатывает нажатия клавиш во время игры.
        
        Реагирует на клавиши перемещения (A/D), регулировки силы
        (W/S) и выстрела (SPACE).
        
        Аргументы:
            keyboard: Объект клавиатуры.
            keycode: Кортеж (scan_code, key_name) - скан-код и имя клавиши.
            text: Введенный текст (для символьных клавиш).
            modifiers: Список активных модификаторов (Ctrl, Shift, Alt).
        
        Возвращает:
            bool: True для захвата события, False чтобы передать его системе.
        """
        if self.player is None:
            return True
        screen_width = self.ids.gamelay.width or Window.width
        if keycode[0] == 97:  # A
            if self.player.fuel > 0:
                self.player.x -= 2
                self.player.fuel -= 1
                self.update_parallax_scroll(self.player.x, screen_width)
                self._update_player_on_curve()
            else:
                self.player.fuel = 0
        elif keycode[0] == 100:  # D
            if self.player.fuel > 0:
                self.player.x += 2
                self.player.fuel -= 1
                self.update_parallax_scroll(self.player.x, screen_width)
                self._update_player_on_curve()
            else:
                self.player.fuel = 0
        elif keycode[0] == 115:  # S
            self.player.force -= 1 if self.player.force > 0 else 0
        elif keycode[0] == 119:  # W
            self.player.force += 1 if self.player.force < 100 else 0
        elif keycode[0] == 32:  # Space - shoot
            self._shoot()

        return True

    def _shoot(self):
        """Создает и запускает снаряд из танка.
        
        Проверяет наличие силы выстрела, вычисляет начальную
        скорость и создает снаряд. Запускает цикл обновления
        снарядов если он еще не запущен.
        """
        if not self.player or self.player.force <= 0:
            return

        velocity = self.player.get_shoot_velocity()
        projectile = Projectile(
            start_pos=(self.player.center_x, self.player.y + self.player.height/2),
            velocity=velocity,
            wind=self.wind
        )

        self.ids.gamelay.add_widget(projectile)
        self.projectiles.append(projectile)

        if not self._projectile_event:
            self._projectile_event = Clock.schedule_interval(self._update_projectiles, 1/60)

        self.player.force -= 5  # Consume force on shoot

    def on_enter(self, *args):
        """Выполняется при переходе на игровой экран.
        
        Инициализирует случайные параметры ветра и местности,
        создает игрока, загружает фон и настраивает клавиатуру.
        """
        self.wind = randrange(-100, 100)

        self._generate_ground_curve()
        self.load_background()

        self.player = Player()
        self.ids.fuel_lbl.text = f"FUEL: {self.player.fuel}"
        self.ids.force_lbl.text = f"FORCE: {self.player.force}"

        self.ids.gamelay.add_widget(self.player)

        self._set_player_on_ground()
        Clock.schedule_once(lambda dt: self._setup_keyboard(), 0.1)

    def _generate_ground_curve(self):
        """Генерирует случайную форму земли.
        
        Создает синусоидальную кривую местности с случайной
        фазой и амплитудой в диапазоне 20-60 пикселей.
        """
        seed_val = randrange(0, 10000)
        seed(seed_val)

        self.curve_base_height = randrange(int(Window.height * 0.2), int(Window.height * 0.3))
        self.curve_amplitude = randrange(20, 60)
        self.ground_y = self.curve_base_height

    def _get_ground_y_at(self, x: float) -> float:
        """Вычисляет высоту земли в точке X.
        
        Аргументы:
            x (float): Горизонтальная координата.
        
        Возвращает:
            float: Y-координата поверхности земли в точке x.
        """
        wave = math.sin(x * 0.02) * self.curve_amplitude
        return self.curve_base_height + wave

    def _get_ground_angle_at(self, x: float) -> float:
        """Вычисляет угол наклона поверхности в точке X.
        
        Используется для корректного поворота танка под углом к склону.
        
        Аргументы:
            x (float): Горизонтальная координата.
        
        Возвращает:
            float: Угол наклона в градусах.
        """
        wave_derivative = math.cos(x * 0.02) * 0.02 * self.curve_amplitude
        return math.degrees(math.atan(wave_derivative))

    def _update_player_on_curve(self):
        """Обновляет позицию и поворот танка под углом к склону.
        
        Расчитывает высоту и угол земли в текущей позиции танка
        и применяет их к спрайту.
        """
        if not self.player:
            return

        screen_width = self.ids.gamelay.width or Window.width
        rel_x = self.player.center_x % screen_width

        ground_y = self._get_ground_y_at(rel_x)
        angle = self._get_ground_angle_at(rel_x)

        self.player.y = ground_y - 96
        self.player.set_rotation(-angle)

    def _set_player_on_ground(self):
        """Устанавливает танк в центр экрана на поверхность земли."""
        self.player.center_x = Window.width / 2
        self._update_player_on_curve()

    def load_background(self):
        """Загружает случайный фон с параллакс-эффектом.
        
        Выбирает случайную папку с фоновыми изображениями (f/m/c слои)
        и создает параллакс-фон.
        """
        bg_path = get_random_bg_folder()
        self.parallax = ParallaxBackground(bg_path=bg_path)
        self.ids.gamelay.add_widget(self.parallax, index=-1)

    def update_parallax_scroll(self, tank_x: float, screen_width: float):
        """Обновляет смещение параллакс-фона.
        
        Аргументы:
            tank_x (float): Горизонтальная позиция танка.
            screen_width (float): Ширина экрана для нормализации.
        """
        normalized_x = max(0, min(1, tank_x / screen_width))
        if self.parallax:
            self.parallax.set_scroll(normalized_x * 100)

    def _update_projectiles(self, dt):
        """Обновляет состояние всех снарядов.
        
        Вызывается 60 раз в секунду. Удаляет снаряды, вышедшие
        за пределы экрана.
        
        Аргументы:
            dt (float): Временной интервал с последнего кадра.
        """
        for proj in self.projectiles[:]:
            if not proj.update(dt):
                self.projectiles.remove(proj)
                self.ids.gamelay.remove_widget(proj)
        
        if not self.projectiles and self._projectile_event:
            Clock.unschedule(self._projectile_event)
            self._projectile_event = None

    def on_leave(self):
        """Очищает ресурсы при выходе с экрана.
        
        Удаляет все снаряды и останавливает их цикл обновления.
        Вызывается автоматически при переключении экрана.
        """
        for proj in self.projectiles[:]:
            self.ids.gamelay.remove_widget(proj)
        self.projectiles.clear()
        if self._projectile_event:
            Clock.unschedule(self._projectile_event)
            self._projectile_event = None
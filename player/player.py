"""Модуль игрока-танка для игры Battle Tanks.

Содержит класс Player, представляющий управляемый игроком танк с
спрайтом, топливом, силой выстрела и углом наклона.
"""

from kivymd.app import MDApp
from kivy.properties import NumericProperty, StringProperty
from kivy.uix.widget import Widget
from kivy.graphics import PushMatrix, PopMatrix, Rotate, Color, Rectangle


class Player(Widget):
    """Виджет игрока-танка в игре.
    
    Представляет танк, которым управляет игрок. Содержит визуальное
    представление (спрайт танка), а также игровые свойства: топливо,
    сила выстрела и угол наклона башни.
    
    Атрибуты:
        fuel (NumericProperty): Количество топлива. Используется при движении танка.
            Начальное значение: 6000.
        force (NumericProperty): Сила выстрела. Определяет начальную скорость
            снаряда при выстреле. Начальное значение: 50.
        tank_type (StringProperty): Тип танка (цвет). Используется для выбора
            спрайта. По умолчанию: 'Green'.
        angle (NumericProperty): Угол наклона башни в градусах. Используется
            для расчета траектории выстрела.
    """
    
    fuel = NumericProperty(6000)
    force = NumericProperty(50)
    tank_type = StringProperty('Green')
    angle = NumericProperty(0)

    _tank_atlas = None
    _img = None
    _rotation = None

    def __init__(self, **kwargs):
        """Инициализирует танк игрока.
        
        Устанавливает размер танка (128x96 пикселей) и вызывает
        метод настройки холста для отрисовки спрайта.
        """
        self._rotation = None
        super().__init__(**kwargs)
        self.size_hint = (None, None)
        self.size = (128, 96)
        self._setup_canvas()

    def _setup_canvas(self):
        """Настраивает графический холст танка.
        
        Создает матрицу трансформации с вращением и добавляет
        спрайт танка из файловой системы assets.
        """
        self._rotation = Rotate()
        self._rotation.origin = self.center
        with self.canvas:
            PushMatrix()
            self._rotation
            Color(1, 1, 1, 1)
            self._img = Rectangle(
                source=r"assets\tankspack\PNG\Default size\tanks_tankGreen1.png",
                pos=self.pos, size=self.size
            )
            PopMatrix()

    def on_size(self, instance, value):
        """Обновляет размер спрайта при изменении размера виджета.
        
        Аргументы:
            instance: Экземпляр виджета, вызвавший событие.
            value: Новое значение размера.
        """
        if self._img:
            self._img.size = value

    def on_pos(self, instance, value):
        """Обновляет позицию спрайта и точку вращения при перемещении.
        
        Аргументы:
            instance: Экземпляр виджета, вызвавший событие.
            value: Новое значение позиции.
        """
        if self._img:
            self._img.pos = value
        if self._rotation:
            self._rotation.origin = self.center

    def set_rotation(self, angle: float):
        """Устанавливает угол поворота танка.
        
        Применяет вращение к спрайту танка, эффективно наклоняя
        его корпус на заданный угол.
        
        Аргументы:
            angle (float): Угол поворота в градусах.
        """
        self.angle = angle
        if self._rotation:
            self._rotation.angle = angle

    def on_fuel(self, *args):
        """Обновляет отображение топлива в игровом интерфейсе.
        
        Вызывается автоматически при изменении значения fuel.
        Находит экран игры и обновляет метку топлива.
        """
        app = MDApp.get_running_app()
        if app and app.sm:
            app.sm.get_screen('game_screen').ids.fuel_lbl.text = f"FUEL: {self.fuel}"

    def on_force(self, *args):
        """Обновляет отображение силы выстрела в игровом интерфейсе.
        
        Вызывается автоматически при изменении значения force.
        Находит экран игры и обновляет метку силы.
        """
        app = MDApp.get_running_app()
        if app and app.sm:
            app.sm.get_screen('game_screen').ids.force_lbl.text = f"FORCE: {self.force}"

    def get_shoot_velocity(self):
        """Вычисляет вектор начальной скорости выстрела.
        
        На основе текущего угла наклона танка и силы выстрела
        вычисляет горизонтальную и вертикальную компоненты скорости.
        
        Возвращает:
            tuple: Кортеж (vx, vy) - компоненты скорости выстрела.
        """
        import math
        rad = math.radians(self.angle)
        power = self.force * 0.3
        vx = math.cos(rad) * power
        vy = math.sin(rad) * power
        return (vx, vy)
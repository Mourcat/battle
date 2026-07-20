"""Модуль снаряда для игры Battle Tanks.

Содержит класс Projectile, представляющий полетящий снаряд
с физикой гравитации и ветра.
"""

from kivy.clock import Clock
from kivy.properties import NumericProperty, ReferenceListProperty
from kivy.graphics import Color, Ellipse
from kivy.uix.widget import Widget


class Projectile(Widget):
    """Виджет полетящего снаряда.
    
    Представляет снаряд, выпущенный из танка. Снаряд подвержен
    влиянию гравитации и ветра, что создает реалистичную траекторию.
    
    Атрибуты:
        vx (NumericProperty): Горизонтальная компонента скорости.
        vy (NumericProperty): Вертикальная компонента скорости.
        velocity (ReferenceListProperty): Ссылка на (vx, vy) для удобства.
        gravity (NumericProperty): Ускорение свободного падения.
            Значение: -0.5 пикселей/кадр².
    """
    
    vx = NumericProperty(0)
    vy = NumericProperty(0)
    velocity = ReferenceListProperty(vx, vy)
    gravity = NumericProperty(-0.5)
    
    def __init__(self, start_pos, velocity, wind=0, **kwargs):
        """Создает снаряд в указанной позиции с заданной скоростью.
        
        Аргументы:
            start_pos (tuple): Начальная позиция (x, y) в пикселях.
            velocity (tuple): Начальная скорость (vx, vy) в пикселях/кадр.
            wind (int): Сила ветра, влияет на горизонтальное ускорение.
                Положительное значение - ветер вправо.
            **kwargs: Дополнительные аргументы для родительского класса.
        """
        super().__init__(**kwargs)
        self.size_hint = (None, None)
        self.size = (12, 12)
        self.center_x = start_pos[0]
        self.center_y = start_pos[1]
        self.vx = velocity[0]
        self.vy = velocity[1]
        self.wind = wind
        self._active = True
        self._setup_canvas()

    def _setup_canvas(self):
        """Настраивает графический холст снаряда.
        
        Создает овальный спрайт оранжевого цвета для визуального
        представления снаряда.
        """
        with self.canvas:
            Color(0.8, 0.4, 0.1, 1)
            self._ellipse = Ellipse(pos=self.pos, size=self.size)
        
    def on_size(self, instance, value):
        """Обновляет размер овала при изменении размера виджета.
        
        Аргументы:
            instance: Экземпляр виджета, вызвавший событие.
            value: Новое значение размера.
        """
        if hasattr(self, '_ellipse'):
            self._ellipse.size = value
            
    def on_pos(self, instance, value):
        """Обновляет позицию овала при перемещении виджета.
        
        Аргументы:
            instance: Экземпляр виджета, вызвавший событие.
            value: Новое значение позиции.
        """
        if hasattr(self, '_ellipse'):
            self._ellipse.pos = value

    def update(self, dt):
        """Обновляет позицию снаряда с учетом физики.
        
        Применяет влияние гравитации и ветра, затем обновляет
        позицию. Проверяет границы экрана для удаления снаряда.
        
        Аргументы:
            dt (float): Временной интервал с момента последнего кадра.
        
        Возвращает:
            bool: True если снаряд активен, False если его нужно удалить
                (вышел за пределы экрана).
        """
        if not self._active:
            return False
            
        self.vx += self.wind * 0.01
        self.vy += self.gravity
        
        self.x += self.vx
        self.y += self.vy
        
        if self.y < 200 or self.y > 1000 or self.x < 0 or self.x > 2000:
            return False
        return True
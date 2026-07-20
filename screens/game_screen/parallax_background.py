"""Параллакс-фон для Battle Tanks.

Содержит класс ParallaxBackground для создания эффекта глубины
и функцию выбора случайного фона.
"""

from pathlib import Path
from random import choice
from kivy.uix.relativelayout import RelativeLayout
from kivy.uix.image import Image
from kivy.properties import NumericProperty


class ParallaxBackground(RelativeLayout):
    """Фоновой слой с эффектом параллакса.
    
    Создает эффект глубины путем размещения нескольких
    слоев изображений с разной скоростью смещения.
    
    Слои (если доступны):
        - Far (bg_f): дальний план, смещается в 0.2x скорости
        - Mid (bg_m): средний план, смещается в 0.5x скорости  
        - Close (bg_c): ближний план, смещается в 0.8x скорости
    
    Атрибуты:
        scroll_offset (NumericProperty): Текущее смещение фона (0-100).
    """
    
    scroll_offset = NumericProperty(0)

    def __init__(self, bg_path: str, **kwargs):
        """Создает параллакс-фон из указанной папки.
        
        Аргументы:
            bg_path (str): Путь к папке с фоновыми изображениями.
            **kwargs: Дополнительные аргументы для RelativeLayout.
        """
        super().__init__(**kwargs)
        self.bg_path = Path(bg_path)
        self.bg_f = None
        self.bg_m = None
        self.bg_c = None
        self._create_layers()

    def _create_layers(self):
        """Создает слои фона из изображений в папке.
        
        Ищет файлы с суффиксами f/m/c в названии (far/mid/close)
        или использует одиночное изображение при отсутствии слоев.
        """
        has_far = any(f.suffix in ('.png', '.jpg') and 'f' in f.stem for f in self.bg_path.iterdir())

        if has_far:
            far_file = next(self.bg_path.glob("*f.png"), None)
            mid_file = next(self.bg_path.glob("*m.png"), None)
            close_file = next(self.bg_path.glob("*c.png"), None)

            if far_file:
                self.bg_f = Image(source=str(far_file), allow_stretch=True, keep_ratio=False)
                self.bg_f.size_hint = (None, None)
                self.add_widget(self.bg_f, index=-1)
            if mid_file:
                self.bg_m = Image(source=str(mid_file), allow_stretch=True, keep_ratio=False, opacity=0.2)
                self.bg_m.size_hint = (None, None)
                self.add_widget(self.bg_m, index=-1)
            if close_file:
                self.bg_c = Image(source=str(close_file), allow_stretch=True, keep_ratio=False, opacity=0.2)
                self.bg_c.size_hint = (None, None)
                self.add_widget(self.bg_c, index=-1)
        else:
            img_file = next(self.bg_path.glob("*.*"), None)
            if img_file:
                img = Image(source=str(img_file), allow_stretch=True, keep_ratio=False, opacity=0.2)
                img.size_hint = (None, None)
                self.add_widget(img, index=-1)

    def on_size(self, *args):
        """Обновляет размеры слоев при изменении размера фона.
        
        Аргументы:
            *args: Аргументы события (instance, value).
        """
        if self.bg_f:
            self.bg_f.size = self.size
        if self.bg_m:
            self.bg_m.size = self.size
        if self.bg_c:
            self.bg_c.size = self.size
        self._update_positions()

    def _update_positions(self):
        """Обновляет горизонтальное смещение слоев.
        
        Применяет разное смещение к каждому слою для
        создания эффекта глубины при движении камеры.
        """
        far_offset = self.scroll_offset * 0.2
        mid_offset = self.scroll_offset * 0.5
        close_offset = self.scroll_offset * 0.8

        if self.bg_f:
            self.bg_f.x = -far_offset
        if self.bg_m:
            self.bg_m.x = -mid_offset
        if self.bg_c:
            self.bg_c.x = -close_offset

    def set_scroll(self, offset: float):
        """Устанавливает смещение параллакс-фона.
        
        Аргументы:
            offset (float): Процент смещения (0-100).
        """
        self.scroll_offset = offset
        self._update_positions()


def get_random_bg_folder() -> str:
    """Выбирает случайную папку с фоновыми изображениями.
    
    Возвращает:
        str: Путь к случайной папке из assets/bgs/,
            или к самой папке bgs при отсутствии подпапок.
    """
    bgs_dir = Path(r"assets\bgs")
    parallax_folders = [f for f in bgs_dir.iterdir() if f.is_dir()]
    if parallax_folders:
        return str(choice(parallax_folders))
    return str(bgs_dir)
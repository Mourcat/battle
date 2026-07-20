"""Главный модуль Battle Tanks.

Точка входа в приложение. Создает и запускает игру
с меню и игровым экраном.
"""

from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager

from screens import GameScreen, MenuScreen, OptionsScreen


class BattleApp(MDApp):
    """Главное приложение Battle Tanks.
    
    Наследуется от MDApp (KivyMD) и управляет жизненным
    циклом приложения.
    
    Атрибуты:
        title (str): Заголовок окна игры.
        sm (ScreenManager): Менеджер экранов для навигации.
        screens (list): Список экранов (не используется в текущей версии).
    """
    
    title = "Battle\nTanks"
    sm = ScreenManager()
    screens = []

    def build(self):
        """Создает и настраивает интерфейс приложения.
        
        Устанавливает темную тему, загружает KV-файлы меню
        и игрового экрана, добавляет виджеты в менеджер
        и устанавливает начальный экран.
        
        Возвращает:
            ScreenManager: Корневой виджет приложения.
        """
        self.theme_cls.theme_style = "Dark"
        self.kvs_loader()
        self.sm.add_widget(MenuScreen(name="menu_screen"))
        self.sm.add_widget(GameScreen(name="game_screen"))
        self.sm.add_widget(OptionsScreen(name="options_screen"))
        self.sm.current = "menu_screen"
        return self.sm

    def kvs_loader(self):
        """Загружает KV-файлы интерфейса.
        
        Подгружает описания визуального интерфейса
        из файлов меню и игрового экрана.
        """
        Builder.load_file("screens/menu_screen/menu_screen.kv")
        Builder.load_file("screens/game_screen/game_screen.kv")
        Builder.load_file("screens/options_screen/options_screen.kv")


if __name__ == '__main__':
    BattleApp().run()
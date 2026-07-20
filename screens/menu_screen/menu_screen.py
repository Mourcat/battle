"""Меню игры Battle Tanks.

Содержит класс MenuScreen с кнопками навигации: START, LOAD,
OPTIONS, CREDITS, EXIT.
"""

from kivy.uix.screenmanager import Screen


class MenuScreen(Screen):
    """Экран главного меню игры.

    Отображает кнопки для запуска игры, загрузки сохранений,
    настроек, кредитов и выхода из приложения.
    """

    def on_start(self):
        """Обработчик кнопки START.

        Переключается на игровой экран (game_screen).
        """
        pass

    def on_load(self):
        """Обработчик кнопки LOAD.

        Загружает сохраненную игру (пока не реализовано).
        """
        pass

    def on_options(self):
        """Обработчик кнопки OPTIONS.

        Переключается на экран настроек.
        """
        from kivymd.app import MDApp
        MDApp.get_running_app().sm.current = "options_screen"

    def on_credits(self):
        """Обработчик кнопки CREDITS.

        Отображает информацию об авторах (пока не реализовано).
        """
        pass

    def on_exit(self):
        """Обработчик кнопки EXIT.

        Завершает работу приложения.
        """
        from kivymd.app import MDApp
        MDApp.get_running_app().stop()
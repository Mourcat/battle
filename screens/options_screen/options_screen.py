"""Экран настроек Battle Tanks.

Содержит класс OptionsScreen с элементами управления настройками:
звук, графика, управление.
"""

from kivy.uix.screenmanager import Screen


class OptionsScreen(Screen):
    """Экран настроек игры.

    Позволяет игроку изменить параметры: громкость звука,
    качество графики, настройки управления.
    """

    def on_back(self):
        """Возвращается на предыдущий экран (меню)."""
        from kivymd.app import MDApp
        MDApp.get_running_app().sm.current = "menu_screen"

    def on_sound_toggle(self, switch, value):
        """Переключает звук вкл/выкл."""
        pass

    def on_graphics_change(self, button):
        """Меняет качество графики."""
        current_text = button.text
        if current_text == "HIGH":
            button.text = "MEDIUM"
        elif current_text == "MEDIUM":
            button.text = "LOW"
        else:
            button.text = "HIGH"

    def on_control_change(self, button):
        """Меняет схему управления."""
        current_text = button.text
        button.text = "ARROWS" if current_text == "WASD" else "WASD"
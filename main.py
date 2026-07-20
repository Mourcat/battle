from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager

from screens import GameScreen


class BattleApp(MDApp):
    title = "Battle\nTanks"
    sm = ScreenManager()
    screens = []
    
    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.kvs_loader()
        self.sm.add_widget(GameScreen(name="game_screen"))
        self.sm.current = "game_screen"
        return self.sm
    
    def kvs_loader(self):
        Builder.load_file("screens/game_screen/game_screen.kv")
    
    
if __name__ == '__main__':
    BattleApp().run()    
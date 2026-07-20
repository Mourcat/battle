from kivymd.app import MDApp
from kivy.properties import NumericProperty
from kivy.uix.image import Image


class Player(Image):
    fuel = NumericProperty(60)
    force = NumericProperty(50)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.source = r"assets\tankspack\PNG\Default size\tanks_tankGreen1.png"
        
    def  on_fuel(self, *args):
        app = MDApp.get_running_app()
        app.sm.screens[0].ids.fuel_lbl.text = f"FUEL: {self.fuel}"
        
    def  on_force(self, *args):
        app = MDApp.get_running_app()
        app.sm.screens[0].ids.force_lbl.text = f"FORCE: {self.force}"
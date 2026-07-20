from kivy.core.window import Window
from kivy.properties import NumericProperty, ObjectProperty
from kivy.uix.screenmanager import Screen
from random import randrange

from player.player import Player


class GameScreen(Screen):
    player = ObjectProperty(None)
    score = NumericProperty(0)
    wind = NumericProperty()
    
    
    def __init__(self, *args, **kwargs):
        super(GameScreen, self).__init__(*args, **kwargs)
        
        self._keyboard = Window.request_keyboard(
        self._keyboard_closed, self, 'text')
        if self._keyboard.widget:
            # If it exists, this widget is a VKeyboard object which you can use
            # to change the keyboard layout.
            pass
        self._keyboard.bind(on_key_down=self._on_keyboard_down)


    def _keyboard_closed(self):
        print('My keyboard have been closed!')
        self._keyboard.unbind(on_key_down=self._on_keyboard_down)
        self._keyboard = None


    def _on_keyboard_down(self, keyboard, keycode, text, modifiers):
        if keycode[0] == 97:
            if self.player.fuel > 0:
                self.player.pos[0] -= 2
                self.player.fuel -= 1
            else: self.player.fuel = 0
        elif keycode[0] == 100:
            if self.player.fuel > 0:
                self.player.pos[0] += 2
                self.player.fuel -= 1
            else: self.player.fuel = 0
        elif keycode[0] == 115:
            self.player.force -= 1 if self.player.force > 0 else 0
        elif keycode[0] == 119:
            self.player.force += 1 if self.player.force < 100 else 0            
        print(self.player.force)
        print(' - text is %r' % text)
        print(' - modifiers are %r' % modifiers)

        # Keycode is composed of an integer + a string
        # If we hit escape, release the keyboard
        if keycode[1] == 'escape':
            keyboard.release()

        # Return True to accept the key. Otherwise, it will be used by
        # the system.
        return True
    
    
    def on_enter(self, *args):
        self.player = Player()
        self.ids.fuel_lbl.text = f"FUEL: {self.player.fuel}"
        self.ids.force_lbl.text = f"FORCE: {self.player.force}"
        self.ids.gamelay.add_widget(self.player)
        self.wind = randrange(-100, 100)
        #return super().on_enter(*args)
        
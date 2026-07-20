# Battle Tanks - Kivy/KivyMD Game

A tank battle game built with **KivyMD** (Kivy framework with Material Design) featuring parallax scrolling backgrounds and keyboard-controlled tank movement.

## Project Structure

```
battle/
├── main.py                          # Application entry point
├── screens/
│   ├── __init__.py                  # Screen exports
│   ├── game_screen/
│   │   ├── game_screen.py           # Main game logic with keyboard controls
│   │   └── game_screen.kv           # Game screen UI (KV language)
│   └── menu_screen/
│       ├── menu_screen.py           # Menu screen logic
│       └── menu_screen.kv           # Menu screen UI (KV language)
├── player/
│   ├── player.py                    # Tank player widget
│   ├── projectile.py                # Projectile widget with physics
│   └── __init__.py
├── assets/
│   ├── tankspack/                   # Tank sprite assets
│   └── bgs/                         # Background images (parallax layers)
├── qw.py                            # Scene layout generator
└── env/                             # Virtual environment
```

## Running the Application

```bash
# Activate virtual environment (if needed)
env\Scripts\activate

# Run the game
python main.py
```

## Screens

### MenuScreen (`screens/menu_screen/`)
- **START** - Navigate to game screen
- **LOAD** - Placeholder for loading saved games
- **OPTIONS** - Placeholder for settings
- **CREDITS** - Placeholder for credits display
- **EXIT** - Quit the application

### GameScreen (`screens/game_screen/`)
- Tank movement with **A/D** keys (consumes fuel)
- Force adjustment with **W/S** keys
- Random wind factor (-100 to 100)
- Parallax scrolling background
- Procedural ground curve with angle-aware tank positioning

## Controls

| Key | Action |
|-----|--------|
| A | Move tank left (costs fuel) |
| D | Move tank right (costs fuel) |
| W | Increase firing force |
| S | Decrease firing force |
| SPACE | Shoot projectile (consumes force) |
| ESC | Release keyboard capture |

## Projectile Physics

Projectiles are affected by:
- **Gravity** - pulls downward (-0.5 px/frame²)
- **Wind** - horizontal drift based on wind value (-100 to 100)
- **Force** - determines initial velocity magnitude

## Assets

- Tank sprites: `assets\tankspack\PNG\Default size\tanks_tankGreen1.png`
- Backgrounds: Various PNG files in `assets\bgs\`
- UI: `assets\transmission.png` for game bar icon
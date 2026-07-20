from pathlib import Path
from kivy.atlas import Atlas

tank_dir = Path(r"assets\tankspack\PNG\Default size")
filenames = [str(png) for png in tank_dir.glob("*.png")]

Atlas.create('tankspack', filenames, 512)
print("Atlas created: tankspack-0.png and tankspack.atlas")
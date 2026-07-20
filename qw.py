import numpy as np
from dataclasses import dataclass

@dataclass
class ObjectPlacement:
    zone: str
    y_coord_px: float
    scale: float
    object_type: str

def generate_scene_layout(
    img_height: int, 
    img_width: int, 
    horizon_percent: float = 45.0,
    num_objects: int = 10
) -> list[ObjectPlacement]:
    
    y_horizon = img_height * (horizon_percent / 100.0)
    y_bottom = img_height
    
    placements = []
    
    # Определение зон на основе вашей таблицы
    zones = {
        'Дальний план': {'y_range': (20, 40), 'scale_range': (0.2, 0.3), 'type': 'Горы'},
        'Средний план': {'y_range': (40, 70), 'scale_range': (0.5, 0.7), 'type': 'Холмы, деревья'},
        'Передний план': {'y_range': (70, 100), 'scale_range': (0.8, 1.2), 'type': 'Камни, цветы'},
    }
    
    for _ in range(num_objects):
        # Случайный выбор зоны (с весами, если нужно больше объектов на переднем плане)
        zone_name = np.random.choice(list(zones.keys()))
        zone_data = zones[zone_name]
        
        # Генерация Y в процентах и перевод в пиксели
        y_percent = np.random.uniform(zone_data['y_range'][0], zone_data['y_range'][1])
        y_px = img_height * (y_percent / 100.0)
        
        # Расчет масштаба через depth_factor (для более плавной перспективы)
        depth_factor = (y_px - y_horizon) / (y_bottom - y_horizon)
        # Ограничиваем масштаб заданным диапазоном зоны
        min_s, max_s = zone_data['scale_range']
        scale = min_s + depth_factor * (max_s - min_s)
        
        # Случайная координата X
        x_px = np.random.uniform(0, img_width)
        
        placements.append(ObjectPlacement(
            zone=zone_name,
            y_coord_px=y_px,
            scale=scale,
            object_type=zone_data['type']
        ))
        
    # Сортировка по Y (от дальнего к ближнему) для правильного наложения (Z-index)
    placements.sort(key=lambda obj: obj.y_coord_px)
    return placements

# Пример использования
if __name__ == "__main__":
    WIDTH, HEIGHT = 1920, 1080
    objects = generate_scene_layout(HEIGHT, WIDTH, num_objects=5)
    
    for obj in objects:
        print(f"[{obj.zone:18}] Y: {obj.y_coord_px:6.1f} px | Scale: {obj.scale:.2f}x | {obj.object_type}")
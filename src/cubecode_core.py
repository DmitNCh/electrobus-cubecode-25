import numpy as np
import hashlib
import time
import random

class CubeCode25:
    def __init__(self):
        # Инициализация матрицы 25x25x25
        self.grid_size = (25, 25, 25)
        self.cube = np.zeros(self.grid_size, dtype=float)
        self.buses = {}

    def generate_cube_hash(self, x, y, z):
        raw = f"CUBE25-{x:02d}-{y:02d}-{z:02d}"
        return hashlib.sha256(raw.encode()).hexdigest()[:12].upper()

    def register_bus(self, bus_id, route_x, charge_y, time_z):
        # Привязка параметров к координатам куба (0-24)
        x = min(max(int(route_x), 0), 24)
        y = min(max(int(charge_y), 0), 24)
        z = min(max(int(time_z), 0), 24)
        
        code = self.generate_cube_hash(x, y, z)
        self.buses[bus_id] = {"coords": (x, y, z), "cubecode": code}
        self.cube[x, y, z] += 1.0
        return code

    def stabilize_matrix(self):
        # Вычисление среднего коэффициента нагрузки по всему кубу
        active_cells = self.cube[self.cube > 0]
        mean_load = np.mean(active_cells) if len(active_cells) > 0 else 0
        
        print(f"\n[СТАБИЛИЗАЦИЯ] Активных узлов в кубе: {len(active_cells)}/15625")
        print(f"[СТАБИЛИЗАЦИЯ] Средний индекс плотности: {mean_load:.4f}")
        print("-" * 60)

        for bus_id, data in self.buses.items():
            x, y, z = data["coords"]
            code = data["cubecode"]
            
            # Анализ локального окружения 3x3x3 вокруг ячейки электробуса
            x_min, x_max = max(0, x-1), min(25, x+2)
            y_min, y_max = max(0, y-1), min(25, y+2)
            z_min, z_max = max(0, z-1), min(25, z+2)
            
            local_density = np.mean(self.cube[x_min:x_max, y_min:y_max, z_min:z_max])
            
            # Логика корректировки
            if y < 6:
                action = "РЕКУПЕРАЦИЯ / СНИЖЕНИЕ ТЯГИ (Низкий заряд)"
            elif local_density > 0.15:
                action = "УВЕЛИЧИТЬ ИНТЕРВАЛ (+45 сек) [Сектор перегружен]"
            else:
                action = "СИНХРОННЫЙ ХОД (Стабильно)"

            print(f"Борт: {bus_id} | Координаты: ({x:02d},{y:02d},{z:02d}) | КУБкод: {code}")
            print(f" -> Статус: {action}\n")

if __name__ == "__main__":
    print("Запуск ядра синхронизации КУБкод 25x25x25...")
    system = CubeCode25()

    # Симуляция подключения 5 электробусов на линии
    for i in range(1, 6):
        bus_name = f"EBUS-{100 + i}"
        rx = random.randint(0, 24)
        cy = random.randint(3, 24)
        tz = random.randint(0, 24)
        system.register_bus(bus_name, rx, cy, tz)
        time.sleep(0.2)

    # Запуск цикла стабилизации
    system.stabilize_matrix()

import numpy as np
import hashlib
import time
import random
import os

class CubeCodeLive25:
    def __init__(self, fleet_size=45):
        self.grid_size = (25, 25, 25)
        self.cube = np.zeros(self.grid_size, dtype=float)
        self.fleet_size = fleet_size
        self.buses = {}
        self.init_fleet()

    def generate_cube_hash(self, x, y, z):
        raw = f"CUBE25-{x:02d}-{y:02d}-{z:02d}"
        return hashlib.sha256(raw.encode()).hexdigest()[:10].upper()

    def init_fleet(self):
        for i in range(1, self.fleet_size + 1):
            bus_id = f"EBUS-{100 + i}"
            # Сжимаем диапазон координат, чтобы чаще возникали соседние пересечения
            x = random.randint(5, 15)
            y = random.randint(2, 24)
            z = random.randint(5, 15)
            self.buses[bus_id] = [x, y, z]

    def step_simulation(self, cycle):
        self.cube.fill(0)
        
        # Обновление позиций электробусов
        for bus_id, coords in self.buses.items():
            # Смещение по маршруту (X), расход/заряд энергии (Y), сдвиг фазы (Z)
            coords[0] = (coords[0] + random.choice([-1, 0, 1])) % 25
            coords[1] = max(1, min(24, coords[1] + random.choice([-1, 0, 1])))
            coords[2] = (coords[2] + 1) % 25
            
            x, y, z = coords
            self.cube[x, y, z] += 1.0

        # Очистка экрана Termux
        os.system('clear')
        active_nodes = np.count_nonzero(self.cube)
        
        print("==================================================================")
        print(f" КУБкод 25x25x25 | LIVE-ТЕЛЕМЕТРИЯ | Цикл синхронизации: #{cycle}")
        print(f" Бортов на линии: {self.fleet_size} | Занято ячеек куба: {active_nodes}/15625")
        print("==================================================================")
        print(f"{'БОРТ':<10} | {'КООРДИНАТЫ':<12} | {'КУБ-ХЕШ':<12} | {'СТАТУС СТАБИЛИЗАЦИИ'}")
        print("-" * 66)

        # Выводим первые 15 бортов для удобства чтения на экране смартфона
        displayed = 0
        alerts = 0
        for bus_id, coords in sorted(self.buses.items()):
            x, y, z = coords
            code = self.generate_cube_hash(x, y, z)
            
            # Анализ куба 3x3x3 вокруг электробуса
            loc = self.cube[max(0, x-1):min(25, x+2),
                            max(0, y-1):min(25, y+2),
                            max(0, z-1):min(25, z+2)]
            local_sum = np.sum(loc)

            if y < 5:
                status = "\033[91m[!] РЕКУПЕРАЦИЯ (Заряд крит.)\033[0m"
                alerts += 1
            elif local_sum >= 3:
                status = "\033[93m[~] ТОРМОЖЕНИЕ (Сектор перегружен)\033[0m"
                alerts += 1
            else:
                status = "\033[92m[OK] СИНХРОННЫЙ ХОД\033[0m"

            if displayed < 15:
                print(f"{bus_id:<10} | ({x:02d},{y:02d},{z:02d})   | {code:<12} | {status}")
                displayed += 1

        print("-" * 66)
        print(f"Показано 15 из {self.fleet_size} бортов. Активных корректировок по парку: {alerts}")
        print("Нажмите Ctrl+C для остановки мониторинга.")

if __name__ == "__main__":
    sim = CubeCodeLive25(fleet_size=45)
    cycle = 1
    try:
        while True:
            sim.step_simulation(cycle)
            cycle += 1
            time.sleep(2.5)
    except KeyboardInterrupt:
        print("\n[СИСТЕМА] Мониторинг КУБкод остановлен оператором.")

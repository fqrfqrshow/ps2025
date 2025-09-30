from datetime import datetime


class Planet: # Класс Planet: хранит имя, дату открытия и радиус планеты
    def __init__(self, name, discovery_date, radius):
        self._m_name = name
        self._m_discovery_date = discovery_date
        self._m_radius = radius

    def __str__(self):
        return f'{self._m_name}: открыта {self._m_discovery_date}, радиус {self._m_radius} км'

def is_valid_date(date_str):
    parts = date_str.split('.')
    if len(parts) != 3:
        return False
    year, month, day = parts
    return year.isdigit() and month.isdigit() and day.isdigit()

mas = [1,1,2,1,2,2,2,1]
def n(mas):
    if not mas:
        return 0
    max_num = max(mas)
    return mas.count(max_num)

def parse_planet(description): # Разбирает строку и возвращает объект Planet, если данные корректны
    parts = description.split('"')
    if len(parts) < 3:
        print(f'Ошибка: строка не содержит нужных кавычек {description}')
        return None
    name = parts[1]
    nums = parts[2].strip().split()
    if len(nums) < 2:
        print(f'Ошибка: недостаточно данных {description}')
        return None
    
    date = nums[0]
    if not is_valid_date(date):
        print(f'Ошибка: неверный формат даты {date}')
        return None

    try:
        radius = float(nums[1])
    except ValueError:
        print(f'Ошибка: радиус не число: {nums[1]}')
        return None
    if radius <= 0:
        print(f'Ошибка: радиус должен быть положительным: {radius}')
        return None

    return Planet(name, date, radius)

def parse_habitable_planet(description):
    """Создает объект HabitablePlanet из строки"""
    parts = description.split('"')
    if len(parts) < 3:
        print(f'Ошибка: строка не содержит нужных кавычек {description}')
        return None
    
    name = parts[1]
    nums = parts[2].strip().split()
    
    if len(nums) < 4:
        print(f'Ошибка: недостаточно данных для обитаемой планеты {description}')
        return None
    
    date = nums[0]
    if not is_valid_date(date):
        print(f'Ошибка: неверный формат даты {date}')
        return None

    try:
        radius = float(nums[1])
        temperature = float(nums[2])
        habitability_score = float(nums[3])
    except ValueError:
        print(f'Ошибка: числовые данные некорректны: {nums[1]}, {nums[2]}, {nums[3]}')
        return None
        
    if radius <= 0:
        print(f'Ошибка: радиус должен быть положительным: {radius}')
        return None

    return HabitablePlanet(name, date, radius, temperature, habitability_score)

def parse_mining_planet(description):
    """Создает объект MiningPlanet из строки"""
    parts = description.split('"')
    if len(parts) < 5:
        print(f'Ошибка: недостаточно кавычек для добывающей планеты {description}')
        return None
    
    name = parts[1]
    nums = parts[2].strip().split()
    
    if len(nums) < 2:
        print(f'Ошибка: недостаточно числовых данных {description}')
        return None
    
    date = nums[0]
    if not is_valid_date(date):
        print(f'Ошибка: неверный формат даты {date}')
        return None

    try:
        radius = float(nums[1])
    except ValueError:
        print(f'Ошибка: радиус не число: {nums[1]}')
        return None
        
    if radius <= 0:
        print(f'Ошибка: радиус должен быть положительным: {radius}')
        return None

    resource = parts[3]
    difficulty = parts[4].strip()
    
    return MiningPlanet(name, date, radius, resource, difficulty)


planet_descriptions = [
    # Обычные планеты (обрабатываются parse_planet)
    '"Меркурий" 1631.11.07 2439.7',
    '"Венера" 1761.06.06 6051.8',
    '"Марс" 1659.09.03 3389.5',
    '"Плутон" 1930.02.18',                   # нет радиуса
    'Марс 1659.09.03 3389.5',                # нет кавычек
    '"Нептун" 1846.09.23 not_a_number',      # радиус не число
    '"Уран" 1781.03.13 -25559.0',             # радиус отрицательный

    # Обитаемые планеты (обрабатываются parse_habitable_planet)
    '"Земля" 0001.01.01 6371.0 15.0 0.9',
    '"Кеплер-186f" 2014.04.17 9700.0 -85.0 0.6',
    

    # Добывающие планеты (обрабатываются parse_mining_planet)  
    '"Церера" 1801.01.01 946.0 "вода" "легкая"',
    '"Эрида" 2005.01.05 1163.0 "железо" "средняя"'
]


"""def np(planet_list):
    if not planet_list:
        return None
    
    
    planet_with_max_radius = max(planet_list, key=lambda planet: planet._m_discovery_date)
    
    return planet_with_max_radius

def g(planet_list):
    
    planets_after_1700 = []
    reference_date = datetime(1700, 1, 1)
    
    for planet in planet_list:
        
        date_parts = planet._m_discovery_date.split('.')
        year, month, day = int(date_parts[0]), int(date_parts[1]), int(date_parts[2])
        planet_date = datetime(year, month, day)
       
        if planet_date > reference_date:
            planets_after_1700.append(planet)
    
    return planets_after_1700
"""

valid_planets = []
for desc in planet_descriptions:
    planet = None
    if not planet:
        planet = parse_planet(desc)
    if not planet:
        planet = parse_habitable_planet(desc)
    if not planet:
        planet = parse_mining_planet(desc)
    if planet:
        valid_planets.append(planet)
        print(planet)

"""
planets_after_1700 = g(valid_planets)

if planets_after_1700:
    for planet in planets_after_1700:
        print(f"{planet}")
else:
    print("Нет планет")
"""
class HabitablePlanet:
    """Потенциально обитаемая планета"""
    def __init__(self, name, discovery_date, radius, temperature, habitability_score):
        self._m_name = name
        self._m_discovery_date = discovery_date
        self._m_radius = radius
        self.temperature = temperature          # дробное - средняя температура
        self.habitability_score = habitability_score  # дробное - шанс обитаемости

    def __str__(self):
        return f'{self._m_name}: открыта {self._m_discovery_date}, радиус {self._m_radius} км, температура: {self.temperature}°C, шанс жизни: {self.habitability_score}'

class MiningPlanet:
    """Планета для добычи ресурсов"""
    def __init__(self, name, discovery_date, radius, main_resource, mining_difficulty):
        self._m_name = name
        self._m_discovery_date = discovery_date
        self._m_radius = radius
        self.main_resource = main_resource      # строка - основной ресурс
        self.mining_difficulty = mining_difficulty  # строка - сложность добычи

    def __str__(self):
        return f'{self._m_name}: открыта {self._m_discovery_date}, радиус {self._m_radius} км, ресурс: {self.main_resource}, сложность добычи: {self.mining_difficulty}'
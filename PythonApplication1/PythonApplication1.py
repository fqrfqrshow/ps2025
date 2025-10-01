from datetime import datetime


class Planet:
    def __init__(self, name, discovery_date, radius, mass, distance_to_sun=None):
        self._m_name = name
        self._m_discovery_date = discovery_date
        self._m_radius = radius
        self._m_mass = mass
        self._m_distance_to_sun = distance_to_sun  # НОВОЕ ПОЛЕ

    def __str__(self):
        distance_info = f", расстояние до Солнца: {self._m_distance_to_sun} км" if self._m_distance_to_sun else ""
        return f'{self._m_name}: открыта {self._m_discovery_date}, радиус {self._m_radius} км, масса: {self._m_mass}{distance_info}'

def is_valid_date(date_str):
    parts = date_str.split('.')
    if len(parts) != 3:
        return False
    year, month, day = parts
    return year.isdigit() and month.isdigit() and day.isdigit()
"""
mas = [1,1,2,1,2,2,2,1]
def n(mas):
    if not mas:
        return 0
    max_num = max(mas)
    return mas.count(max_num)
"""
def extract_name_and_data(description):
    """Извлекает имя и данные из строки."""
    parts = description.split('"')
    if len(parts) < 3:
        return None, None
    name = parts[1]
    data = parts[2].strip().split()
    return name, data

def validate_radius(radius_str):
    """Проверяет корректность радиуса."""
    try:
        radius = float(radius_str)
        return radius if radius > 0 else None
    except ValueError:
        return None

def parse_planet(description):
    """Создает объект Planet из строки."""
    name, data = extract_name_and_data(description)
    if not name or not data or len(data) < 3:
        return None
    
    date = data[0]
    if not is_valid_date(date):
        return None

    radius = validate_radius(data[1])
    if not radius:
        return None

    try:
        mass = float(data[2])
        
    except ValueError:
        return None

    return Planet(name, date, radius, mass)  

def extract_habitable_data(description):
    """Извлекает данные для обитаемой планеты."""
    parts = description.split('"')
    if len(parts) < 3:
        return None, None
    name = parts[1]
    nums = parts[2].strip().split()
    return name, nums

def validate_habitable_data(name, nums):
    """Проверяет данные для обитаемой планеты."""
    if not name or not nums or len(nums) < 4:
        return False
    return True


def parse_habitable_planet(description):
    """Создает объект HabitablePlanet из строки."""
    name, nums = extract_habitable_data(description)
    
    if not validate_habitable_data(name, nums):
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

def extract_mining_data(description):
    """Извлекает данные для добывающей планеты."""
    parts = description.split('"')
    if len(parts) < 5:
        return None, None, None, None
    name = parts[1]
    nums = parts[2].strip().split()
    resource = parts[3]
    difficulty = parts[4].strip()
    return name, nums, resource, difficulty


def validate_mining_data(name, nums, resource, difficulty):
    """Проверяет данные для добывающей планеты."""
    if not name or not nums or len(nums) < 2 or not resource or not difficulty:
        return False
    return True


def parse_mining_planet(description):
    """Создает объект MiningPlanet из строки."""
    name, nums, resource, difficulty = extract_mining_data(description)
    
    if not validate_mining_data(name, nums, resource, difficulty):
        print(f'Ошибка: недостаточно данных для добывающей планеты {description}')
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
    def __init__(self, name, discovery_date, radius, mass, temperature, habitability_score, distance_to_sun=None):
        self._m_name = name
        self._m_discovery_date = discovery_date
        self._m_radius = radius
        self._m_mass = mass
        self.temperature = temperature
        self.habitability_score = habitability_score
        self._m_distance_to_sun = distance_to_sun  # НОВОЕ ПОЛЕ

    def __str__(self):
        distance_info = f", расстояние до Солнца: {self._m_distance_to_sun} км" if self._m_distance_to_sun else ""
        return f'{self._m_name}: открыта {self._m_discovery_date}, радиус {self._m_radius} км, масса: {self._m_mass}, температура: {self.temperature}°C, шанс жизни: {self.habitability_score}{distance_info}'

class MiningPlanet:
    def __init__(self, name, discovery_date, radius, mass, main_resource, mining_difficulty, distance_to_sun=None):
        self._m_name = name
        self._m_discovery_date = discovery_date
        self._m_radius = radius
        self._m_mass = mass
        self.main_resource = main_resource
        self.mining_difficulty = mining_difficulty
        self._m_distance_to_sun = distance_to_sun  # НОВОЕ ПОЛЕ

    def __str__(self):
        distance_info = f", расстояние до Солнца: {self._m_distance_to_sun} км" if self._m_distance_to_sun else ""
        return f'{self._m_name}: открыта {self._m_discovery_date}, радиус {self._m_radius} км, масса: {self._m_mass}, ресурс: {self.main_resource}, сложность добычи: {self.mining_difficulty}{distance_info}'
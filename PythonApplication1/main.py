from datetime import datetime

# ==================== КЛАСС ПЛАНЕТЫ (МОДЕЛЬ) ====================
class Planet:
    def __init__(self, name, discovery_date, radius, mass, distance_to_sun=None):
        self._validate_parameters(name, discovery_date, radius, mass, distance_to_sun)
        self._m_name = name
        self._m_discovery_date = discovery_date
        self._m_radius = radius
        self._m_mass = mass
        self._m_distance_to_sun = distance_to_sun

    def _validate_parameters(self, name, date, radius, mass, distance):
        """Валидация параметров"""
        if not name:
            raise ValueError("Имя планеты не может быть пустым")
        if not self._is_valid_date(date):
            raise ValueError(f"Неверный формат даты: {date}")
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным")
        if mass <= 0:
            raise ValueError("Масса должна быть положительной")

    def _is_valid_date(self, date_str):
        """Проверка даты"""
        try:
            parts = date_str.split('.')
            if len(parts) != 3:
                return False
            year, month, day = map(int, parts)
            datetime(year, month, day)
            return True
        except:
            return False

    def __str__(self):
        distance_info = f", расстояние до Солнца: {self._m_distance_to_sun} км" if self._m_distance_to_sun else ""
        return f'{self._m_name}: открыта {self._m_discovery_date}, радиус {self._m_radius} км, масса: {self._m_mass}{distance_info}'
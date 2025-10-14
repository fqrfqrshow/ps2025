# -*- coding: utf-8 -*-
from datetime import datetime

class InvalidPlanetDataError(Exception):
    pass

class BasePlanet:
    def __init__(self, name, discovery_date, radius, mass, distance_to_sun=None):
        self.name = name
        self.discovery_date = discovery_date
        self.radius = radius
        self.mass = mass
        self.distance_to_sun = distance_to_sun

    def get_data(self):
        return {
            "name": self.name,
            "date": self.discovery_date,
            "radius": self.radius,
            "mass": self.mass,
            "distance": self.distance_to_sun
        }

class Planet(BasePlanet):
    pass

class HabitablePlanet(BasePlanet):
    def __init__(self, name, discovery_date, radius, mass, temperature, habitability_score, distance_to_sun=None):
        super().__init__(name, discovery_date, radius, mass, distance_to_sun)
        self.temperature = temperature
        self.habitability_score = habitability_score

    def get_data(self):
        data = super().get_data()
        data.update({
            "temperature": self.temperature,
            "habitability": self.habitability_score
        })
        return data

class MiningPlanet(BasePlanet):
    def __init__(self, name, discovery_date, radius, mass, resource, difficulty, distance_to_sun=None):
        super().__init__(name, discovery_date, radius, mass, distance_to_sun)
        self.resource = resource
        self.difficulty = difficulty

    def get_data(self):
        data = super().get_data()
        data.update({
            "resource": self.resource,
            "difficulty": self.difficulty
        })
        return data

def is_valid_date(date_str):
    try:
        datetime.strptime(date_str, "%Y.%m.%d")
        return True
    except ValueError:
        return False

def parse_planet(description):
    try:
        parts = description.split('"')
        name = parts[1]
        data = parts[2].strip().split()
        if len(data) < 3:
            raise InvalidPlanetDataError("Недостаточно данных")

        date, radius, mass = data[0], float(data[1]), float(data[2])
        if not is_valid_date(date) or radius <= 0:
            raise InvalidPlanetDataError("Неверные данные")

        return Planet(name, date, radius, mass)
    except Exception:
        return None

def parse_habitable_planet(description):
    try:
        parts = description.split('"')
        name = parts[1]
        data = parts[2].strip().split()
        if len(data) < 5:
            raise InvalidPlanetDataError("Недостаточно данных")

        date = data[0]
        radius = float(data[1])
        mass = float(data[2])
        temperature = float(data[3])
        score = float(data[4])
        if not is_valid_date(date) or radius <= 0:
            raise InvalidPlanetDataError("Неверные данные")

        return HabitablePlanet(name, date, radius, mass, temperature, score)
    except Exception:
        return None

def parse_mining_planet(description):
    try:
        parts = description.split('"')
        name = parts[1]
        data = parts[2].strip().split()
        resource = parts[3]
        difficulty = parts[4].strip()
        if len(data) < 3:
            raise InvalidPlanetDataError("Недостаточно данных")

        date = data[0]
        radius = float(data[1])
        mass = float(data[2])
        if not is_valid_date(date) or radius <= 0:
            raise InvalidPlanetDataError("Неверные данные")

        return MiningPlanet(name, date, radius, mass, resource, difficulty)
    except Exception:
        return None

# -*- coding: utf-8 -*-
import unittest
from datetime import datetime
from model import (
    parse_planet,
    parse_habitable_planet,
    parse_mining_planet,
    InvalidPlanetDataError
)

class TestPlanetParsing(unittest.TestCase):
    # Обычные планеты — корректные данные
    def test_planet_valid(self):
        desc = '"Марс" 1659.09.03 3389.5 6.42e23'
        planet = parse_planet(desc)
        self.assertEqual(planet.name, "Марс")
        self.assertEqual(planet.discovery_date, "1659.09.03")

    # Обычные планеты — ошибки
    def test_planet_invalid_date_format(self):
        desc = '"Марс" 1659-09-03 3389.5 6.42e23'  # неверный формат даты
        self.assertRaises(InvalidPlanetDataError, parse_planet, desc)

    def test_planet_missing_fields(self):
        desc = '"Венера" 1761.06.06 6051.8'  # отсутствует масса
        self.assertRaises(InvalidPlanetDataError, parse_planet, desc)

    def test_planet_invalid_mass(self):
        desc = '"Венера" 1761.06.06 6051.8 mass'  # некорректное значение массы
        self.assertRaises(InvalidPlanetDataError, parse_planet, desc)

    # Обитаемые планеты — корректные данные
    def test_habitable_valid(self):
        desc = '"Земля" 0001.01.01 6371.0 5.97e24 15.0 0.9'
        planet = parse_habitable_planet(desc)
        self.assertEqual(planet.name, "Земля")
        self.assertEqual(planet.temperature, 15.0)

    def test_habitable_negative_temp(self):
        desc = '"Кеплер-186f" 2014.04.17 9700.0 2.5e25 -85.0 0.6'
        planet = parse_habitable_planet(desc)
        self.assertEqual(planet.name, "Кеплер-186f")
        self.assertEqual(planet.temperature, -85.0)

    # Обитаемые планеты — ошибки
    def test_habitable_missing_fields(self):
        desc = '"Земля" 0001.01.01 6371.0 5.97e24'  # отсутствует температура и балл
        self.assertRaises(InvalidPlanetDataError, parse_habitable_planet, desc)

    def test_habitable_invalid_score(self):
        desc = '"Земля" 0001.01.01 6371.0 5.97e24 15.0 score'  # некорректный балл
        self.assertRaises(InvalidPlanetDataError, parse_habitable_planet, desc)

    def test_habitable_invalid_temperature(self):
        desc = '"Земля" 0001.01.01 6371.0 5.97e24 temp 0.9'  # некорректная температура
        self.assertRaises(InvalidPlanetDataError, parse_habitable_planet, desc)

    # Горнодобывающие планеты — корректные данные
    def test_mining_valid(self):
        desc = '"Церера" 1801.01.01 946.0 9.4e20 "вода" "легкая"'
        planet = parse_mining_planet(desc)
        self.assertEqual(planet.name, "Церера")
        self.assertEqual(planet.resource, "вода")
        self.assertEqual(planet.difficulty, "легкая")

    def test_mining_medium(self):
        desc = '"Эрида" 2005.01.05 1163.0 1.66e22 "железо" "средняя"'
        planet = parse_mining_planet(desc)
        self.assertEqual(planet.resource, "железо")
        self.assertEqual(planet.difficulty, "средняя")

    # Горнодобывающие планеты — ошибки
    def test_mining_missing_resource(self):
        desc = '"Церера" 1801.01.01 946.0 9.4e20'  # отсутствует ресурс и сложность
        self.assertRaises(InvalidPlanetDataError, parse_mining_planet, desc)

    def test_mining_empty_difficulty(self):
        desc = '"Церера" 1801.01.01 946.0 9.4e20 "вода" ""'  # пустая сложность
        self.assertRaises(InvalidPlanetDataError, parse_mining_planet, desc)

    def test_mining_invalid_mass(self):
        desc = '"Церера" 1801.01.01 946.0 mass "вода" "легкая"'  # некорректная масса
        self.assertRaises(InvalidPlanetDataError, parse_mining_planet, desc)

    def test_mining_invalid_radius(self):
        desc = '"Церера" 1801.01.01 radius 9.4e20 "вода" "легкая"'  # некорректный радиус
        self.assertRaises(InvalidPlanetDataError, parse_mining_planet, desc)

    def test_mining_invalid_date(self):
        desc = '"Церера" 1801-01-01 946.0 9.4e20 "вода" "легкая"'  # неверный формат даты
        self.assertRaises(InvalidPlanetDataError, parse_mining_planet, desc)

if __name__ == '__main__':
    unittest.main()

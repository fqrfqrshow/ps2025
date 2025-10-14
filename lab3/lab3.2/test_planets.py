# -*- coding: utf-8 -*-
import unittest
from model import parse_planet, parse_habitable_planet, parse_mining_planet

class TestPlanetParsing(unittest.TestCase):
    # Обычные планеты
    def test_valid_planet(self):
        desc = '"Марс" 1659.09.03 3389.5 6.42e23'
        planet = parse_planet(desc)
        self.assertIsNotNone(planet)
        self.assertEqual(planet.name, "Марс")

    def test_invalid_planet_date_format(self):
        desc = '"Марс" 1659-09-03 3389.5 6.42e23'  # неверный формат даты
        planet = parse_planet(desc)
        self.assertIsNone(planet)

    def test_invalid_planet_missing_fields(self):
        desc = '"Венера" 1761.06.06 6051.8'  # не хватает массы
        planet = parse_planet(desc)
        self.assertIsNone(planet)

    # Обитаемые планеты
    def test_valid_habitable(self):
        desc = '"Земля" 0001.01.01 6371.0 5.97e24 15.0 0.9'
        planet = parse_habitable_planet(desc)
        self.assertIsNotNone(planet)
        self.assertEqual(planet.name, "Земля")

    def test_valid_habitable_negative_temp(self):
        desc = '"Кеплер-186f" 2014.04.17 9700.0 2.5e25 -85.0 0.6'
        planet = parse_habitable_planet(desc)
        self.assertIsNotNone(planet)
        self.assertEqual(planet.name, "Кеплер-186f")

    def test_invalid_habitable_missing_fields(self):
        desc = '"Земля" 0001.01.01 6371.0 5.97e24'  # нет температуры и атмосферы
        planet = parse_habitable_planet(desc)
        self.assertIsNone(planet)

    # Горнодобывающие планеты
    def test_valid_mining(self):
        desc = '"Церера" 1801.01.01 946.0 9.4e20 "вода" "легкая"'
        planet = parse_mining_planet(desc)
        self.assertIsNotNone(planet)
        self.assertEqual(planet.resource, "вода")

    def test_valid_mining_heavy(self):
        desc = '"Эрида" 2005.01.05 1163.0 1.66e22 "железо" "средняя"'
        planet = parse_mining_planet(desc)
        self.assertIsNotNone(planet)
        self.assertEqual(planet.resource, "железо")

    def test_invalid_mining_missing_resource(self):
        desc = '"Церера" 1801.01.01 946.0 9.4e20'  # нет ресурса и сложности
        planet = parse_mining_planet(desc)
        self.assertIsNone(planet)

if __name__ == '__main__':
    unittest.main()

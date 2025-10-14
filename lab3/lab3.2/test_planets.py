# -*- coding: utf-8 -*-
import unittest
from model import parse_planet, parse_habitable_planet, parse_mining_planet

class TestPlanetParsing(unittest.TestCase):
    def test_valid_planet(self):
        desc = '"Марс" 1659.09.03 3389.5 6.42e23'
        planet = parse_planet(desc)
        self.assertIsNotNone(planet)
        self.assertEqual(planet.name, "Марс")

    def test_invalid_planet(self):
        desc = '"Марс" 1659-09-03 3389.5 6.42e23'
        planet = parse_planet(desc)
        self.assertIsNone(planet)

    def test_valid_habitable(self):
        desc = '"Земля" 0001.01.01 6371.0 5.97e24 15.0 0.9'
        planet = parse_habitable_planet(desc)
        self.assertIsNotNone(planet)
        self.assertEqual(planet.name, "Земля")

    def test_valid_mining(self):
        desc = '"Церера" 1801.01.01 946.0 9.4e20 "вода" "легкая"'
        planet = parse_mining_planet(desc)
        self.assertIsNotNone(planet)
        self.assertEqual(planet.resource, "вода")

if __name__ == '__main__':
    unittest.main()

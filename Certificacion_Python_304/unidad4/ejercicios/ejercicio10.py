import unittest
"""Convertir grados Celsius a Fahrenheit"""
def Celsius_a_Fahrenheit(Celsius):
    return Celsius * 9 / 5 + 32
class PruebaTemperatura(unittest.TestCase):
    def test_cero_grados(self):
        self.assertEqual(Celsius_a_Fahrenheit(0),32)
    def test_temperatura_decimal(self):
        self.assertAlmostEqual(Celsius_a_Fahrenheit(37.2),98.96)
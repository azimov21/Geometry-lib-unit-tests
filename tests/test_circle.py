import sys
sys.path.append('..')

import unittest
import math
from circle import area, perimeter


class CircleTestCase(unittest.TestCase):

    def test_area_positive(self):
        '''
        Проверяет вычисление площади круга при положительном значении радиуса.

        Параметры на вход:
        r = 5 (float) - радиус окружности

        Ожидаемый результат:
        area = π * 5^2 (float)
        '''
        result = area(5)
        self.assertAlmostEqual(result, math.pi * 25)

    def test_area_zero(self):
        '''
        Проверяет вычисление площади круга при нулевом радиусе.

        Параметры на вход:
        r = 0 (float) - радиус окружности

        Ожидаемый результат:
        area = π * 0^2 = 0 (float)
        '''
        result = area(0)
        self.assertEqual(result, 0)

    def test_area_negative(self):
        '''
        Проверяет вычисление площади круга при отрицательном значении радиуса.
        В математике радиус не может быть отрицательным, но функция должна
        корректно обрабатывать такой ввод.

        Параметры на вход:
        r = -5 (float) - радиус окружности

        Ожидаемый результат:
        area = π * (-5)^2 = 78.53981633974483 (float)
        '''
        result = area(-5)
        self.assertAlmostEqual(result, math.pi * 25)

    def test_area_string(self):
        '''
        Проверяет реакцию функции на передачу строки вместо числа.
        Ожидается TypeError.

        Параметры на вход:
        r = "5" (str) - строка вместо числа

        Ожидаемый результат:
        TypeError
        '''
        with self.assertRaises(TypeError):
            area("5")

    def test_perimeter_positive(self):
        '''
        Проверяет вычисление длины окружности при положительном значении радиуса.

        Параметры на вход:
        r = 3 (float) - радиус окружности

        Ожидаемый результат:
        perimeter = 2 * π * 3 (float)
        '''
        result = perimeter(3)
        self.assertAlmostEqual(result, 2 * math.pi * 3)

    def test_perimeter_zero(self):
        '''
        Проверяет вычисление длины окружности при нулевом радиусе.

        Параметры на вход:
        r = 0 (float) - радиус окружности

        Ожидаемый результат:
        perimeter = 2 * π * 0 = 0 (float)
        '''
        result = perimeter(0)
        self.assertEqual(result, 0)

    def test_perimeter_negative(self):
        '''
        Проверяет вычисление длины окружности при отрицательном значении радиуса.

        Параметры на вход:
        r = -3 (float) - радиус окружности

        Ожидаемый результат:
        perimeter = 2 * π * (-3) = -18.84955592153876 (float)
        '''
        result = perimeter(-3)
        self.assertAlmostEqual(result, 2 * math.pi * -3)

    def test_perimeter_string(self):
        '''
        Проверяет реакцию функции на передачу строки вместо числа.
        Ожидается TypeError.

        Параметры на вход:
        r = "3" (str) - строка вместо числа

        Ожидаемый результат:
        TypeError
        '''
        with self.assertRaises(TypeError):
            perimeter("3")


if __name__ == '__main__':
    unittest.main()
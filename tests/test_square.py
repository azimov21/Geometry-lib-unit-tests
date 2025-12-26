import sys
sys.path.append('..')

import unittest
from square import area, perimeter


class SquareTestCase(unittest.TestCase):

    def test_area_positive(self):
        '''
        Проверяет вычисление площади квадрата при положительном значении стороны.

        Параметры на вход:
        a = 9 (float) - длина стороны квадрата

        Ожидаемый результат:
        area = 9 * 9 = 81 (float)
        '''
        result = area(9)
        self.assertEqual(result, 81)

    def test_area_zero(self):
        '''
        Проверяет вычисление площади квадрата при нулевой стороне.

        Параметры на вход:
        a = 0 (float) - длина стороны квадрата

        Ожидаемый результат:
        area = 0 * 0 = 0 (float)
        '''
        result = area(0)
        self.assertEqual(result, 0)

    def test_area_negative(self):
        '''
        Проверяет вычисление площади квадрата при отрицательном значении стороны.

        Параметры на вход:
        a = -9 (float) - длина стороны квадрата

        Ожидаемый результат:
        area = (-9) * (-9) = 81 (float)
        '''
        result = area(-9)
        self.assertEqual(result, 81)

    def test_area_string(self):
        '''
        Проверяет вычисление площади квадрата при передаче строки.
        В Python умножение строки на строку вызывает TypeError.

        Параметры на вход:
        a = "9" (str) - строка

        Ожидаемый результат:
        TypeError (при попытке умножения строки на строку)
        '''
        with self.assertRaises(TypeError):
            area("9")

    def test_perimeter_positive(self):
        '''
        Проверяет вычисление периметра квадрата при положительном значении стороны.

        Параметры на вход:
        a = 9 (float) - длина стороны квадрата

        Ожидаемый результат:
        perimeter = 4 * 9 = 36 (float)
        '''
        result = perimeter(9)
        self.assertEqual(result, 36)

    def test_perimeter_zero(self):
        '''
        Проверяет вычисление периметра квадрата при нулевой стороне.

        Параметры на вход:
        a = 0 (float) - длина стороны квадрата

        Ожидаемый результат:
        perimeter = 4 * 0 = 0 (float)
        '''
        result = perimeter(0)
        self.assertEqual(result, 0)

    def test_perimeter_negative(self):
        '''
        Проверяет вычисление периметра квадрата при отрицательном значении стороны.

        Параметры на вход:
        a = -9 (float) - длина стороны квадрата

        Ожидаемый результат:
        perimeter = 4 * (-9) = -36 (float)
        '''
        result = perimeter(-9)
        self.assertEqual(result, -36)

    def test_perimeter_string(self):
        '''
        Проверяет вычисление периметра квадрата при передаче строки.
        В Python умножение числа на строку приводит к повторению строки.

        Параметры на вход:
        a = "9" (str) - строка

        Ожидаемый результат:
        perimeter = 4 * "9" = "9999" (str)
        '''
        result = perimeter("9")
        self.assertEqual(result, "9999")


if __name__ == '__main__':
    unittest.main()
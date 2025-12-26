import sys
sys.path.append('..')

import unittest
from rectangle import area, perimeter


class RectangleTestCase(unittest.TestCase):

    def test_area_positive(self):
        '''
        Проверяет вычисление площади прямоугольника при положительных значениях сторон.

        Параметры на вход:
        a = 4 (float) - ширина прямоугольника
        b = 10 (float) - высота прямоугольника

        Ожидаемый результат:
        area = 4 * 10 = 40 (float)
        '''
        result = area(4, 10)
        self.assertEqual(result, 40)

    def test_area_zero(self):
        '''
        Проверяет вычисление площади прямоугольника при нулевой стороне.

        Параметры на вход:
        a = 0 (float) - ширина прямоугольника
        b = 10 (float) - высота прямоугольника

        Ожидаемый результат:
        area = 0 * 10 = 0 (float)
        '''
        result = area(0, 10)
        self.assertEqual(result, 0)

    def test_area_negative(self):
        '''
        Проверяет вычисление площади прямоугольника при отрицательном значении стороны.

        Параметры на вход:
        a = -4 (float) - ширина прямоугольника
        b = 10 (float) - высота прямоугольника

        Ожидаемый результат:
        area = (-4) * 10 = -40 (float)
        '''
        result = area(-4, 10)
        self.assertEqual(result, -40)

    def test_area_string(self):
        '''
        Проверяет вычисление площади прямоугольника при передаче строки в качестве ширины.
        В Python умножение строки на целое число приводит к повторению строки.

        Параметры на вход:
        a = "4" (str) - строка
        b = 10 (int) - высота прямоугольника

        Ожидаемый результат:
        area = "4" * 10 = "4444444444" (str)
        '''
        result = area("4", 10)
        self.assertEqual(result, "4444444444")

    def test_perimeter_positive(self):
        '''
        Проверяет вычисление периметра прямоугольника при положительных значениях сторон.

        Параметры на вход:
        a = 4 (float) - ширина прямоугольника
        b = 10 (float) - высота прямоугольника

        Ожидаемый результат:
        perimeter = 2 * (4 + 10) = 28 (float)
        '''
        result = perimeter(4, 10)
        self.assertEqual(result, 28)

    def test_perimeter_zero(self):
        '''
        Проверяет вычисление периметра прямоугольника при нулевой стороне.

        Параметры на вход:
        a = 0 (float) - ширина прямоугольника
        b = 10 (float) - высота прямоугольника

        Ожидаемый результат:
        perimeter = 2 * (0 + 10) = 20 (float)
        '''
        result = perimeter(0, 10)
        self.assertEqual(result, 20)

    def test_perimeter_negative(self):
        '''
        Проверяет вычисление периметра прямоугольника при отрицательном значении стороны.

        Параметры на вход:
        a = -4 (float) - ширина прямоугольника
        b = 10 (float) - высота прямоугольника

        Ожидаемый результат:
        perimeter = 2 * ((-4) + 10) = 12 (float)
        '''
        result = perimeter(-4, 10)
        self.assertEqual(result, 12)

    def test_perimeter_string(self):
        '''
        Проверяет вычисление периметра прямоугольника при передаче строки в качестве ширины.
        В Python сложение строки и числа вызывает TypeError.

        Параметры на вход:
        a = "4" (str) - строка
        b = 10 (int) - высота прямоугольника

        Ожидаемый результат:
        TypeError (при попытке сложения строки и числа)
        '''
        with self.assertRaises(TypeError):
            perimeter("4", 10)


if __name__ == '__main__':
    unittest.main()
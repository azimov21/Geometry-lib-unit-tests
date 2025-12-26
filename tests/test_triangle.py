import sys
sys.path.append('..')

import unittest
from triangle import area, perimeter


class TriangleTestCase(unittest.TestCase):

    def test_area_positive(self):
        '''
        Проверяет вычисление площади треугольника при положительных значениях.

        Параметры на вход:
        a = 2 (float) - основание треугольника
        h = 3 (float) - высота треугольника

        Ожидаемый результат:
        area = (2 * 3) / 2 = 3.0 (float)
        '''
        result = area(2, 3)
        self.assertEqual(result, 3.0)

    def test_area_zero(self):
        '''
        Проверяет вычисление площади треугольника при нулевом основании.

        Параметры на вход:
        a = 0 (float) - основание треугольника
        h = 5 (float) - высота треугольника

        Ожидаемый результат:
        area = (0 * 5) / 2 = 0 (float)
        '''
        result = area(0, 5)
        self.assertEqual(result, 0)

    def test_area_negative(self):
        '''
        Проверяет вычисление площади треугольника при отрицательном основании.

        Параметры на вход:
        a = -2 (float) - основание треугольника
        h = 3 (float) - высота треугольника

        Ожидаемый результат:
        area = (-2 * 3) / 2 = -3.0 (float)
        '''
        result = area(-2, 3)
        self.assertEqual(result, -3.0)

    def test_area_string(self):
        '''
        Проверяет реакцию функции на передачу строки вместо числа.
        Ожидается TypeError.

        Параметры на вход:
        a = "2" (str) - строка вместо числа
        h = 3 (float) - высота треугольника

        Ожидаемый результат:
        TypeError
        '''
        with self.assertRaises(TypeError):
            area("2", 3)

    def test_perimeter_positive(self):
        '''
        Проверяет вычисление периметра треугольника при положительных значениях сторон.

        Параметры на вход:
        a = 3 (float) - первая сторона
        b = 4 (float) - вторая сторона
        c = 5 (float) - третья сторона

        Ожидаемый результат:
        perimeter = 3 + 4 + 5 = 12.0 (float)
        '''
        result = perimeter(3, 4, 5)
        self.assertEqual(result, 12.0)

    def test_perimeter_zero(self):
        '''
        Проверяет вычисление периметра треугольника при нулевой стороне.

        Параметры на вход:
        a = 0 (float) - первая сторона
        b = 4 (float) - вторая сторона
        c = 5 (float) - третья сторона

        Ожидаемый результат:
        perimeter = 0 + 4 + 5 = 9.0 (float)
        '''
        result = perimeter(0, 4, 5)
        self.assertEqual(result, 9.0)

    def test_perimeter_negative(self):
        '''
        Проверяет вычисление периметра треугольника при отрицательной стороне.

        Параметры на вход:
        a = -3 (float) - первая сторона
        b = 4 (float) - вторая сторона
        c = 5 (float) - третья сторона

        Ожидаемый результат:
        perimeter = (-3) + 4 + 5 = 6.0 (float)
        '''
        result = perimeter(-3, 4, 5)
        self.assertEqual(result, 6.0)

    def test_perimeter_string(self):
        '''
        Проверяет реакцию функции на передачу строки вместо числа.
        Ожидается TypeError.

        Параметры на вход:
        a = "3" (str) - строка вместо числа
        b = 4 (float) - вторая сторона
        c = 5 (float) - третья сторона

        Ожидаемый результат:
        TypeError
        '''
        with self.assertRaises(TypeError):
            perimeter("3", 4, 5)


if __name__ == '__main__':
    unittest.main()
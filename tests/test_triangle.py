import sys
sys.path.append('..')

import unittest
from triangle import area, perimeter


class TriangleTestCase(unittest.TestCase):
    """
    Класс для тестирования функций вычисления площади и периметра треугольника.
    """

    def test_area_normal(self):
        """
        Проверяет вычисление площади треугольника для положительных значений основания и высоты.
        
        Входные данные:
            a = 2 (float) - длина основания треугольника
            h = 3 (float) - высота треугольника
        
        Ожидаемый результат:
            area = (2 * 3) / 2 = 3.0 (float)
        """
        result = area(2, 3)
        self.assertEqual(result, 3.0)

    def test_area_zero(self):
        """
        Проверяет вычисление площади треугольника при нулевых значениях.
        
        Входные данные:
            a = 0 (float) - длина основания треугольника
            h = 5 (float) - высота треугольника
        
        Ожидаемый результат:
            area = (0 * 5) / 2 = 0 (float)
        """
        result = area(0, 5)
        self.assertEqual(result, 0)

    def test_perimeter_normal(self):
        """
        Проверяет вычисление периметра треугольника для положительных значений сторон.
        
        Входные данные:
            a = 3 (float) - первая сторона треугольника
            b = 4 (float) - вторая сторона треугольника
            c = 5 (float) - третья сторона треугольника
        
        Ожидаемый результат:
            perimeter = 3 + 4 + 5 = 12.0 (float)
        """
        result = perimeter(3, 4, 5)
        self.assertEqual(result, 12.0)


if __name__ == "__main__":
    unittest.main()
import sys
sys.path.append('..')

import unittest
from rectangle import area, perimeter


class RectangleTestCase(unittest.TestCase):
    """
    Класс для тестирования функций вычисления площади и периметра прямоугольника.
    """

    def test_area_normal(self):
        """
        Проверяет вычисление площади прямоугольника для положительных значений сторон.
        
        Входные данные:
            a = 4 (float) - ширина прямоугольника
            b = 10 (float) - высота прямоугольника
        
        Ожидаемый результат:
            area = 4 * 10 = 40.0 (float)
        """
        result = area(4, 10)
        self.assertEqual(result, 40.0)

    def test_area_zero(self):
        """
        Проверяет вычисление площади прямоугольника при нулевых сторонах.
        
        Входные данные:
            a = 0 (float) - ширина прямоугольника
            b = 10 (float) - высота прямоугольника
        
        Ожидаемый результат:
            area = 0 * 10 = 0 (float)
        """
        result = area(0, 10)
        self.assertEqual(result, 0)

    def test_perimeter_normal(self):
        """
        Проверяет вычисление периметра прямоугольника для положительных значений сторон.
        
        Входные данные:
            a = 4 (float) - ширина прямоугольника
            b = 10 (float) - высота прямоугольника
        
        Ожидаемый результат:
            perimeter = 2 * (4 + 10) = 28.0 (float)
        """
        result = perimeter(4, 10)
        self.assertEqual(result, 28.0)


if __name__ == "__main__":
    unittest.main()
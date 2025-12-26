import sys
sys.path.append('..')

import unittest
from square import area, perimeter


class SquareTestCase(unittest.TestCase):
    """
    Класс для тестирования функций вычисления площади и периметра квадрата.
    """

    def test_area_normal(self):
        """
        Проверяет вычисление площади квадрата для положительного значения стороны.
        
        Входные данные:
            a = 9 (float) - длина стороны квадрата
        
        Ожидаемый результат:
            area = 9 * 9 = 81.0 (float)
        """
        result = area(9)
        self.assertEqual(result, 81.0)

    def test_area_zero(self):
        """
        Проверяет вычисление площади квадрата при нулевой стороне.
        
        Входные данные:
            a = 0 (float) - длина стороны квадрата
        
        Ожидаемый результат:
            area = 0 * 0 = 0 (float)
        """
        result = area(0)
        self.assertEqual(result, 0)

    def test_perimeter_normal(self):
        """
        Проверяет вычисление периметра квадрата для положительного значения стороны.
        
        Входные данные:
            a = 9 (float) - длина стороны квадрата
        
        Ожидаемый результат:
            perimeter = 4 * 9 = 36.0 (float)
        """
        result = perimeter(9)
        self.assertEqual(result, 36.0)

    def test_perimeter_zero(self):
        """
        Проверяет вычисление периметра квадрата при нулевой стороне.
        
        Входные данные:
            a = 0 (float) - длина стороны квадрата
        
        Ожидаемый результат:
            perimeter = 4 * 0 = 0 (float)
        """
        result = perimeter(0)
        self.assertEqual(result, 0)


if __name__ == "__main__":
    unittest.main()
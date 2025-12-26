import sys
sys.path.append('..')

import unittest
import math
from circle import area, perimeter


class CircleTestCase(unittest.TestCase):
    """
    Класс для тестирования функций вычисления площади и периметра круга.
    """

    def test_area_normal(self):
        """
        Проверяет вычисление площади круга для стандартных положительных значений радиуса.
        
        Входные данные:
            r = 5 (float) - радиус круга
        
        Ожидаемый результат:
            area = π * 5^2 = 78.53981633974483 (float)
        """
        result = area(5)
        self.assertAlmostEqual(result, math.pi * 25)

    def test_area_zero(self):
        """
        Проверяет вычисление площади круга при нулевом радиусе.
        
        Входные данные:
            r = 0 (float) - радиус круга
        
        Ожидаемый результат:
            area = π * 0^2 = 0 (float)
        """
        result = area(0)
        self.assertEqual(result, 0)

    def test_perimeter_normal(self):
        """
        Проверяет вычисление периметра круга для стандартных положительных значений радиуса.
        
        Входные данные:
            r = 5 (float) - радиус круга
        
        Ожидаемый результат:
            perimeter = 2 * π * 5 = 31.41592653589793 (float)
        """
        result = perimeter(5)
        self.assertAlmostEqual(result, 2 * math.pi * 5)

    def test_perimeter_zero(self):
        """
        Проверяет вычисление периметра круга при нулевом радиусе.
        
        Входные данные:
            r = 0 (float) - радиус круга
        
        Ожидаемый результат:
            perimeter = 2 * π * 0 = 0 (float)
        """
        result = perimeter(0)
        self.assertEqual(result, 0)


if __name__ == "__main__":
    unittest.main()
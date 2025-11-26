import unittest
import math

from rectangle import area as rect_area, perimeter as rect_perimeter
from circle import area as circle_area, perimeter as circle_perimeter
from triangle import area as triangle_area, perimeter as triangle_perimeter
from square import area as square_area, perimeter as square_perimeter

class TestCircle(unittest.TestCase):
    
    def test_area_normal(self):
        res = circle_area(2)
        self.assertAlmostEqual(res, math.pi * 4)
        res = circle_area(1.1)
        self.assertAlmostEqual(res, math.pi * 1.21)
    
    def test_perimeter_normal(self):
        res = circle_perimeter(5)
        self.assertAlmostEqual(res, 2 * math.pi * 5)
        res = circle_perimeter(2.5)
        self.assertAlmostEqual(res, 2 * math.pi * 2.5)
    
    def test_area_zero(self):
        res = circle_area(0)
        self.assertEqual(res, 0)
    
    def test_perimeter_zero(self):
        res = circle_perimeter(0)
        self.assertEqual(res, 0)


class TestTriangle(unittest.TestCase):
    
    def test_area_normal(self):
        res = triangle_area(3, 4)
        self.assertAlmostEqual(res, 6)
        
        res = triangle_area(3, math.sqrt(3))
        self.assertAlmostEqual(res, 3 * math.sqrt(3) / 2)
    
    def test_perimeter_normal(self):
        res = triangle_perimeter(1, 2, 3)
        self.assertEqual(res, 6)
        res = triangle_perimeter(1, 1, 1)
        self.assertEqual(res, 3)
    
    def test_area_zero(self):
        res = triangle_area(0, 2)
        self.assertAlmostEqual(res, 0)
        res = triangle_area(3, 0)
        self.assertAlmostEqual(res, 0)


class TestSquare(unittest.TestCase):

    def test_area_normal(self):
        res = square_area(2)
        self.assertAlmostEqual(res, 4)
        res = square_area(1.5)
        self.assertAlmostEqual(res, 2.25)
    
    def test_perimeter_normal(self):
        res = square_perimeter(5)
        self.assertAlmostEqual(res, 20)
        res = square_perimeter(2.5)
        self.assertAlmostEqual(res, 10)

    def test_area_zero(self):
        res = square_area(0)
        self.assertEqual(res, 0)


class TestRectangle(unittest.TestCase):

    def test_zero_mul(self):
        res = rect_area(10, 0)
        self.assertEqual(res, 0)
    
    def test_square_mul(self):
        res = rect_area(10, 10)
        self.assertEqual(res, 100)
    
    def test_normal_mul(self):
        res = rect_area(10, 5)
        self.assertEqual(res, 50)
        res = rect_area(1.5, 4)
        self.assertEqual(res, 6)
    
    def test_normal_sum(self):
        res = rect_perimeter(10, 5)
        self.assertEqual(res, 30)
        res = rect_perimeter(5, 4.5)
        self.assertEqual(res, 19)


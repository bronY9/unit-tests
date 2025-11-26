import math
import unittest


def area(r):
    ''' 
    Возвращает значение площади круга
    
        Параметры:
            r (float): значение радиуса
                            
        Возвращаемое значение:
            area (float): Значение площади по радиусу 
    
    '''
    return math.pi * r * r


def perimeter(r):
    '''
    Возвращает значение периметра круга 
    
        Параметры:
            r (float): значение радиуса 
        
        Возвращаемое значение:
            perimeter (float): Значение периметра по радиусу
    
    '''
    return 2 * math.pi * r
from abc import abstractmethod, ABC
import math
class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass

class square(Shape):
    def __init__(self, side: float):
        self.side = side
    def area(self) -> float:
        return self.side**2

class circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius
    def area(self) -> float:
        return (self.radius**2)*math.pi 
    

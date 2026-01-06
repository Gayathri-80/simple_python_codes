from abc import ABC,abstractmethod
class shape(ABC):
    @abstractmethod
    def area(self):
        pass
class rectangle(shape):
    def __init__(self,l,b):
        self.length=l
        self.bredth=b
    def area(self):
        self.area=self.length*self.bredth
        self.display()
    def display(self):
        print(f"LENGTH:{self.length},BREDTH:{self.bredth},AREA:{self.area}")
a=rectangle(2,3)
a.area()
a.display()
        




    

class vechile:
    def details(self,wh,se,sp):
        self.wheels=wh
        self.seats=se
        self.speed=sp
class Bike(vechile):       
    def features(self,name,gears,color):
        self.name=name
        self.gears=gears
        self.color=color
class car(Bike):
    def extra(self,mir,ty):
        self.mirrors=mir
        self.type=ty
    def display(self):
        print(f"NAME:{self.name},GEARS:{self.gears},COLOR:{self.color},WHEELS:{self.wheels},SEATS:{self.seats},SPEED:{self.speed},MIRRORS:{self.mirrors},TYPE:{self.type}")
c=car()
c.features('BMW',6,'balck')
c.details(4,4,100)
c.extra(3,"auto")
c.display()
        

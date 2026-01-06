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
    def display(self):
        print(f"NAME:{self.name},GEARS:{self.gears},COLOR:{self.color},WHEELS:{self.wheels},SEATS:{self.seats},SPEED:{self.speed}")
b=Bike()
b.features('hero',6,'balck')
b.details(2,4,100)
b.display()
        

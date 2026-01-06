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
class scooty(vechile):
    def features(self,color,name,typ):
        self.color=color
        self.name=name
        self.type=typ
    def display(self):
        print(f"NAME:{self.name},COLOR:{self.color},TYPE:{self.type},WHEELS:{self.wheels},SEATS:{self.seats},SPEED:{self.speed}")
s=scooty()
s.features('BMW',6,'balck')
s.details(4,4,100)
s.display()
        

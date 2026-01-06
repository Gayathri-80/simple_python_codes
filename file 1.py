class college:
    cname='vits'
    pname='dinesh'
    def __init__(self,n,rno,b):
        self.name=n
        self.rno=rno
        self.br=b
    def display(self):
        print(f"name:{self.name},branch:{self.br},rno:{self.rno}")
        print(college.cname)
a= college("sony",35,"cse")
print(a)
college.display(a)
print(a.name)
a.rno=18
print(a.rno)
print(college.cname)
print(college.pname)
college.location='dhesmukhi'
print(college.location)
a.percentage=9.0
print(a.percentage)

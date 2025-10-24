"""def add(*a):
    return a
print(add(1,2,3,4,5,6))

def add(c,*a):
    return a
print(add(1,2,3,4,5,6))

def collect(**details):
    return details
a=collect(name="dileep",yos=3,id=2)
print(a)


class Laptop:
    #states(instance variables)
    def __int__(self):
    self.name="hp"
    self.price=70000
    self.RAM=16
    
class Laptop:
    self.ram=ram
    #behaviours method
    def display(self):
        print(self,name)
        print("playing video and showing images")
    

class Students:
    nationality="indian" 
    def __int__(self,branch,name,id):
        self.name=name
        self.branch=branch
        self.id=id
print(Students.nationality)
s1 = Students("Computer Science", "Rahul", 101)
print("Name:", s1.name)
print("Branch:", s1.branch)
print("ID:", s1.id)
print("Nationality:", s1.nationality) 

"""
class BankAccount:

    def __int__(self):
        self.name="raj"
        self.account=2000
        self.__password="1234"

    def setter(self,new_password):
        self.__password=new_password

    def getter(self):
        return self._rassword
b=BankAccount()
b.setter("12345")

  
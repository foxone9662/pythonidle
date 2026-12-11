#클래스 상속

'''
class Car:
    def __init__(self,speed):
        self.speed=speed
    def setspeed(self,speed):
        self.speed=speed
    def getspeed(self):
        return self.speed
    def setvalue(self):
        self.speed =50


class Sportscar(Car):
    def __init__(self,speed,turbo):
        super().__init__(speed)
        self.turbo=turbo
    def setturbo(self,turbo):
        self.turbo=turbo
    def getturbo(self):
        return self.turbo
    def setvalue(self):
        self.speed=70


c=Car(10)
s=Sportscar(10,True)

c.setvalue()
print(f"속도:{c.getspeed()},{s.getspeed()}")

s.setvalue()

print(f"속도:{s.getspeed()},{s.getspeed()}")


class Shape():
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def area(self):
        return 0
    def perimeter(self):
        return 0

class Rectangle(Shape):
    def __init__(self,x,y,w,h):
        super().__init__(x,y)
        self.w=w
        self.h=h
    def area(self):
        return self.w*self.h
    def perimeter(self):
        return 2*(self.w+self.h)

s=Shape(0,0)
a=Rectangle(0,0,100,200)
print(a.area())
print(a.perimeter())

'''
class Animal():
    def __init__(self,name=''):
        self.name=name
    def speak(self):
        print("wow!")

class Dog(Animal):
    def __init__(self):
        super().__init__()
    def speak(self):
        print("멍멍!")

class Cat(Animal):
    def __init__(self):
        super().__init__()
    def speak(self):
        print("야옹!")


a=Animal("바둑이")
print(a.name)

a.speak()
d=Dog()
d.speak()
c=Cat()
c.speak()



    
    
        
    


        

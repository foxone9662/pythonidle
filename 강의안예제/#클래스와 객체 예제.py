#클래스와 객체 예제(상속전까지)

class Counter:
    cnt=0
    def __init__(self,value):
        self.cnt=value
    def reset(self):
        self.cnt=0
    def increment(self):
        self.cnt+=1
    def get(self):
        return self.cnt




a=Counter(10)

a.increment()
print(a.get())


class Television:
    def __init__(self,channel,volume,on):
        self.channel=channel
        self.volume=volume
        self.on=on
    def show(self):
        print(self.channel,self.volume,self.on)
    def setchannel(self,channel):
        self.channel=channel
    def getchannel(self,channel):
        return self.channel


a=Television(9,11,True)

a.show()
a.setchannel(15)
a.show()


class Bankaccount:
    def __init__(self):
        self.account=0
        print("잔고: 0")
        
    def deposit(self,amount):
        self.account+=amount
        print(f"{amount}원 입금됨")
        print(f"잔고: {self.account}")

    def withdraw(self,amount):
        self.account-=amount
        print(f"{amount}원 출금됨")
        print(f"잔고: {self.account}")

    def __str__(self):
        return f"{self.account}"


    

a=Bankaccount()
a.deposit(10000)
print(a.account)
a.withdraw(2000)
print(a.account)
print(a)

class Student():
    def __init__(self,name=None,age=0):
        self.name=name
        self._year=1
        self.__age=age
    def setage(self,age):
        self.__age=age
    def getage(self):
        return self.__age

s=Student()

print(s.name)
s.setage(21)

print(s.getage())


class Cat():
    def __init__(self,name=None,age=0):
        self.__name=name
        self.__age=age

    def setage(self,age):
        self.__age=age
    def getage(self):
        return self.__age
    def setname(self,name):
        self.__name=name
    def getname(self):
        return self.__name


a=Cat('minsu',20)

print(a.getname(),a.getage())
a.setname('jung')
print(a.getname())



class Number():
    count=0
    def __init__(self):
        Number.count+=1
        self.number=Number.count

    def prn(self):
        print(self.number)


a=Number()
b=Number()
c=Number()


a.prn()
b.prn()
c.prn()


class Myclass():
    x=3
    def __init__(self):
        self.x=0
        self.k=10


m=Myclass()
n=Myclass()

m.x=4
n.x=5

print(Myclass.x,m.x,m.k)




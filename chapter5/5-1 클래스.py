# class FourCal:
#     pass
 
# a=FourCal()
# print(type(a))


class FourCal:
    def __init__(self,first,second): #생성자
        self.first=first
        self.second=second
    def setdata(self, first, second):
        self.first = first
        self.second = second
    def add(self):
        result=self.first+self.second
        return result
    def sub(self):
        result=self.first-self.second
        return result
    def mul(self):
        result=self.first*self.second
        return result
    def div(self):
        result=self.first/self.second
        return result
    

a=FourCal(34,123)

print(a.add())  
print(a.sub())
print(a.mul())
print(a.div())

# 157
# -89
# 4182
# 0.2764227642276423


#클래스의 상속

class MoreFourCal(FourCal):
    def pow(self):
        result=self.first**self.second
        return result
    
    def div(self):  #매서드 오버라이딩
        if self.second==0:
            return 0
        else:
            return self.first / self.second
    

a=MoreFourCal(3,0)
print(a.pow())
print(a.add())
print(a.div())

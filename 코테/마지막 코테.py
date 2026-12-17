
A={'수학','영어','과학'}
B={'영어','미술','체육'}

print(A-B)
print(A&B)
print(A|B)
print((A|B)-(A&B))


'''
PI=3.14


a=int(input("반지릅 입력:"))

def ss(num):
    area=num*num*PI
    peri=2*PI*num
    return area,peri


x,y=ss(a)

print("넓이:",x)
print(f"둘레:{y:.2f}")

student=('철수',19,'CS')

name,age,major = student

print(name)
print(age)
print(major)

'''
s=[[50,60,70],
   [40,45,48],
   [42,52,66]]
u=0
M=s[0][0]
m=s[0][0]
for i in range(3):
    
    t=0
        

    for j in range(3):
        
        if s[i][j]>=M:
                M=s[i][j]
        if s[i][j]<=m:
                m=s[i][j]
        t+=s[j][i]
        u+=s[i][j]
    print(f"{i+1}열 합:{t}")
        

    

print(list(map(sum,s)))


print("전체합",u)
print(f"전체평균:{u/9:.2f}")
print(M)
print(m)


###
num=[1,2,3,4,5]

result=lambda x:x*2
print(list(map(result,num)))
result1=lambda x:str(x)
print(list(map(result1,num)))

###
a=[1,2,3,4]
b=[10,20,30,40]
words=['apple','banana']

result=lambda x,y:x+y
print(list(map(result,a,b)))
result1=lambda x:x.upper()
print(list(map(result1,words)))
result2=lambda x:len(x)
print(list(map(result2,words)))



###
p=[2000,3000,4500,10000]

result=lambda x:int(x*(0.75))
print(p)
print(list(map(result,p)))

s=list(map(result,p))
print(sum(s))
###
sc=[88,55,91,72,49]

result=lambda x: 'pass' if x>=60 else 'fail'

print(list(map(result,sc)))
scp=list(map(result,sc))

for i in range (5):
    print(f"{sc[i]} : {scp[i]}")

cnt=0
for j in range(5):
        
    if scp[j]=='pass':
        cnt+=1

print(cnt)


kor=[90,70,85]
eng=[80,60,95]

result=lambda x,y:x+y
print(list(map(result,kor,eng)))
print(list(map(  lambda x,y : f"{(x+y)/2:.2f}"  ,  kor,  eng  )))


raw="사과, 바나나,사과,포도,바나나"
p=raw.split(',')
print(list(map(str.strip,p)))
print(set(map(str.strip,p)))







class Book:
    def __init__(self,name='',pr=0):
        self.name=name
        self.pr=pr
    def show(self):
        print(self.name,end='')
        print(" /",self.pr)
        

c=Book("파이썬",25000)
c.show()


class Student:
    def __init__(self,name='',score=0):
        self.name=name
        self.__score=score
    def setscore(self,score=0):
        if score<0:
            print("잘못입력")
            
        else:
            self.__score=score
        
    def getscore(self):
        return self.__score


c=Student("유재석",80) 
c.setscore(21)
print(c.getscore())



class Prod:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def show(self):
        print(f"{self.name} : {self.price}원")


lst = []
lst.append(Prod("사과", 1000))
lst.append(Prod("바나나", 2000))
lst.append(Prod("포도", 3000))
print(lst)

total = 0
for p in lst:
    p.show()
    total += p.price

print("개수 =", len(lst))
print("총액 =", total, "원")
print(f"평균 = {total/len(lst):.2f}원")


while True:
    

    try:
        a=int(input("정수 입력(종료:0)"))
        print(a)
    except ValueError:
        print("정수 입력 요망")
    else:
        if a==0:
            print("프로그램 종료")
            break
    finally:
        print("-"*10)



        



        
    





      



        
        
        
        
        
        

    

#튜플

num3=1,

print(type(num3))


colors =('red','green','blue')

print(colors[1])
#colors[2] = 'yellow' 오류
#colors.append('yellow') 오류

value=()
value1=tuple()
print(value,value1)


#패킹 언패킹

student=('희겸','21','Phil')   #패킹
print(student)

(name,age,major) = student #언패킹
print(name)
print(age)
print(major)


#예제1

PI=3.141592

def area_cir(r):
    a=r*r*PI
    b=2*r*PI
    return a,b


c=int(input("원의 반지름?? "))
area,circum = area_cir(c)

print("원의 넓이: %.1f" %area)
print("원의 둘레: %.1f" %circum)






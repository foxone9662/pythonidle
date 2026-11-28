#Q1

a=80
b=75
c=55

d=(a+b+c)/3
print(d)

#Q3
pin="881120-1068234"

yyyymmdd = pin[:6]
num=pin[7:]

print(yyyymmdd)
print(num)

#Q4
print(pin[7])

#Q5
a="a:b:c:d"
b=a.replace(":","#")
print(b)

#Q6
a=[1,3,5,4,2]

a.sort()
print(a)
a.reverse()
print(a)

#Q7
a=['life','is','too','short']
result= " ".join(a)
print(result)

#Q8(몰라)

a=(1,2,3)
a=(1,2,3)+(4,)
print(a)

#Q10(몰라)

a={'A':90,'B':80,'C':70}
result=a.pop('B')
print(a)
print(result)

#Q11

a=[1,1,1,1,2,2,2,3,3,3,4,4,5]
aSet= set(a)

b=list(aSet)
print(b)
#셋


f={'apple','banana','pineapple'}
print(f)
print(f)
print(f)
print(sorted(f))

my={1.0,2.0,'hello',(1,2,3)}  #셋안에는 이뮤터블 객체만 들어갈수 있음
print(my)

numbers=set()
print(numbers)
print(type(numbers))

numbers.add(2)
numbers.add(3)
print(numbers)  #순서가 없으므로 인덱스 사용불가


numbers.remove(2)
numbers.discard(3)

numbers.update([7,8,9])

print(numbers)


for i in numbers:
    print(i, end='')
print()
numbers.clear()
print(numbers)

a={'포도'}
b={'사과','포도','딸기'}

print(a.issubset(b))
print(b.issuperset(a))


print(a|b) #a.union(b)
print(a&b) #a.intersection(b)
print(a-b) #a.difference(b)




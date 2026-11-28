#집합 자료형

s1=set([1,2,3]) #or {1,2,3} 그냥 중괄호에 써도됨

#집합 자료형의 특징
 
s2= set("hello")
print(s2) #{'e', 'o', 'l', 'h'}<< 출력값

#집합 자료형은 중복X 순서 또한 무작위
#set 자료형에 저장된 값을 인덱싱으로 접근하려면 리스트나 튜플로 변환한 후 해야함

#교집합

s3= {1,2,3,4,5,6}
s4= set([4,5,6,7,8,9])

print(s3&s4)
print(s3. intersection(s4))

#합집합

print(s3|s4)
print(s3.union(s4))

#차집합

print(s4-s3)
print(s3.difference(s4))

#집합 자료형 관련 함수

s5={1,2,3}

s5.add(4) #하나 추가
print(s5)

s5.update([74,5,6]) #많이 추가
print(s5)

s5.remove(74) #하나 제거
print(s5)





#불자료형

a=bool([1,2,3])
print(a)
b=bool()
print(b)

a=[1,2,3,4]
while a:
    print(a.pop())

bool("Python") #True
bool("") #False

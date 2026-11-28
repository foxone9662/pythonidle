#리스트

e=[1,2,['Life', 'is']]
# 리스트명 =[요소1, 요소2, 요소3, ...]


#리스트 인덱싱 

a=[1,2,3,['a','b','c']]
print(a[3][2]) #c 약간 C언어 2차원 배열 느낌인디

#리스트 슬라이싱

a=[1,2,3,4,5]
print(a[0:2]) # 0~2미만까지 슬라이싱

a=[1,2,3,['a','b','c'],4,5]

print(a[3][-2]) #b


#리스트 연산자

a=[1,2,3]
b=[4,5,6]
print(a+b) #리스트 합치기
print(a*3) #리스트 반복하기
print(len(a)) #리스트 길이 구하기


#리스트의 수정과 삭제

a=[1,2,3]
a[2]=8
print(a)
del a[1]
print(a)

#리스트 관련 함수

a=[1,2,3]
a.append(4) #리스트에 요소 추가
print(a)

a.extend([5, 6]) #리스트에 여러 요소 추가
print(a)

b=[1,4,3,2]
b.sort() #리스트 정렬
print(b)
b.reverse() #리스트 뒤집기
print(b)

a=[1,2,3]
a.insert(0,4) #리스트에 요소 삽입
print(a)
a.remove(2) #리스트에 요소 삭제
print(a)
a.pop() #리스트에 마지막 요소 삭제
print(a)
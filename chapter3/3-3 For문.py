#for문의 기본 구조

# for 변수 in 리스트(또는 튜플,문자열):
#     반복할 문장1
#     반복할 문장2
#     ...


test_list = ['one', 'two', 'three']
for 유민 in test_list:
    print(유민)


#for문 예제
a=[(1,2),(3,4),(5,6)]
for (first, last) in a:
    print(first+last)


#for문 예제2
marks=[90,25,67,45,80]
number=0
for 점수 in marks:
    number+=1
    if 점수>=60:
        print("%d번 합격" %number)
    else:
        print("%d번 불합격" %number)



#for문과 continue문
marks=[90,25,67,45,80]
number=0
for 점수 in marks:
    number+=1
    if 점수<60:
        continue
    print("%d번학생 합격을 축하합니다." %number)


#range함수와 for문
add=0
for i in range(0,101):
    add+=i

print(add)



for i in range(2,10):
    for j in range(1,10):
        print(i*j, end="빵빵구") #end 파라미터는 줄바꿈 방지
    print('')

    
    
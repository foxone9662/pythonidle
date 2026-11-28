treehit=0
while treehit<10:

    treehit=treehit+1 #treehit+=1
    print("나무를 %d번 찍었습니다"%treehit)

    if treehit == 10:
        print("나무 넘어갑니다")


# While문 만들기
# prompt = """
# 1. Add
# 2. Del
# 3. List
# 4. Quit

# Enter number: """



# number=0
# while number !=4:
#     print(prompt)
#     number=int(input())




#break문 만들기

coffee=10
money=300
while money:
    print("커피 드립니다")
    coffee-=1
    print("남은 커피의 양은 %d개입니다"%coffee)
    if coffee==0:
        print("커피가 다 떨어졌습니다. 판매를 중지합니다.")
        break

#짝수만 출력하기

a=0
while a<10:
    a+=1
    if a%2==1: continue
    print(a)

#3의배수제외 출력하기
a=0
while a<10:
    a+=1
    if a%3==0: continue
    print(a)
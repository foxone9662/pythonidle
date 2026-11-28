import random
'''
print("종료 시 음수 입력!")

tries=0
s=0



while(True):
    a=int(input("성적 입력: "))
    if(a<0):
        break
    s+=a
    tries+=1

if(tries>0):
    aver=(s/tries)
    
    

print("성적의 평균= %.2f" %(aver))

'''


'''
a=int(input("수 입력: "))

print(f"1~{a}까지 3의 배수")

i=0

while(i<a):
    i+=1
    if(i%3!=0):
        continue
    print(i)

'''


a=int(input("수1 입력: "))
b=int(input("수2 입력: "))

s=0

while(True):
    

    if(a==0 and b==0):
        print(f"최종 결과 = {s}")
        break

    else:
        s+=a+b
        print(f"중간 결과 = {s}")
        a=int(input("수1 입력: "))
        b=int(input("수2 입력: "))

    


    






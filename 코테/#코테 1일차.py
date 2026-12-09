#코테 day1

#1번
a=int(input("단 입력: "))


for i in range(1,10):
    print("%d x %d = %2d" %(a,i,(a*i)) )





#4번
dic={}
s=0
while True:
    a=input('이름 입력(종료: 엔터): ')
    if a=='':
        print('--- 성적표 ---')
        for x in dic:
            print("%s : %3d"%(x,dic.get(x)))
        print("-"*15)
        print("인원 = %d명" %len(dic))
        print("평균 =",round((sum(dic.values())/len(dic)),2))
        print("최고 =",max(dic.values()))
        print("최저 =",min(dic.values()))
        for v in dic.values():
            if v >=sum(dic.values())/len(dic):
                s+=1
        print("평균 이상 = %d명" %s)
              
        break

    b=int(input('점수 입력: '))
    dic[a]=b


#2번(처음에 못풂)

fruit={}

while True:
    a=input("과일 입력(종료:0): ")
    if a=='0':
        print(fruit)
        print("종류 =",len(fruit))
        print("총 개수 =",sum(fruit.values()))
        print("최대 개수 =",max(fruit.values()))




        break


    b=int(input("개수 입력: "))
    if a in fruit:               #b=~ 이후 줄을 생각 못함
        fruit[a]+=b
    else:
        fruit[a]=b




#3번(처음에 못풂)

def ppow(a,b):

    if b==1:
        r=a
    else:
        r=a*ppow(a,b-1)
    print("%d^%d = %d" %(a,b,r))
    return r


a=int(input("밑 입력: "))
b=int(input("지수 입력: "))
print("결과 =",ppow(a,b)) 



        
    
    
    



    

    

    





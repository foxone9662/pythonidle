#1209 코테


#1번


a=int(input("수 입력:"))

for i in range(1,a+1):

    
    if i%5==0:
        print("%3d" %i)
    else:
        print("%3d" %i,end="")

'''
#2번
f=open("score.txt","r",encoding='UTF-8')
print("파일 읽기 완료")
x=open("out.txt","w",encoding='UTF-8')
ss=0


for line in f:

    line=line.strip()
    stu=line.split()
    fir=int(stu[1])
    sec=int(stu[2])
    ss+=(fir+sec)
    print(f"{stu[0]} : {fir+sec} ({(fir+sec)/2:.2f})")
    
    
    x.write(f"{stu[0]} : {fir+sec} ({(fir+sec)/2:.2f})\n")
print(f"전체 평균 = {(ss/6):.2f}")

print("out.txt 저장 완료")


f.close()
x.close()
'''

#3번
def hap(num):
    if num==0:
        
        return 0
    
    
    print(f"{num}->{num%10}")
    return num%10 + hap(num//10)




'''
#4번
a=int(input("정수 입력:"))
print("자릿수 합 =",hap(a))


f=open("words.txt","r",encoding='UTF-8')

fruit={}
cnt=0
최빈이름=""
최빈개수=0

for line in f:
    line=line.strip()
    stu=line.split()
    

    for w in stu:
        cnt+=1
        if w in fruit:       #여기가 ㅈㄴ 어렵
            fruit[w]+=1 
        else:
            fruit[w]=1


for j in fruit:
    단어빈도=fruit[j]
    if 단어빈도>최빈개수:
        최빈개수=단어빈도
        최빈이름=j


    

        



print(fruit) 
print("총 단어 수 =",cnt)
print("종류 =",len(fruit))
print(f"가장 많이 나온 단어 = {최빈이름} ({최빈개수}회)")


f.close() 
'''
    
    
    
    



        
        

#1213 컴프2 공부

fruit={}
s=0

while True:
    x=input("과일 입력(종료=0):")


    if  x=='0':
        print(fruit)
        print(f"종류: {len(fruit)}")
        print(f"총 개수: {sum(fruit.values())}")

        for a in fruit.values():
            if a>=s:
                s=a

        print(f"최대 개수 = {s}")

       
            
        break
    
 


    else:
        y=int(input("개수 입력:"))

        if x in fruit:
            fruit[x]+=y

        else:
            fruit[x]=y




def ppow(a,b):
    s=0

    if b==0:
        return 1
    else:
        s=a*ppow(a,b-1)
        print(f"{a}^{b}={s} ")
        
        return s

        
        



x=int(input("밑 입력:"))
y=int(input("지수 입력:"))


print("결과 =",ppow(x,y))



f={}
s=0
p=0
while True:
    x=input("이름 입력(종료:엔터): ")
    
    
    if x=="":
        print("--- 성적표 ---")
        for i,j in f.items():
            print(f"{i} : {j:>3}")
            s+=j
        print("-"*15)

        print(f"{len(f)}명")
        print(f"평균 = {s/len(f):.2f}")

        print(f"최고 = {max(f.values())}")
        print(f"최저 = {min(f.values())}")

        for k in f.values():
            if k>=s/len(f):
                p+=1
        print(f"평균 이상 = {p}명")
        
            

        break
        
        
        


    else:
        y=int(input("점수 입력:"))
        f[x]=y


p=0
f=0
phone={'kim':'123-4567','park':'234-5678','lee':'345-6789'}

while True:
    x=input("이름 또는 번호 입력(종료:0)")

    if x=='0':
        print(p)
        print(f)


        break

    else:
        if x in phone.keys():
            print(f"{x}->{phone[x]}")
            p+=1
        elif x in phone.values():
            for k,v in phone.items():
                if v==x:
                    print(f"{v}->{k}")
                    p+=1

        else:
            f+=1
            print("찾을 수 없습니다")



def op(num):
    s=0
    
    if num==0:
        print("바닥 도착")
        return 0
    else:
        print("내려가기",num)
        
        s=op(num-1)
        
        print("올라가기",num)

        return s+num


a=int(input("수 입력:"))
print(f"1부터 {a}까지의 합 =",op(a))
        
        
        

f={}
국어합=0
영어합=0

while True:
    x=input("이름 입력(종료:엔터):")


    if x=="":
        print("===== 성적표 =====")
        for k,v in f.items():
            print(f"{k} : 국어 {v[0]}, 영어 {v[1]}, 총점 {v[0]+v[1]},평균 {(v[0]+v[1])/2}")

        print("="*18)

        for k,v in f.items():
            국어합 += v[0]
            영어합 += v[1]


        print(f"국어 평균 ={국어합/len(f):.2f}")
        print(f"영어 평균 ={영어합/len(f):.2f}")
        break
    
        

             
        
            


    

    else:
        f[x]=[]

    y=int(input("국어 점수:"))
    z=int(input("영어 점수:"))

    f[x].append(y)
    f[x].append(z)

lis=[]
while True:
    x=input("이름 국어 영어(종료:엔터):")

    if x=="":
        t=0
        
        for s in lis:
            print(f"{s[0]} ({(int(s[1])+int(s[2]))/2:.2f})")
            t+=(int(s[1])+int(s[2]))

        print(f"전체 평균 = {t/6:.2f}")


        break




    else:
        a=x.split()
        lis.append(a)




def hap(num):
    s=0
    if num==0:
        return 0
    else:
        print(num,"->",num%10)
        s=hap(num//10)
        return s+(num%10)




x=int(input("정수 입력:"))

print(hap(x))


x=input("문장 입력:")

fruit={}
fruitset=set()


res=x.split(" ")
최대단어=""
최대횟수=0
for j in res:
    if j in fruit:
        fruit[j]+=1
    else:
        fruit[j]=1
        

print(fruit)


for i in res:
    fruitset.add(i)

print("종류 =",len(fruitset))


for k,v in fruit.items():
    if v>최대횟수:
        최대횟수=v
        최대단어=k

print(최대단어,최대횟수)
    



        


        
        




    

    
            
                
            
        

        
                


    

    
        

        

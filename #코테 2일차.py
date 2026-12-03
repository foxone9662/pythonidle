#코테 2일차



#1번
rows=int(input("층 수 입력: "))

for i in range(1,rows+1):
    
    print(" "*(rows-i)+"*"*(2*i-1))

#2번

p=0
f=0

phone={'kim':'123-4567','park':'234-5678','lee':'345-6789'}

while True:
    a=input("이름 또는 번호 입력(종료:0): ")

    if a=='0':
        print(f'조회 성공 = {p}회')
        print(f'조회 실패 = {f}회')
        break

    if a in phone.keys():
        print(a,"->",phone[a])
        p+=1
    elif a in phone.values():
        for k,v in phone.items():  #튜플 언패킹 어렵노
            if v==a:
                print(a,"->",k)
        p+=1
    else:
        print("찾을 수 없습니다")
        f+=1

#3번

def updown(a):
    
        
    
    if a==0:
        print('바닥 도착')
        return 0
    print("내려가기",a)
    s=updown(a-1)
    print("올라오기",a)
    
    return s+a
    



num=int(input("수 입력: "))
print(f"1부터 {num}까지의 합 =",updown(num))

#4번
dic={}

while True:
    a=input("이름 입력(종료:엔터): ")
    if a=="":
        print("===== 성적표 =====")
        for name in dic:
            국어=dic[name][0]
            영어=dic[name][1]
            총점=국어+영어
            print(f"{name} : 국어 {국어}, 영어 {영어}, 총점 {총점}, 평균 {(총점/2):.2f}")
        print("="*18)
        국어합 =0
        영어합= 0
        for name in dic:
            국어합+=dic[name][0]
            영어합+=dic[name][1]
            
        print(f"국어 평균 = {국어합/len(dic):.2f}")
        print(f"영어 평균 = {영어합/len(dic):.2f}")

        최고이름=""
        최고점 = 0

        for name in dic:
            총점=dic[name][0]+dic[name][1]
            if 총점>최고점:
                최고점=총점
                최고이름=name

        
        print(f"전체 최고 총점 = {최고이름} ({최고점})")

    

        break
        



    
    b=int(input("국어 점수: "))
    c=int(input("영어 점수: "))
    dic[a]=[b,c]

    
    
    
    






#재귀 함수 모음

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

        

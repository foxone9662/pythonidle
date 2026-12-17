result=""
count=1
def ejin(a):
    global count,result
    if a>1:
        ejin(a//2)
        count+=1
    print("호출",count,":",a%2)
    result = result + str(a % 2)
        
        

        
        
    





n=int(input("10진수를 입력하세요: "))


ejin(n)
print(result)






    

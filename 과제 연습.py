#과제 연습

def _369game(num):
    if (num%10) in [3,6,9] :
        return("짝")
    elif(num//10)in [3,6,9]:
        return("짝")
    else:
        return("★")




while True:
    a=int(input("1~99사이 정수 입력(종료:0)"))
    if a==0:
        break
    else:
        print(_369game(a))

    

    
    
    








       
       
        
        
    
    














    
    
    






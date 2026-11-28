import time
import webbrowser as web

a= int(input("월 입력: "))


if(a==2):
    print("28일")

elif(a==4 or a==6 or a==9 or a==11):
    print("30일")

elif(a<=12):
    print("31일")

else:
    print("잘못 입력!!")
    
    



        

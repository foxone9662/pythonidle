money = False
if money:                       #콜론을 잊지말자
    print("택시를 타라")

else:
    print("걸어가라")
    #인덴트 확실히 하자 파이썬은 띄어쓰기에 굉장히 예민함!!


money = 2000
card= True
if money >=3500 or card: #and였으면 걸어가세요라 가 출력됨
    print("택시 타라")

else:
    print("걸어가세요라")




print(1 not in [1,2,3]) #True



pocket = ['paper', 'cellphone', 'moey']
if 'money' in pocket:
    pass
else:
    print("카드를 꺼내라")




pocket = ['paper', 'cellphone']

card = True
if 'money' in pocket:
    print("택시를 타라")

elif card:
    print("택시를 타라")
else:
    print("걸어가라")
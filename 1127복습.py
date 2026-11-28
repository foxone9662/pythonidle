#1127 복습

value=[]

def add(num):
    value.append(num)
    return value


while True:
    a=int(input("수입력:"))

    if a==0:
        break
    elif 1<=a<=100:
        print(add(a))

    else:
        print("범위를 벗어남")
        

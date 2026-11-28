coffee=10
while True:
    money=int(input("돈을 넣어주세요"))
    if money==300:
        print("커피 나옵니다")
        coffee-=1
        print("남은 커피는 %d개입니다" %coffee)

    elif money>300:
        print("거스름돈은 %d이고 커피나옵니다" %(money-300))
        coffee-=1
        print("남은 커피는 %d개입니다" %coffee)

    else:
        print("잔액이 부족합니다")
        print("남은 커피는 %d개입니다" %coffee)

    break

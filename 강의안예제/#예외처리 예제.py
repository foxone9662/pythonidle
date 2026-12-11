#예외처리 예제





while True:
    try:
        x=int(input("정수1:"))
    except ValueError:
        print("정수 아님 다시 입력!")
    else:
        if x==0:
            break
    finally:
        print("★")

print("\n종료")
    




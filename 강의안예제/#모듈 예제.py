#모듈 예제


import time

a=int(input("숫자 입력:"))

for i in range(a,0,-1):
    print(i)
    time.sleep(1)

print("발사!")

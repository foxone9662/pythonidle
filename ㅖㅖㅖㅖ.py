add=0
count=0



print("종료시 음수 입력")

while(True):
    score=int(input("성적 입력: "))

    add+=score
    count+=1

    
    if(score<0):
        break
    

    if(count>0):
        aver=add/count

print(f"성적의 평균: {aver:.2f}")
#딕셔너리 예제


'''
dic={'school':'학교','student':'학생','class':'학급'}

while True:
    a=input("단어 입력")

    if a=="":
        break
    elif a in dic:
        result=dic.get(a)
        print(result)
    elif a not in dic:
        print("None")


com={"노트북":120,"모니터":40,"키보드":5,"스피커":20}

M=max(com.values())
print("최댓값:",M)
m=min(com.values())
print("최저값:",m)

print("총합:",sum(com.values()))
print("평균:",round(sum(com.values())/len(com),1))
'''



        
dic={101:'서울',102:'부산',103:'광주',104:'대전'}

#함수사용X
'''
while True:
    a=int(input("코드를 입력하세요:"))

    if a==0:
        break

    elif a not in dic:
        print("잘못된 입력입니다.")
    elif a in dic:
        print(dic[a])

#함수사용
def qw(code):
        b =dic.get(code)
        return b
        




while True:
    a=int(input("코드를 입력하세요:"))
    if a ==0:
        break

    result = qw(a)
    if result == None:
        print("잘못된 입력입니다.")
    else:
        print(result)
    print()

'''

#과제

text=input("문자열 입력:")

alpha=sum(1 for i in text if i.isalpha())
number=sum(1 for i in text if i.isdigit())
gap=text.count(" ")


value={}
value['alpha']=alpha
value['digits']=number
value['spaces']=gap

print(value)


        

scores={'국어':90,'수학':85,'영어':78,'과학':81}

print("[과목별 점수]")




oav=[]

for subject,score in scores.items():
    print(f"{subject}: {score}점")
    if score>=80:
        oav.append(score)



print("[80점 이상 과목 평균]")
print(f"{sum(oav)/len(oav):.2f}") 
     

    
